import logging
import os
from pathlib import Path
from airflow.sdk import Variable

from functions.insert_and_update.insert_operations import insert_file_processing_record
from functions.insert_and_update.record_updates import mark_file_processed
from functions.status_check.file_status_check import is_file_stuck_processing
from functions.status_check.file_status_check import is_file_processed, is_file_processing
from functions.directory_stuff.directory_management import (
    ensure_dns_sftp_downloads_exist,
    ensure_dns_processed_data_exists,
    ensure_dns_error_directory_exists,
    ensure_dns_backup_directory_exists,
    ensure_dns_sftp_downloads_exist_for,
    ensure_dns_processed_data_exists_for,
    ensure_dns_error_directory_exists_for,
    ensure_dns_backup_directory_exists_for,
)
from functions.directory_stuff.delete_operation import delete_file


def setup_dns_processing_environment(source_type: str | None = None) -> tuple:
    try:
        from functions.authentication.postgres_auth import get_postgres_connection
        from functions.tables.table_creations import create_processed_files_table
        conn = get_postgres_connection()
        schema = os.environ.get("POSTGRES_SCHEMA")
        create_processed_files_table(conn, schema)
        src = (source_type or '').lower()
        if src in ('kts', 'kut', 'tbl', 'tbls'):
            sftp_downloads_dir = ensure_dns_sftp_downloads_exist_for(src)
            processed_data_dir = ensure_dns_processed_data_exists_for(src)
            error_dir = ensure_dns_error_directory_exists_for(src)
            backup_dir = ensure_dns_backup_directory_exists_for(src)
        else:
            sftp_downloads_dir = ensure_dns_sftp_downloads_exist()
            processed_data_dir = ensure_dns_processed_data_exists()
            error_dir = ensure_dns_error_directory_exists()
            backup_dir = ensure_dns_backup_directory_exists()
        return sftp_downloads_dir, processed_data_dir, backup_dir, conn, error_dir
    except Exception as e:
        logging.error(f"Error in setup_dns_processing_environment: {str(e)}")
        raise


def process_dns_file(**context) -> None:
    """Process DNSTAP files for a specific source (kts/tbls) into JSONL."""
    # Resolve source type (kts/tbls) from op_kwargs early to avoid NameError in error paths
    src = (context.get('source_type') or '').strip().lower() if isinstance(context, dict) else ''
    try:
        # Read flags from Airflow Variables
        try:
            check_subdirs = Variable.get(context.get('check_subdirectories_var'), default='false').lower() == 'true'
        except Exception:
            check_subdirs = False
        try:
            max_errors_per_run = int(Variable.get(context.get('max_errors_per_run_var'), default='3'))
        except Exception:
            max_errors_per_run = 3

        # Setup processing environment for specific source
        try:
            sftp_downloads_dir, processed_data_dir, backup_dir, conn, error_dir = setup_dns_processing_environment(src)
        except Exception as e:
            logging.error(f"Error in setup_dns_processing_environment: {str(e)}")
            raise

        # File patterns
        try:
            pat = Variable.get(
                context.get('file_patterns_var'),
                default="dnstap.log-*,dnstap.log-*.gz",
            )
            file_patterns = [p.strip() for p in pat.split(',') if p.strip()]
        except Exception:
            file_patterns = ["dnstap.log-*", "dnstap.log-*.gz"]
    except Exception as e:
        logging.error(f"Error in process_dns_file setup: {str(e)}")
        raise

    logging.info(f"Looking for DNSTAP files in: {sftp_downloads_dir.absolute()}")
    if not sftp_downloads_dir.exists():
        raise Exception(f"Input directory '{sftp_downloads_dir}' does not exist")

    # Debug: List all files in directory
    try:
        all_files = []
        for root, dirs, filenames in os.walk(sftp_downloads_dir):
            for filename in filenames:
                all_files.append(Path(root) / filename)
        logging.info(f"🔍 DEBUG: Found {len(all_files)} total files in directory:")
        for i, f in enumerate(all_files[:10]):  # Show first 10 files
            logging.info(f"  {i+1}. {f.name}")
        if len(all_files) > 10:
            logging.info(f"  ... and {len(all_files) - 10} more files")
    except Exception as e:
        logging.error(f"Error listing directory contents: {e}")

    logging.info(f"🔍 DEBUG: Using file patterns: {file_patterns}")
    logging.info(f"🔍 DEBUG: check_subdirs = {check_subdirs}")

    files = []
    if check_subdirs:
        for pat in file_patterns:
            if pat == '*':
                # Get all files recursively
                for root, dirs, filenames in os.walk(sftp_downloads_dir):
                    for filename in filenames:
                        files.append(Path(root) / filename)
            else:
                pattern_clean = pat.replace('*', '')
                for root, dirs, filenames in os.walk(sftp_downloads_dir):
                    for filename in filenames:
                        if pattern_clean.lower() in filename.lower():
                            files.append(Path(root) / filename)
    else:
        for pat in file_patterns:
            if pat == '*':
                # Get all files
                for root, dirs, filenames in os.walk(sftp_downloads_dir):
                    for filename in filenames:
                        files.append(Path(root) / filename)
            else:
                pattern_clean = pat.replace('*', '')
                for root, dirs, filenames in os.walk(sftp_downloads_dir):
                    for filename in filenames:
                        if pattern_clean.lower() in filename.lower():
                            files.append(Path(root) / filename)

    if files:
        files.sort(key=lambda f: f.stat().st_mtime)
        logging.info(f"Sorted {len(files)} files by modification time (oldest first)")

    if not files:
        logging.warning("No DNSTAP files found.")
        return

    processed_any = False
    error_count = 0
    dag_type = f"processor_dns_{src}" if src in ('kts', 'tbls') else 'processor_dns'
    
    task_instance = context.get('task_instance') if context else None
    task_id = task_instance.task_id if task_instance else 'unknown'
    
    for file_path in files:
        if file_path.name.endswith('.tmp'):
            continue
        
        if file_path.name.startswith('.'):
            continue
        
        if is_file_processed(conn, file_path, dag_type):
            continue
        
        is_stuck = is_file_stuck_processing(conn, file_path, dag_type)
        if is_stuck:
            logging.warning(f"🔄 Found stuck processing file, will reprocess: {file_path.name}")
        else:
            status = is_file_processing(conn, file_path, dag_type, return_status=True)
            if status == 'failed':
                logging.info(f"⏭️ Skipping file (previously failed): {file_path.name}")
                continue
            if status == 'processing':
                logging.info(f"⏭️ Skipping file (being processed by another task): {file_path.name}")
                continue
        
        mark_result = insert_file_processing_record(conn, file_path, dag_type, task_name=task_id)
        if not mark_result:
            continue
        temp_processed_data_file = None
        try:
            # Derive base name robustly so that names like 'dnstap.log-YYYYMMDD-HHMMSS' are preserved
            name = file_path.name
            # Strip gzip if present
            if name.endswith('.gz'):
                name = name[:-3]
            # Strip known container extensions
            for ext in ('.dnstap', '.fstrm'):
                if name.endswith(ext):
                    name = name[: -len(ext)]
                    break
            base_name = name
            processed_file_name = f"{base_name}.jsonl.gz"
            processed_file_path = processed_data_dir / processed_file_name

            ti = context.get('ti') if isinstance(context, dict) else None
            try_number = getattr(ti, 'try_number', 0) if ti else 0
            t_id = getattr(ti, 'task_id', 'task') if ti else 'task'
            unique_suffix = f"{os.getpid()}_{try_number}_{t_id}"
            # Make temp file end with .jsonl.gz to ensure decoder writes gzipped output
            temp_processed_data_file = processed_data_dir / f".{base_name}.{unique_suffix}.tmp.jsonl.gz"

            logging.info(f"Processing file: {file_path.name}")
            logging.info(f"Output will be saved to: {processed_file_path}")

            from functions.processing_logic.dns.dns_decoder import decode_dnstap_to_jsonl
            ok = decode_dnstap_to_jsonl(str(file_path), temp_processed_data_file, context)
            if not ok:
                raise Exception("No records decoded from DNSTAP file")

            if not temp_processed_data_file.exists() or temp_processed_data_file.stat().st_size == 0:
                raise Exception("No output file was created or it's empty")

            try:
                if processed_file_path.exists():
                    logging.info(f"Final file already exists, discarding temp: {processed_file_path.name}")
                    if temp_processed_data_file.exists():
                        temp_processed_data_file.unlink()
                else:
                    temp_processed_data_file.rename(processed_file_path)
            except FileExistsError:
                logging.info(f"Final file already exists (Windows), discarding temp: {processed_file_path.name}")
                if temp_processed_data_file.exists():
                    temp_processed_data_file.unlink()
            except FileNotFoundError as e:
                if temp_processed_data_file and temp_processed_data_file.exists():
                    temp_processed_data_file.unlink()
                raise Exception(f"Failed to move processed file: {str(e)}")

            if not mark_file_processed(conn, file_path, dag_type):
                raise Exception(f"Failed to mark file as completed: {file_path.name}")

            delete_file(file_path)
            processed_any = True
            break
        except Exception as e:
            if temp_processed_data_file and temp_processed_data_file.exists():
                temp_processed_data_file.unlink()
            error_count += 1
            err = str(e).replace("'", "''")
            err = err.split(":")[-1].strip() if ":" in err else err
            mark_file_processed(conn, file_path, dag_type, status='failed', error=err)
            from shutil import move
            move(str(file_path), str(error_dir / file_path.name))
            if error_count >= max_errors_per_run:
                logging.error(f"Error threshold reached ({error_count}/{max_errors_per_run}). Aborting task early.")
                raise
            continue
    if conn:
        conn.close()

    if not processed_any:
        logging.info("ℹ️ No DNS files were processed")
