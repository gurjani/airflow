"""
PCMD File Processor for Airflow DAGs
Processes PCMD files and converts them to JSON format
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
    ensure_pcmd_sftp_downloads_exist, ensure_pcmd_processed_data_exists, 
    ensure_pcmd_error_directory_exists, ensure_pcmd_backup_directory_exists
)
from functions.authentication.postgres_auth import get_postgres_connection
from functions.tables.table_creations import create_processed_files_table
from functions.processing_logic.pcmd.pcmd_decoder import PCMDParser
from functions.processing_logic.pcmd.pcmd_decoder import PCMDConverter, calculate_file_hash


def process_pcmd_file(**context) -> None:
    """Process PCMD files - follows the same pattern as PCAP processor"""
    
    # Get configuration from op_kwargs (same pattern as PCAP)
    from airflow.sdk import Variable
    
    task_id = context['task_instance'].task_id
    flow_name_var = context.get('flow_name_var')
    max_errors_per_run_var = context.get('max_errors_per_run_var')
    file_patterns_var = context.get('file_patterns_var')
    batch_size_var = context.get('batch_size_var')
    
    # Determine source type
    # Prefer explicit 'source_type' from op_kwargs, fallback to heuristics for backward compatibility
    source_type = (context.get('source_type') or '').strip().lower()
    if not source_type:
        # Heuristic 1: infer from task_id
        task_id_lower = task_id.lower() if isinstance(task_id, str) else ''
        if 'kts' in task_id_lower:
            source_type = 'kts'
        elif 'tbls' in task_id_lower:
            source_type = 'tbls'
        else:
            # Heuristic 2: try to infer from flow name variables
            try:
                flow_name_val = Variable.get(flow_name_var, default=flow_name_var or '') if flow_name_var else ''
                cand = (flow_name_val or '').lower()
                if 'kts' in cand:
                    source_type = 'kts'
                elif 'tbls' in cand:
                    source_type = 'tbls'
            except Exception:
                pass
    if not source_type:
        # Final fallback to 'kts' to remain backward compatible
        source_type = 'kts'
    
    # Get configuration values
    try:
        max_errors_per_run = int(Variable.get(max_errors_per_run_var, default='5'))
        file_patterns = Variable.get(file_patterns_var, default='*.pcmd,*.pcmd.gz').split(',')
        batch_size = int(Variable.get(batch_size_var, default='500'))
    except Exception:
        max_errors_per_run = 5
        file_patterns = ['*.pcmd', '*.pcmd.gz']
        batch_size = 500
    
    # Setup processing environment using PCMD-specific directories
    try:
        conn = get_postgres_connection()
        schema = os.environ.get("POSTGRES_SCHEMA")
        create_processed_files_table(conn, schema)
        
        sftp_downloads_dir = ensure_pcmd_sftp_downloads_exist(source_type)
        processed_data_dir = ensure_pcmd_processed_data_exists(source_type)
        error_dir = ensure_pcmd_error_directory_exists(source_type)
        backup_dir = ensure_pcmd_backup_directory_exists(source_type)
        
    except Exception as e:
        logging.error(f"❌ Error in PCMD setup: {str(e)}")
        raise
    
    logging.info(f"🚀 Starting PCMD {source_type.upper()} processing task: {task_id}")
    logging.info(f"📁 SFTP downloads dir: {sftp_downloads_dir}")
    logging.info(f"📁 Processed data dir: {processed_data_dir}")
    logging.info(f"📁 Backup dir: {backup_dir}")
    logging.info(f"📁 Error dir: {error_dir}")
    
    # Find PCMD files to process
    files_to_process = []
    for pattern in file_patterns:
        pattern_clean = pattern.strip().replace('*', '')
        for root, dirs, files in os.walk(sftp_downloads_dir):
            for file in files:
                if file.endswith('.tmp'):
                    continue
                if pattern_clean in file:
                    rel_path = os.path.relpath(os.path.join(root, file), sftp_downloads_dir)
                    files_to_process.append(rel_path)
    
    # Sort files by modification time (oldest first) to match copy DAG behavior
    if files_to_process:
        files_to_process.sort(key=lambda f: os.path.getmtime(os.path.join(sftp_downloads_dir, f)))
        logging.info(f"📅 Sorted {len(files_to_process)} PCMD files by modification time (oldest first)")
    
    logging.info(f"📋 Found {len(files_to_process)} PCMD files to process")
    
    # Process files (exactly like PCAP processor pattern)
    processed_any = False
    error_count = 0
    dag_type = f"pcmd_processor_{source_type}"
    
    for file_path in files_to_process:
        if error_count >= max_errors_per_run:
            logging.warning(f"⚠️ Reached maximum error limit ({max_errors_per_run}), stopping processing")
            break

        if os.path.basename(file_path).endswith('.tmp'):
            continue
        
        # Skip dotfiles (hidden/temporary files)
        if os.path.basename(file_path).startswith('.'):
            continue
        
        # For PCMD files, we need to pass the full path so database functions can calculate relative paths
        file_path_obj = Path(sftp_downloads_dir) / file_path
        
        # Check if file is already processed
        if is_file_processed(conn, file_path_obj, dag_type):
            continue
        else:
            # Check if file is stuck first - stuck files should be reprocessed
            is_stuck = is_file_stuck_processing(conn, file_path_obj, dag_type)
            if is_stuck:
                logging.warning(f"🔄 Found stuck processing file, will reprocess: {file_path}")
                # Continue with processing - don't skip stuck files
            else:
                # Get concrete status so we can distinguish between "failed" and
                # "processing" and avoid double-logging for failed files.
                status = is_file_processing(conn, file_path_obj, dag_type, return_status=True)
                if status == 'failed':
                    logging.info(f"⏭️ Skipping file (previously failed): {file_path}")
                    continue  # Do not emit an additional "being processed" log
                if status == 'processing':
                    logging.info(f"⏭️ Skipping file (being processed by another task): {file_path}")
                    continue  # Continue looking for other files
        
        # Try to mark as processing
        mark_result = insert_file_processing_record(conn, file_path_obj, dag_type, task_name=task_id)
        if not mark_result:
            continue  # Continue looking for other files
        
        try:
            logging.info(f"🔄 Processing PCMD file: {file_path}")
            
            # Construct full file path
            full_file_path = os.path.join(sftp_downloads_dir, file_path)
            
            if not os.path.exists(full_file_path):
                logging.error(f"❌ File not found: {full_file_path}")
                mark_file_processed(conn, file_path_obj, dag_type, status='failed', error=f"File not found: {full_file_path}")
                raise Exception(f"File not found: {full_file_path}")
            
            # Calculate file hash
            file_hash = calculate_file_hash(full_file_path)
            
            # Initialize PCMD parser and converter
            parser = PCMDParser()
            converter = PCMDConverter()
            
            # Set file info in converter
            file_name = os.path.basename(file_path)
            converter.set_file_info(file_name, file_hash)
            
            # Parse PCMD file using streaming approach to avoid memory issues
            logging.info(f"📖 Parsing PCMD file with streaming: {file_name}")
            
            # Prepare output paths - both main and backup will be gzipped
            json_filename = file_name
            if json_filename.lower().endswith('.gz'):
                json_filename = json_filename[:-3]
            json_filename = json_filename + '.json.gz'  # Main file will be gzipped
            
            processed_file_path = os.path.join(processed_data_dir, json_filename)
            backup_file_path = os.path.join(backup_dir, json_filename)  # Backup same as main
            temp_processed_file_path = os.path.join(processed_data_dir, f".{json_filename}.{os.getpid()}.tmp")
            
            # Ensure output directories exist
            os.makedirs(os.path.dirname(processed_file_path), exist_ok=True)
            os.makedirs(os.path.dirname(backup_file_path), exist_ok=True)
            
            total_records = 0
            batch_count = 0
            
            logging.info(f"📦 Using batch size: {batch_size} records per batch")
            
            # Stream processing: Handle both regular and gzipped files
            try:
                with gzip.open(temp_processed_file_path, 'wt', encoding='utf-8', compresslevel=6) as output_file:
                    if file_path.lower().endswith('.gz'):
                        with gzip.open(full_file_path, 'rt', encoding='utf-8') as f:
                            record_batches = parser.parse_stream_batched(f, batch_size=batch_size)
                            
                            # Process each batch and write immediately to avoid memory buildup
                            for batch in record_batches:
                                if not batch:
                                    continue
                                    
                                batch_count += 1
                                batch_size_actual = len(batch)
                                total_records += batch_size_actual
                                
                                # Convert batch to JSON and write immediately
                                json_data = converter.convert_batch_to_jsoneachrow(batch)
                                output_file.write(json_data)
                                
                                # Log progress every 50 batches to reduce spam
                                if batch_count % 50 == 0:
                                    logging.info(f"📊 Progress: {batch_count} batches, {total_records} total records processed")
                    else:
                        with open(full_file_path, 'r', encoding='utf-8') as f:
                            record_batches = parser.parse_stream_batched(f, batch_size=batch_size)

                            # Process each batch and write immediately to avoid memory buildup
                            for batch in record_batches:
                                if not batch:
                                    continue

                                batch_count += 1
                                batch_size_actual = len(batch)
                                total_records += batch_size_actual

                                # Convert batch to JSON and write immediately
                                json_data = converter.convert_batch_to_jsoneachrow(batch)
                                output_file.write(json_data)

                                # Log progress every 50 batches to reduce spam
                                if batch_count % 50 == 0:
                                    logging.info(f"📊 Progress: {batch_count} batches, {total_records} total records processed")
                
                if total_records == 0:
                    logging.warning(f"⚠️ No records found in file: {file_path}")
                    mark_file_processed(conn, file_path_obj, dag_type, status='failed', error="No records found in file")
                    raise Exception("No records found in file")

                if os.path.exists(processed_file_path):
                    if os.path.exists(temp_processed_file_path):
                        os.remove(temp_processed_file_path)
                else:
                    os.replace(temp_processed_file_path, processed_file_path)
                
                logging.info(f"✅ Successfully processed {total_records} PCMD records in {batch_count} batches")
                
            except Exception as e:
                logging.error(f"❌ Error during streaming processing: {e}")
                # Clean up partial output file
                if os.path.exists(temp_processed_file_path):
                    os.remove(temp_processed_file_path)
                raise
            
            # Write compressed backup (copy of main file)
            # DISABLED: Backup creation disabled to save disk space
            # logging.info(f"💾 Writing backup file: {backup_file_path}")
            # shutil.copy2(processed_file_path, backup_file_path)
            
            # Mark file as completed
            if not mark_file_processed(conn, file_path_obj, dag_type, status='completed'):
                raise Exception(f"❌ Failed to mark file as completed: {file_path}")
            
            # Remove original file
            try:
                os.remove(full_file_path)
                logging.info(f"🗑️ Removed original file: {full_file_path}")
            except Exception as e:
                logging.warning(f"⚠️ Could not remove original file {full_file_path}: {e}")
            
            logging.info(f"✅ Successfully processed PCMD file: {file_path}")
            processed_any = True
            break  # Successfully processed a file, we can stop (like PCAP)
            
        except Exception as e:
            logging.error(f"❌ Error processing PCMD file {file_path}: {e}")
            
            # First mark as failed in database
            error_msg = str(e).replace("'", "''")  # Escape single quotes
            error_msg = error_msg.split(":")[-1].strip() if ":" in error_msg else error_msg  # Remove file paths
            mark_file_processed(conn, file_path_obj, dag_type, status='failed', error=error_msg)
            
            # Then move to error directory
            try:
                full_file_path = os.path.join(sftp_downloads_dir, file_path)
                if os.path.exists(full_file_path):
                    error_file_path = os.path.join(error_dir, os.path.basename(file_path))
                    os.makedirs(os.path.dirname(error_file_path), exist_ok=True)
                    shutil.move(full_file_path, error_file_path)
                    logging.info(f"📁 Moved failed file to error directory: {error_file_path}")
            except Exception as move_error:
                logging.error(f"❌ Error moving file to error directory: {move_error}")
            
            # Increment error counter and abort if threshold is reached
            error_count += 1
            if error_count >= max_errors_per_run:
                logging.error(f"❌ Error threshold reached ({error_count}/{max_errors_per_run}). Aborting task early.")
                raise
            continue  # Try the next file
    
    if conn:
        conn.close()
    
    if not processed_any:
        logging.info(f"ℹ️ No PCMD {source_type.upper()} files were processed")
    else:
        logging.info(f"✅ PCMD {source_type.upper()} processing completed successfully")