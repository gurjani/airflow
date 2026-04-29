"""
PGW_SGW CSV Processor for Airflow DAGs
Processes JSONL files and converts them to CSV format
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
    ensure_pgw_sgw_csv_dir_exists,
    ensure_pgw_sgw_csv_processed_exists,
    ensure_pgw_sgw_csv_error_directory_exists,
    ensure_pgw_sgw_csv_backup_directory_exists
)
from functions.authentication.postgres_auth import get_postgres_connection
from functions.tables.table_creations import create_processed_files_table
from functions.processing_logic.pgw_sgw_csv.pgw_sgw_csv_decoder import convert_jsonl_to_csv


def process_pgw_sgw_csv_file(**context) -> None:
    """Process PGW_SGW JSONL files and convert to CSV - follows established patterns"""
    
    # Get configuration from op_kwargs
    from airflow.sdk import Variable
    
    task_id = context['task_instance'].task_id
    max_errors_per_run_var = context.get('max_errors_per_run_var', 'flow3_pgw_sgw_csv_max_errors_per_run')
    file_patterns_var = context.get('file_patterns_var', 'flow3_pgw_sgw_csv_file_patterns')
    
    # Get configuration values
    try:
        max_errors_per_run = int(Variable.get(max_errors_per_run_var, default='5'))
        file_patterns = [p.strip() for p in Variable.get(
            file_patterns_var,
            default='*.jsonl,*.jsonl.gz,*.gz',
        ).split(',') if p.strip()]
        date_filter_raw = Variable.get('flow3_pgw_sgw_csv_date_filters', default='')
    except Exception:
        max_errors_per_run = 5
        file_patterns = ['*']
        date_filter_raw = ''
    
    keep_source_files = True

    allowed_dates = [d.strip() for d in date_filter_raw.split(',') if d.strip()]
    if allowed_dates:
        logging.info(f"🔍 Applying date substring filter for PGW_SGW CSV files: {allowed_dates}")
    else:
        logging.info("🔍 No date substring filter set for PGW_SGW CSV files (processing all matches)")
    
    # Setup processing environment
    try:
        conn = get_postgres_connection()
        schema = os.environ.get("POSTGRES_SCHEMA")
        create_processed_files_table(conn, schema)
        
        jsonl_input_dir = ensure_pgw_sgw_csv_dir_exists()
        csv_output_dir = ensure_pgw_sgw_csv_processed_exists()
        error_dir = ensure_pgw_sgw_csv_error_directory_exists()
        backup_dir = ensure_pgw_sgw_csv_backup_directory_exists()
        
    except Exception as e:
        logging.error(f"❌ Error in PGW_SGW CSV setup: {str(e)}")
        raise
    
    # Find JSONL files to process
    jsonl_input_path = Path(jsonl_input_dir)
    files_to_process = []
    
    for pattern in file_patterns:
        pattern_clean = pattern.strip()
        if not pattern_clean:
            continue

        if pattern_clean == '*':
            for candidate in jsonl_input_path.rglob('*'):
                if candidate.is_file():
                    name = candidate.name
                    if allowed_dates and not any(date_substr in name for date_substr in allowed_dates):
                        continue
                    files_to_process.append(candidate)
            continue

        needle = pattern_clean.replace('*', '').lower()
        for candidate in jsonl_input_path.rglob('*'):
            if candidate.is_file():
                if needle in candidate.name.lower():
                    if allowed_dates and not any(date_substr in candidate.name for date_substr in allowed_dates):
                        continue
                    files_to_process.append(candidate)
    
    # Remove duplicates and sort by modification time (oldest first)
    files_to_process = list(set(files_to_process))
    if files_to_process:
        files_to_process.sort(key=lambda f: f.stat().st_mtime)
        logging.info(f"📅 Sorted {len(files_to_process)} files by modification time (oldest first)")
    
    if not files_to_process:
        logging.info("📭 No JSONL files found to process")
        return
    
    logging.info(f"📂 Found {len(files_to_process)} JSONL files to process")
    
    # Process files
    dag_type = 'processor_pgw_sgw_csv'
    error_count = 0
    processed_any = False
    
    for file_path in files_to_process:
        if error_count >= max_errors_per_run:
            logging.warning(f"⚠️ Reached max errors ({max_errors_per_run}), stopping processing")
            break

        if file_path.name.endswith('.tmp'):
            continue

        if file_path.name.startswith('.'):
            continue

        rel_path = file_path.name

        # Check if file is already processed
        if is_file_processed(conn, file_path, dag_type):
            continue

        is_stuck = is_file_stuck_processing(conn, file_path, dag_type)
        if is_stuck:
            logging.warning(f"🔄 Found stuck processing file, will reprocess: {rel_path}")
        else:
            status = is_file_processing(conn, file_path, dag_type, return_status=True)
            if status == 'failed':
                logging.info(f"⏭️ Skipping file (previously failed): {rel_path}")
                continue
            if status == 'processing':
                logging.info(f"⏭️ Skipping file (being processed by another task): {rel_path}")
                continue

        mark_result = insert_file_processing_record(conn, file_path, dag_type, task_name=task_id)
        if not mark_result:
            continue
        
        logging.info(f"🔄 Processing file: {file_path.name}")
        
        try:
            # Determine output filename (change .jsonl/.jsonl.gz to .csv)
            base_name = file_path.name
            name_no_gz = base_name[:-3] if base_name.lower().endswith('.gz') else base_name
            name_no_jsonl = name_no_gz[:-6] if name_no_gz.lower().endswith('.jsonl') else name_no_gz
            output_name = name_no_jsonl + '.csv'
            backup_name = name_no_jsonl + '.csv.gz'
            
            output_file_path = os.path.join(csv_output_dir, output_name)
            backup_file_path = os.path.join(backup_dir, backup_name)
            
            temp_processed_file_path = os.path.join(csv_output_dir, f".{output_name}.{os.getpid()}.tmp")
            
            # Convert JSONL to CSV
            logging.info(f"🔍 Converting JSONL to CSV: {file_path.name}")
            record_count = convert_jsonl_to_csv(
                input_jsonl_path=str(file_path),
                output_csv_path=temp_processed_file_path
            )
            
            logging.info(f"✅ Converted {record_count} records from {file_path.name}")
            
            if os.path.exists(output_file_path):
                if os.path.exists(temp_processed_file_path):
                    os.remove(temp_processed_file_path)
            else:
                os.replace(temp_processed_file_path, output_file_path)
            
            # Create compressed backup copy
            with open(output_file_path, 'rb') as f_in:
                with gzip.open(backup_file_path, 'wb', compresslevel=6) as f_out:
                    shutil.copyfileobj(f_in, f_out)
            logging.info(f"💾 Created backup: {backup_name}")
            
            if not mark_file_processed(conn, file_path, dag_type, status='completed'):
                raise Exception(f"❌ Failed to mark file as completed: {rel_path}")
            
            # Keep source file (deletion disabled per requirement)
            logging.info(f" Keeping source JSONL file (deletion disabled): {file_path.name}")
            
            processed_any = True
            logging.info(f"✅ Successfully processed: {file_path.name} ({record_count} records)")
            
            break
            
        except Exception as e:
            error_count += 1
            logging.error(f"❌ Error processing {file_path.name}: {str(e)}", exc_info=True)

            # First mark as failed in database
            try:
                error_msg = str(e).replace("'", "''")
                error_msg = error_msg.split(":")[-1].strip() if ":" in error_msg else error_msg
                mark_file_processed(conn, file_path, dag_type, status='failed', error=error_msg)
            except Exception as mark_error:
                logging.error(f"❌ Failed to mark {rel_path} as failed in _processed_files: {mark_error}")
            
            # Then move to error directory
            try:
                error_file_path = os.path.join(error_dir, file_path.name)
                if os.path.exists(str(file_path)):
                    shutil.move(str(file_path), error_file_path)
                    logging.info(f"📁 Moved failed file to error directory: {error_file_path}")
            except Exception as move_error:
                logging.error(f"❌ Could not move file to error directory: {str(move_error)}")
            
            # Clean up temp file if it exists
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
        logging.info("ℹ️ No PGW_SGW CSV files were processed")
    else:
        logging.info("✅ PGW_SGW CSV processing completed successfully")
