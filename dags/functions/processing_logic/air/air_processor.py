"""
AIR File Processor for Airflow DAGs (Ericsson)
Processes Ericsson AIR BER-encoded CDR files and converts them to JSON format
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
    ensure_air_downloads_exist,
    ensure_air_processed_data_exists,
    ensure_air_error_directory_exists,
    ensure_air_backup_directory_exists
)
from functions.authentication.postgres_auth import get_postgres_connection
from functions.tables.table_creations import create_processed_files_table
from functions.processing_logic.air.air_decoder import decode_air_file


def process_air_file(**context) -> None:
    """Process AIR BER files - follows the same pattern as SDP/PGW_SGW/SGSN processors"""
    
    # Get configuration from op_kwargs
    from airflow.sdk import Variable
    
    task_id = context['task_instance'].task_id
    flow_name_var = context.get('flow_name_var', 'flow3_air')
    max_errors_per_run_var = context.get('max_errors_per_run_var', 'flow3_air_max_errors_per_run')
    file_patterns_var = context.get('file_patterns_var', 'flow3_air_file_patterns')
    
    # Get configuration values
    try:
        max_errors_per_run = int(Variable.get(max_errors_per_run_var, default='5'))
        file_patterns = Variable.get(file_patterns_var, default='*.AIR,*.AIR.gz').split(',')
    except Exception:
        max_errors_per_run = 5
        file_patterns = ['*.AIR', '*.AIR.gz']
    
    # Setup processing environment
    try:
        conn = get_postgres_connection()
        schema = os.environ.get("POSTGRES_SCHEMA")
        create_processed_files_table(conn, schema)
        
        downloads_dir = ensure_air_downloads_exist()
        processed_data_dir = ensure_air_processed_data_exists()
        error_dir = ensure_air_error_directory_exists()
        backup_dir = ensure_air_backup_directory_exists()
        
        # Get ASN.1 spec path (inside container; mapped from ./config/air)
        asn_path = '/opt/airflow/config/air/air.asn'
        if not os.path.isfile(asn_path):
            logging.error(f"❌ ASN.1 file not found at: {asn_path}")
            raise FileNotFoundError(f"ASN.1 file not found at: {asn_path}")
        
    except Exception as e:
        logging.error(f"❌ Error in AIR setup: {str(e)}")
        raise
    
    # Find files to process
    files_to_process = []
    for pattern in file_patterns:
        pattern_clean = pattern.strip()
        if pattern_clean == '*':
            # Get all files
            for root, dirs, files in os.walk(downloads_dir):
                for file in files:
                    rel_path = os.path.relpath(os.path.join(root, file), downloads_dir)
                    files_to_process.append(rel_path)
        else:
            # Use pattern matching
            pattern_clean = pattern_clean.replace('*', '')
            for root, dirs, files in os.walk(downloads_dir):
                for file in files:
                    if pattern_clean.lower() in file.lower():
                        rel_path = os.path.relpath(os.path.join(root, file), downloads_dir)
                        files_to_process.append(rel_path)
    
    # Remove duplicates and sort by modification time (oldest first)
    files_to_process = list(set(files_to_process))
    if files_to_process:
        files_to_process.sort(key=lambda f: os.path.getmtime(os.path.join(downloads_dir, f)))
        logging.info(f"📅 Sorted {len(files_to_process)} files by modification time (oldest first)")
    
    if not files_to_process:
        logging.info("📭 No files found to process")
        return
    
    logging.info(f"📂 Found {len(files_to_process)} files to process")
    
    # Process files
    dag_type = 'processor_air'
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

        file_path_obj = Path(downloads_dir) / rel_path

        if is_file_processed(conn, file_path_obj, dag_type):
            continue
        else:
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

        full_file_path = str(file_path_obj)
        if not os.path.exists(full_file_path):
            logging.error(f"❌ File not found: {full_file_path}")
            mark_file_processed(conn, file_path_obj, dag_type, status='failed', error=f"File not found: {full_file_path}")
            raise Exception(f"File not found: {full_file_path}")

        try:
            logging.info(f"🔄 Processing AIR file: {rel_path}")

            file_name = os.path.basename(rel_path)
            jsonl_filename = file_name
            if jsonl_filename.lower().endswith('.gz'):
                jsonl_filename = jsonl_filename[:-3]
            jsonl_filename = jsonl_filename + '.jsonl.gz'

            temp_input_path = None
            decode_input_path = full_file_path
            if file_name.lower().endswith('.gz'):
                temp_input_path = os.path.join(processed_data_dir, f".{file_name}.{os.getpid()}.input")
                os.makedirs(os.path.dirname(temp_input_path), exist_ok=True)
                with gzip.open(full_file_path, 'rb') as f_in:
                    with open(temp_input_path, 'wb') as f_out:
                        shutil.copyfileobj(f_in, f_out)
                decode_input_path = temp_input_path

            processed_file_path = os.path.join(processed_data_dir, jsonl_filename)
            backup_file_path = os.path.join(backup_dir, jsonl_filename)
            temp_processed_file_path = os.path.join(processed_data_dir, f".{jsonl_filename}.{os.getpid()}.tmp")

            os.makedirs(os.path.dirname(processed_file_path), exist_ok=True)
            os.makedirs(os.path.dirname(backup_file_path), exist_ok=True)

            # Decode to a temporary uncompressed file first
            temp_raw_path = temp_processed_file_path + '.raw'
            record_count = decode_air_file(
                input_path=decode_input_path,
                asn_path=asn_path,
                output_path=temp_raw_path,
                decode_ts9=True
            )

            if record_count == 0:
                if os.path.exists(temp_raw_path):
                    os.remove(temp_raw_path)
                mark_file_processed(conn, file_path_obj, dag_type, status='failed', error='No records found in file')
                raise Exception('No records found in file')

            # Compress into final temp, then atomically replace into place
            with open(temp_raw_path, 'rb') as f_in:
                with gzip.open(temp_processed_file_path, 'wb', compresslevel=6) as f_out:
                    shutil.copyfileobj(f_in, f_out)

            os.remove(temp_raw_path)

            if os.path.exists(processed_file_path):
                if os.path.exists(temp_processed_file_path):
                    os.remove(temp_processed_file_path)
            else:
                os.replace(temp_processed_file_path, processed_file_path)

            shutil.copy2(processed_file_path, backup_file_path)

            if not mark_file_processed(conn, file_path_obj, dag_type, status='completed'):
                raise Exception(f"❌ Failed to mark file as completed: {rel_path}")

            if temp_input_path and os.path.exists(temp_input_path):
                try:
                    os.remove(temp_input_path)
                except Exception:
                    pass

            try:
                os.remove(full_file_path)
                logging.info(f"🗑️ Removed original file: {full_file_path}")
            except Exception as e:
                logging.warning(f"⚠️ Could not remove original file {full_file_path}: {e}")

            logging.info(f"✅ Successfully processed AIR file: {rel_path} ({record_count} records)")
            processed_any = True
            break

        except Exception as e:
            logging.error(f"❌ Error processing AIR file {rel_path}: {e}")

            error_msg = str(e).replace("'", "''")
            error_msg = error_msg.split(":")[-1].strip() if ":" in error_msg else error_msg
            mark_file_processed(conn, file_path_obj, dag_type, status='failed', error=error_msg)

            try:
                if os.path.exists(full_file_path):
                    error_file_path = os.path.join(error_dir, os.path.basename(rel_path))
                    os.makedirs(os.path.dirname(error_file_path), exist_ok=True)
                    shutil.move(full_file_path, error_file_path)
                    logging.info(f"📁 Moved failed file to error directory: {error_file_path}")
            except Exception as move_error:
                logging.error(f"❌ Error moving file to error directory: {move_error}")

            # Clean up partial outputs
            try:
                temp_raw_path = os.path.join(processed_data_dir, f".{os.path.basename(rel_path)}.{os.getpid()}.tmp.raw")
                if os.path.exists(temp_raw_path):
                    os.remove(temp_raw_path)
            except Exception:
                pass

            if 'temp_input_path' in locals() and temp_input_path and os.path.exists(temp_input_path):
                try:
                    os.remove(temp_input_path)
                except Exception:
                    pass

            if os.path.exists(temp_processed_file_path):
                try:
                    os.remove(temp_processed_file_path)
                except Exception:
                    pass

            error_count += 1
            if error_count >= max_errors_per_run:
                logging.error(f"❌ Error threshold reached ({error_count}/{max_errors_per_run}). Aborting task early.")
                raise
            continue
    
    if conn:
        conn.close()

    if not processed_any:
        logging.info("ℹ️ No AIR files were processed")
    else:
        logging.info("✅ AIR processing completed successfully")
