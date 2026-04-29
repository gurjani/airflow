"""
PGW_SGW File Processor for Airflow DAGs
Processes Nokia PGW/SGW BER-encoded CDR files and converts them to JSON format
"""
import os
import shutil
import gzip
import logging
from pathlib import Path

from functions.insert_and_update.insert_operations import insert_file_processing_record
from functions.insert_and_update.record_updates import mark_file_processed
from functions.status_check.file_status_check import is_file_processed, is_file_processing, is_file_stuck_processing
from functions.directory_stuff.directory_management import (
    ensure_pgw_sgw_jsonl_downloads_exist,
    ensure_pgw_sgw_jsonl_processed_data_exists,
    ensure_pgw_sgw_jsonl_error_directory_exists,
    ensure_pgw_sgw_jsonl_backup_directory_exists
)
from functions.authentication.postgres_auth import get_postgres_connection
from functions.tables.table_creations import create_processed_files_table
from functions.processing_logic.pgw_sgw_jsonl.pgw_sgw_jsonl_decoder import decode_pgw_sgw_file


def process_pgw_sgw_file(**context) -> None:
    """Process PGW_SGW BER files - follows the same pattern as PCMD processor"""
    
    # Get configuration from op_kwargs
    from airflow.sdk import Variable
    
    task_id = context['task_instance'].task_id
    max_errors_per_run_var = context.get('max_errors_per_run_var', 'flow3_pgw_sgw_max_errors_per_run')
    file_patterns_var = context.get('file_patterns_var', 'flow3_pgw_sgw_file_patterns')
        
    # Get configuration values
    try:
        max_errors_per_run = int(Variable.get(max_errors_per_run_var, default='5'))
        file_patterns = [p.strip() for p in Variable.get(
            file_patterns_var,
            default='*.ber,*.ber.gz,*.gz',
        ).split(',') if p.strip()]
        keep_source_files_str = Variable.get('flow3_pgw_sgw_jsonl_keep_source_files', default='true')
        keep_source_files = keep_source_files_str.lower() == 'true'
        prefix_filter_raw = Variable.get('flow3_pgw_sgw_jsonl_file_prefixes', default='')
        max_files_per_run = int(Variable.get('flow3_pgw_sgw_jsonl_max_files_per_run', default='0'))
        date_filter_raw = Variable.get('flow3_pgw_sgw_jsonl_date_filters', default='')
    except Exception:
        max_errors_per_run = 5
        file_patterns = ['*']
        keep_source_files = False
        prefix_filter_raw = ''
        max_files_per_run = 0
        date_filter_raw = ''

    allowed_prefixes = [p.strip() for p in prefix_filter_raw.split(',') if p.strip()]
    if allowed_prefixes:
        logging.info(f"🔍 Applying filename prefix filter for PGW_SGW files: {allowed_prefixes}")
    else:
        logging.info("🔍 No filename prefix filter set for PGW_SGW files (processing all matches)")

    allowed_dates = [d.strip() for d in date_filter_raw.split(',') if d.strip()]
    if allowed_dates:
        logging.info(f"🔍 Applying date substring filter for PGW_SGW files: {allowed_dates}")
    else:
        logging.info("🔍 No date substring filter set for PGW_SGW files (processing all matches)")

    if max_files_per_run > 0:
        logging.info(f'📊 Max PGW_SGW files per run: {max_files_per_run}')
    else:
        logging.info('📊 No max_files_per_run limit set for PGW_SGW (processing all eligible files)')
    
    # Setup processing environment
    try:
        conn = get_postgres_connection()
        schema = os.environ.get("POSTGRES_SCHEMA")
        create_processed_files_table(conn, schema)
        
        downloads_dir = ensure_pgw_sgw_jsonl_downloads_exist()
        processed_data_dir = ensure_pgw_sgw_jsonl_processed_data_exists()
        error_dir = ensure_pgw_sgw_jsonl_error_directory_exists()
        backup_dir = ensure_pgw_sgw_jsonl_backup_directory_exists()
        
        # Get ASN.1 spec path (inside container; mapped from ./config/pgw_sgw)
        asn_path = '/opt/airflow/config/pgw_sgw/pgw_sgw.asn'
        if not os.path.isfile(asn_path):
            logging.error(f"❌ ASN.1 file not found at: {asn_path}")
            raise FileNotFoundError(f"ASN.1 file not found at: {asn_path}")
        
    except Exception as e:
        logging.error(f"❌ Error in PGW_SGW setup: {str(e)}")
        raise
    
    # Find PGW_SGW files to process
    files_to_process = []
    for pattern in file_patterns:
        pattern_clean = pattern.strip()
        if not pattern_clean:
            continue

        if pattern_clean == '*':
            for root, dirs, files in os.walk(downloads_dir):
                for file in files:
                    if allowed_prefixes and not any(file.startswith(prefix) for prefix in allowed_prefixes):
                        continue
                    if allowed_dates and not any(date_substr in file for date_substr in allowed_dates):
                        continue
                    rel_path = os.path.relpath(os.path.join(root, file), downloads_dir)
                    files_to_process.append(rel_path)
            continue

        needle = pattern_clean.replace('*', '').lower()
        for root, dirs, files in os.walk(downloads_dir):
            for file in files:
                if needle in file.lower():
                    if allowed_prefixes and not any(file.startswith(prefix) for prefix in allowed_prefixes):
                        continue
                    if allowed_dates and not any(date_substr in file for date_substr in allowed_dates):
                        continue
                    rel_path = os.path.relpath(os.path.join(root, file), downloads_dir)
                    files_to_process.append(rel_path)
    
    # Remove duplicates and sort by modification time (oldest first)
    files_to_process = list(set(files_to_process))
    if files_to_process:
        files_to_process.sort(key=lambda f: os.path.getmtime(os.path.join(downloads_dir, f)))
        logging.info(f"📅 Sorted {len(files_to_process)} files by modification time (oldest first)")
    
    if not files_to_process:
        logging.info("📭 No PGW_SGW files found to process")
        return
    
    logging.info(f"📂 Found {len(files_to_process)} PGW_SGW files to process")
    
    # Process files
    dag_type = 'processor_pgw_sgw_jsonl'
    error_count = 0
    processed_any = False
    
    for rel_path in files_to_process:
        if error_count >= max_errors_per_run:
            logging.warning(f"⚠️ Reached max errors ({max_errors_per_run}), stopping processing")
            break

        if os.path.basename(rel_path).endswith('.tmp'):
            continue

        if os.path.basename(rel_path).startswith('.'):
            continue

        source_file_path = os.path.join(downloads_dir, rel_path)

        file_path_obj = Path(downloads_dir) / rel_path

        # Check if file is already processed
        if is_file_processed(conn, file_path_obj, dag_type):
            continue

        is_stuck = is_file_stuck_processing(conn, file_path_obj, dag_type)
        if is_stuck:
            logging.warning(f"🔄 Found stuck processing file, will reprocess: {rel_path}")
        else:
            status = is_file_processing(conn, file_path_obj, dag_type, return_status=True)
            if status == 'failed':
                logging.info(f"⏭️ Skipping file (previously failed): {rel_path}")
                continue
            if status == 'processing':
                logging.info(f"⏭️ Skipping file (being processed by another task): {rel_path}")
                continue

        mark_result = insert_file_processing_record(conn, file_path_obj, dag_type, task_name=task_id)
        if not mark_result:
            continue
        
        logging.info(f"🔄 Processing file: {rel_path}")
        
        try:
            # Determine output filename (strip .gz then .ber case-insensitively)
            base_name = os.path.basename(rel_path)
            name_no_gz = base_name[:-3] if base_name.lower().endswith('.gz') else base_name
            name_no_ber = name_no_gz[:-4] if name_no_gz.lower().endswith('.ber') else name_no_gz
            output_name = name_no_ber + '.jsonl.gz'
            backup_name = name_no_ber + '.jsonl.gz'
            
            output_file_path = os.path.join(processed_data_dir, output_name)
            backup_file_path = os.path.join(backup_dir, backup_name)

            temp_processed_file_path = os.path.join(processed_data_dir, f".{output_name}.{os.getpid()}.tmp")
            temp_raw_path = temp_processed_file_path + '.raw'
            
            # Decode BER to JSONL
            logging.info(f"🔍 Decoding BER file: {rel_path}")
            record_count = decode_pgw_sgw_file(
                input_path=source_file_path,
                asn_path=asn_path,
                output_path=temp_raw_path,
                decode_ts9=True
            )
            
            logging.info(f"✅ Decoded {record_count} records from {rel_path}")
            
            if record_count == 0:
                if os.path.exists(temp_raw_path):
                    os.remove(temp_raw_path)
                mark_file_processed(conn, file_path_obj, dag_type, status='failed', error='No records found in file')
                raise Exception('No records found in file')

            with open(temp_raw_path, 'rb') as f_in:
                with gzip.open(temp_processed_file_path, 'wb', compresslevel=6) as f_out:
                    shutil.copyfileobj(f_in, f_out)

            os.remove(temp_raw_path)

            if os.path.exists(output_file_path):
                if os.path.exists(temp_processed_file_path):
                    os.remove(temp_processed_file_path)
            else:
                os.replace(temp_processed_file_path, output_file_path)
            
            # Create backup copy (temporarily disabled)
            # shutil.copy2(output_file_path, backup_file_path)
            # logging.info(f"💾 Created backup: {backup_name}")
            
            if not mark_file_processed(conn, file_path_obj, dag_type, status='completed'):
                raise Exception(f"❌ Failed to mark file as completed: {rel_path}")
            
            # Delete or keep source file based on configuration flag
            if keep_source_files:
                logging.info(f" Testing mode - keeping source file in downloads directory: {rel_path}")
            else:
                os.remove(source_file_path)
                logging.info(f"🗑️ Deleted source file: {rel_path}")
            
            processed_any = True
            logging.info(f"✅ Successfully processed: {rel_path} ({record_count} records)")

            break
            
        except Exception as e:
            error_count += 1
            logging.error(f"❌ Error processing {rel_path}: {str(e)}", exc_info=True)

            # First mark as failed in database
            try:
                error_msg = str(e).replace("'", "''")
                error_msg = error_msg.split(":")[-1].strip() if ":" in error_msg else error_msg
                mark_file_processed(conn, file_path_obj, dag_type, status='failed', error=error_msg)
            except Exception as mark_error:
                logging.error(f"❌ Failed to mark {rel_path} as failed in _processed_files: {mark_error}")
            
            # Then move to error directory
            try:
                error_file_path = os.path.join(error_dir, os.path.basename(rel_path))
                if os.path.exists(source_file_path):
                    shutil.move(source_file_path, error_file_path)
                    logging.info(f"📁 Moved failed file to error directory: {error_file_path}")
            except Exception as move_error:
                logging.error(f"❌ Could not move file to error directory: {str(move_error)}")
            
            # Clean up temp files if they exist
            if 'temp_raw_path' in locals() and os.path.exists(temp_raw_path):
                try:
                    os.remove(temp_raw_path)
                except Exception:
                    pass

            if 'temp_processed_file_path' in locals() and os.path.exists(temp_processed_file_path):
                try:
                    os.remove(temp_processed_file_path)
                except Exception:
                    pass
            
            if error_count >= max_errors_per_run:
                logging.error(f"❌ Error threshold reached ({error_count}/{max_errors_per_run}). Aborting task early.")
                raise
            continue
    
    if conn:
        conn.close()

    if not processed_any:
        logging.info("ℹ️ No PGW_SGW files were processed")
    else:
        logging.info("✅ PGW_SGW processing completed successfully")
