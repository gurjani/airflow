import logging
import shutil
import os
import gzip
from airflow.sdk import Variable

from functions.insert_and_update.insert_operations import insert_file_processing_record
from functions.insert_and_update.record_updates import mark_file_processed
from functions.status_check.file_status_check import is_file_stuck_processing
from functions.status_check.file_status_check import is_file_processed, is_file_processing
from functions.directory_stuff.directory_management import ensure_pcap_processed_data_exists, ensure_pcap_error_directory_exists, ensure_pcap_backup_directory_exists, ensure_pcap_sftp_downloads_exist
from functions.directory_stuff.delete_operation import delete_file

# Used by processor dags to setup common environment for processing operations
def setup_processing_environment()-> tuple:
    """Setup common environment for processing operations
    Returns:
        tuple: (sftp_downloads_dir, processed_data_dir, backup_dir, conn, error_dir)
    """
    try:
        # Lazy import heavy DB deps to avoid DagBag import delays
        from functions.authentication.postgres_auth import get_postgres_connection
        from functions.tables.table_creations import create_processed_files_table
        
        conn = get_postgres_connection()
        # Create processed files table if it doesn't exist
        schema=os.environ.get("POSTGRES_SCHEMA")
        create_processed_files_table(conn, schema)
        
        # Setup directories
        sftp_downloads_dir = ensure_pcap_sftp_downloads_exist()
        processed_data_dir = ensure_pcap_processed_data_exists()
        error_dir = ensure_pcap_error_directory_exists()
        backup_dir = ensure_pcap_backup_directory_exists()
        return sftp_downloads_dir, processed_data_dir, backup_dir, conn, error_dir
    except Exception as e:
        logging.error(f"❌ Error in setup_processing_environment: {str(e)}")
        raise

# Used by processor dags to process PCAP files
def process_pcap_file(**context)-> None:
    """Process a single PCAP file and convert it to CSV"""
    check_subdirs = False
    try:
        check_subdirs = Variable.get(context.get('check_subdirectories_var'), default='false').lower() == 'true'
    except Exception:
        check_subdirs = False
    # Error threshold circuit breaker
    try:
        max_errors_per_run = int(Variable.get(context.get('max_errors_per_run_var'), default=3))
    except Exception:
        max_errors_per_run = 3
    error_count = 0
    try:
        sftp_downloads_dir, processed_data_dir, backup_dir, conn, error_dir = setup_processing_environment()
    except Exception as e:
        logging.error(f"❌ Error in process_pcap_file: {str(e)}")
        raise

    logging.info(f"🔍 Looking for PCAP files in: {sftp_downloads_dir.absolute()}")

    # Check if input directory exists
    if not sftp_downloads_dir.exists():
        raise Exception(f"Input directory '{sftp_downloads_dir}' does not exist")

    # Get both .pcap and .pcap.gz files
    if check_subdirs:
        logging.info("🔍 Checking subdirectories for PCAP files")
        pcap_files = list(sftp_downloads_dir.rglob('*.pcap')) + list(sftp_downloads_dir.rglob('*.pcap.gz'))
        logging.info("Found files in subdirectories:")
        ##for file in pcap_files:
        ##    logging.info(f"  - {file.relative_to(sftp_downloads_dir)}")
    else:
        logging.info("🔍 Checking root directory only for PCAP files")
        pcap_files = list(sftp_downloads_dir.glob('*.pcap')) + list(sftp_downloads_dir.glob('*.pcap.gz'))
        logging.info("Found files in root directory:")
        ##for file in pcap_files:
        ##    logging.info(f"  - {file.name}")

    # Sort files by modification time (oldest first) to match copy DAG behavior
    if pcap_files:
        pcap_files.sort(key=lambda f: f.stat().st_mtime)
        logging.info(f"📅 Sorted {len(pcap_files)} files by modification time (oldest first)")

    if not pcap_files:
        logging.warning("❌No PCAP files found. Looking for files with these patterns:")
        if check_subdirs:
            logging.warning("  - **/*.pcap")
            logging.warning("  - **/*.pcap.gz")
        else:
            logging.warning("  - *.pcap")
            logging.warning("  - *.pcap.gz")
            logging.warning("Make sure the files have the correct extension.")
        return

    # Try to find a file that's not being processed by any flow
    processed_any = False
    dag_type = 'processor_pcap'
    for pcap_file_path in pcap_files:
        # Skip dotfiles (hidden/temporary files)
        if pcap_file_path.name.startswith('.'):
            continue

        if pcap_file_path.name.endswith('.tmp'):
            continue
        
        # First check if file is being processed by ANY flow
        if is_file_processed(conn, pcap_file_path, dag_type):
            continue
        else:
            # Check if file is stuck first - stuck files should be reprocessed
            is_stuck = is_file_stuck_processing(conn, pcap_file_path, dag_type)
            if is_stuck:
                logging.warning(f"⚠️ Found stuck processing file, will reprocess: {pcap_file_path.name}")
                # Continue with processing - don't skip stuck files
            else:
                # Get concrete status so we can distinguish between "failed" and
                # "processing" and avoid double-logging for failed files.
                status = is_file_processing(conn, pcap_file_path, dag_type, return_status=True)
                if status == 'failed':
                    logging.info(f"⏭️ Skipping file (previously failed): {pcap_file_path.name}")
                    continue
                if status == 'processing':
                    logging.info(f"⏭️ Skipping file (being processed by another task): {pcap_file_path.name}")
                    continue  # Continue looking for other files    

        # Try to mark as processing
        task_instance = context.get('task_instance') if context else None
        task_id = task_instance.task_id if task_instance else 'unknown'
        mark_result = insert_file_processing_record(conn, pcap_file_path, dag_type, task_name=task_id)
        if not mark_result:
            # logging.info(f"⏭️ Skipping {pcap_file_path.name} - already being processed")
            continue  # Continue looking for other files
        
        temp_processed_data_dir = None
        try:
            # Remove both .pcap and .gz extensions if present
            base_name = pcap_file_path.stem
            if base_name.endswith('.pcap'):
                base_name = base_name[:-5]  # Remove .pcap
            processed_data_csv = f"{base_name}.csv"
            processed_data_path = processed_data_dir / processed_data_csv

            # Create temp file path
            ti = context.get('ti') if isinstance(context, dict) else None
            try_number = getattr(ti, 'try_number', 0) if ti else 0
            task_id = getattr(ti, 'task_id', 'task') if ti else 'task'
            unique_suffix = f"{os.getpid()}_{try_number}_{task_id}"

            # Decide final, backup, and temp names
            # Keep processed CSV uncompressed for import compatibility
            processed_data_path = processed_data_dir / processed_data_csv
            # Store backups as gzip-compressed files; always name as base_name.csv.gz
            backup_file_path = backup_dir / f"{base_name}.csv.gz"
            temp_processed_data_dir = processed_data_dir / f".{processed_data_csv}.{unique_suffix}.tmp"

            logging.info(f"📄 Processing file: {pcap_file_path.name}")
            logging.info(f"📂 Output will be saved to: {processed_data_path}")
            logging.info(f"📂 Backup storage copy will be: {backup_file_path}")

            # 3. Process to backup
            try:
                # Lazy import decoder to avoid heavy deps during DagBag parsing
                from functions.processing_logic.pcap.pcap_decoder import decode_pcap
                decode_result = decode_pcap(str(pcap_file_path), temp_processed_data_dir, context)
                if not decode_result:
                    raise Exception("Failed to process all packets in the file")
            except Exception as e:
                logging.error(f"Failed to process file {pcap_file_path}: {e}", exc_info=True)
                # First mark as failed in database
                error_msg = str(e).replace("'", "''")  # Escape single quotes
                error_msg = error_msg.split(":")[-1].strip() if ":" in error_msg else error_msg  # Remove file paths
                mark_file_processed(conn, pcap_file_path, dag_type, status='failed', error=error_msg)

                # Then move to error directory
                error_file_path = error_dir / pcap_file_path.name
                shutil.move(str(pcap_file_path), str(error_file_path))
                logging.info(f"⚠️ Moved failed file to error directory: {error_file_path}")
                raise

            # 4. Verify backup
            if not temp_processed_data_dir.exists():
                raise Exception("❌ No output file was created during processing")
            if temp_processed_data_dir.stat().st_size == 0:
                raise Exception("❌ Output file was created but is empty")

            # 5. Move to final location and copy to backup storage (safe finalize)
            try:
                if processed_data_path.exists():
                    # Another task already finalized; discard our temp (avoid overwrite on POSIX)
                    logging.info(f"⏭️ Final file already exists, discarding temp: {processed_data_path.name}")
                    if temp_processed_data_dir.exists():
                        temp_processed_data_dir.unlink()
                else:
                    # Finalize processed CSV (uncompressed)
                    temp_processed_data_dir.rename(processed_data_path)
                    # Write gzip-compressed backup copy from the uncompressed CSV
                    # COMMENTED OUT: Backup operations temporarily disabled
                    # with open(processed_data_path, 'rb') as src, gzip.open(backup_file_path, 'wb') as dst:
                    #     shutil.copyfileobj(src, dst)
            except FileExistsError:
                # Windows raises on rename if destination exists
                logging.info(f"⏭️ Final file already exists (Windows), discarding temp: {processed_data_path.name}")
                if temp_processed_data_dir.exists():
                    temp_processed_data_dir.unlink()
            except FileNotFoundError as e:
                # Temp file missing unexpectedly; just clean up temp reference
                if temp_processed_data_dir and temp_processed_data_dir.exists():
                    temp_processed_data_dir.unlink()
                raise Exception(f"Failed to move processed file: {str(e)}")

            # 6. Mark as completed
            if not mark_file_processed(conn, pcap_file_path, dag_type):
                raise Exception(f"❌ Failed to mark file as completed: {pcap_file_path.name}")

            # 7. Delete the processed PCAP source file using shared helper
            delete_file(pcap_file_path)

            processed_any = True
            break  # Successfully processed a file, we can stop

        except Exception as e:
            # Clean up temp files if they exist
            if temp_processed_data_dir and temp_processed_data_dir.exists():
                temp_processed_data_dir.unlink()
            # Increment error counter and abort if threshold is reached
            error_count += 1
            if error_count >= max_errors_per_run:
                logging.error(f"❌ Error threshold reached ({error_count}/{max_errors_per_run}). Aborting task early.")
                raise
            continue  # Try the next file

    if not processed_any:
        logging.info("No files were processed in this run")
