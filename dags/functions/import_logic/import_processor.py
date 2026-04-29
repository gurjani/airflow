import logging
import time
import gzip
import shutil
import os

from functions.insert_and_update.insert_pcap_operations import insert_pcap_csv_data
from functions.insert_and_update.insert_pcmd_operations import insert_pcmd_json_data
from functions.insert_and_update.insert_dns_operations import insert_dns_jsonl_data
from functions.insert_and_update.insert_operations import acquire_import_task_lock
from functions.directory_stuff.delete_operation import delete_file
from functions.insert_and_update.record_updates import update_task_status
from functions.authentication.postgres_auth import get_postgres_connection
from functions.authentication.clickhouse_auth import get_clickhouse_native_client
from functions.tables.table_creations import create_tasks_table, create_ipfix_raw_table, create_pcmd_mme_table, create_dns_table, create_pgw_sgw_csv_table

from functions.directory_stuff.directory_management import (
    ensure_pcap_error_directory_exists, 
    ensure_pcmd_error_directory_exists,
    ensure_dns_error_directory_exists_for,
    ensure_pgw_sgw_error_directory_exists,
    ensure_pgw_sgw_csv_error_directory_exists,
    ensure_sgsn_error_directory_exists,
    ensure_sdp_error_directory_exists,
    ensure_ccn_occ_error_directory_exists,
    ensure_air_error_directory_exists
)
from functions.aggregation.ipfix_aggregator import run_ipfix_aggregation_for_task
from functions.aggregation.dns_aggregator import run_dns_aggregation_for_task

# Used by import dags to setup common environment for import operations
def setup_import_environment()-> tuple:
    """Setup common environment for import operations
    
    Returns:
        tuple: (postgres_conn, clickhouse_database)
    """
    # Get PostgreSQL connection for tasks
    conn = get_postgres_connection()
    
    # Create a single ClickHouse client for all operations
    clickhouse_client = get_clickhouse_native_client()
    
    # Get ClickHouse database
    clickhouse_database = os.environ.get("CLICKHOUSE_DATABASE")
    # Create tables
    schema=os.environ.get("POSTGRES_SCHEMA")
    create_tasks_table(conn, schema)  # Create tasks table in PostgreSQL
    create_ipfix_raw_table(clickhouse_database, clickhouse_client)  # Create IPFIX table in ClickHouse
    
    return conn, clickhouse_database

# Used by PCMD import dags to setup common environment for import operations
def setup_pcmd_import_environment()-> tuple:
    """Setup common environment for PCMD import operations
    
    Returns:
        tuple: (postgres_conn, clickhouse_database)
    """
    # Get PostgreSQL connection for tasks
    conn = get_postgres_connection()
    
    # Create a single ClickHouse client for all operations
    clickhouse_client = get_clickhouse_native_client()
    
    # Get ClickHouse database
    clickhouse_database = os.environ.get("CLICKHOUSE_DATABASE")
    # Create tables
    schema=os.environ.get("POSTGRES_SCHEMA")
    create_tasks_table(conn, schema)  # Create tasks table in PostgreSQL
    create_pcmd_mme_table(clickhouse_database, clickhouse_client)  # Create PCMD_MME table in ClickHouse
    
    return conn, clickhouse_database

def setup_dns_import_environment() -> tuple:
    conn = get_postgres_connection()
    clickhouse_client = get_clickhouse_native_client()
    clickhouse_database = os.environ.get("CLICKHOUSE_DATABASE")
    schema = os.environ.get("POSTGRES_SCHEMA")
    create_tasks_table(conn, schema)
    create_dns_table(clickhouse_database, clickhouse_client)
    return conn, clickhouse_database


def process_dns_import_files(conn, file_types, processed_data_dir, clickhouse_database, site: str | None = None, task_name: str = None) -> None:
    try:
        logging.info(f" Using directory: {processed_data_dir}")

        if not processed_data_dir.exists():
            logging.warning(f" Directory does not exist: {processed_data_dir}")
            return

        all_files = []
        for ext in file_types:
            all_files.extend(processed_data_dir.glob(f"*{ext}"))

        logging.info(f" Found {len(all_files)} files in directory")
        if not all_files:
            logging.warning(" No files found with specified extensions")
            return

        processed_files = []
        invalid_files = []
        max_files_to_process = 5
        files_processed_count = 0

        # Oldest-first
        all_files.sort(key=lambda p: p.stat().st_mtime)

        for file_path in all_files:
            if files_processed_count >= max_files_to_process:
                logging.info(f" Reached maximum of {max_files_to_process} files per run, stopping")
                break

            if file_path.name.startswith('.'):
                continue

            task_id = None
            try:
                file_name = file_path.name
                file_type = file_path.suffix
                filesize_compressed = None
                filesize_uncompressed = None

                if str(file_path).endswith('.gz'):
                    file_name = file_path.stem
                    file_type = None
                    filesize_compressed = file_path.stat().st_size
                    with gzip.open(file_path, 'rt') as f:
                        filesize_uncompressed = len(f.read().encode('utf-8'))
                else:
                    filesize_uncompressed = file_path.stat().st_size

                acquired, task_id, reason = acquire_import_task_lock(conn, file_path, 'dns', task_name=task_name)
                if not acquired:
                    if reason == 'completed':
                        logging.info(f" File {file_name} has already been processed (task_id: {task_id})")
                        continue
                    if reason == 'processing':
                        logging.info(f" Skipping file (being processed by another task): {file_name}")
                        continue
                    logging.error(f" Could not acquire import lock for {file_name} (reason: {reason})")
                    continue

                if filesize_compressed is not None:
                    logging.info(
                        f" Importing file: {file_name} (Type: {file_type or 'compressed'}, Compressed: {filesize_compressed / 1024:.2f} KB, Uncompressed: {filesize_uncompressed / 1024:.2f} KB)"
                    )
                else:
                    logging.info(f" Importing file: {file_name} (Type: {file_type}, Size: {filesize_uncompressed / 1024:.2f} KB)")

                start_time = time.time()
                import_successful, row_count = insert_dns_jsonl_data(
                    str(file_path),
                    'dns',
                    clickhouse_database,
                    task_id,
                    site=site,
                )
                if import_successful:
                    logging.info(f" Bulk import complete for {file_path}")
                else:
                    logging.error(f" Bulk import failed for {file_path}")
                    invalid_files.append(file_path)
                    mistake_dir = ensure_dns_error_directory_exists_for(site or '')
                    mistake_file_path = mistake_dir / file_path.name
                    shutil.move(str(file_path), str(mistake_file_path))
                    logging.info(f" Moved failed file to error directory: {mistake_file_path}")
                    continue

                execution_time = int((time.time() - start_time) * 1000)
                update_task_status(
                    conn,
                    task_id,
                    'completed',
                    execution_time=execution_time,
                    row_count=row_count,
                )
                # Run ClickHouse DNS website/IP aggregation for this task (idempotent, per-task)
                run_dns_aggregation_for_task(task_id, conn, file_path)

                # Do NOT delete original files after importing
                processed_files.append(file_path)
                files_processed_count += 1
                logging.info(f" Successfully imported {file_name} in {execution_time}ms ({files_processed_count}/{max_files_to_process})")

            except Exception as e:
                error_msg = str(e)
                logging.error(f" Error importing file {file_name}: {error_msg}")
                if task_id is not None:
                    update_task_status(conn, task_id, 'failed', error=error_msg)
                invalid_files.append(file_path)
                continue

            time.sleep(1)

        logging.info("=" * 50)
        logging.info(" Import Summary:")
        logging.info(f" Successfully imported files: {len(processed_files)}")
        if processed_files:
            logging.info(f" Imported files: {', '.join(f.name for f in processed_files)}")
        logging.info(f" Total invalid files: {len(invalid_files)}")
        if invalid_files:
            logging.info(f" Invalid files: {', '.join(f.name for f in invalid_files)}")
        logging.info("=" * 50)

    except Exception as e:
        logging.error(f" Error in process_dns_import_files: {str(e)}")
        raise


# Used by pcap import dags to process files for import
def process_pcap_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name: str = None)-> None:
    """Process files for import"""
    try:
        # Log the directory being used
        logging.info(f"Using directory: {processed_data_dir}")
        
        # Get all files with specified extensions
        all_files = []
        for ext in file_types:
            all_files.extend(processed_data_dir.glob(f"*{ext}"))
        
        logging.info(f" Found {len(all_files)} files in directory")
        
        if not all_files:
            logging.warning(" No files found with specified extensions")
            return
        
        processed_files = []
        invalid_files = []
        max_files_to_process = 5
        files_processed_count = 0
        
        # Process each file
        for file_path in all_files:
            if files_processed_count >= max_files_to_process:
                logging.info(f" Reached maximum of {max_files_to_process} files per run, stopping")
                break
            if file_path.name.startswith('.'):
                continue
            try:
                # Get file information
                file_name = file_path.name
                file_type = file_path.suffix
                filesize_compressed = None
                filesize_uncompressed = None
                
                # Handle filename and filetype
                if str(file_path).endswith('.gz'):
                    # For compressed files, remove .gz from filename and set filetype to NULL
                    file_name = file_path.stem  # This removes .gz
                    file_type = None
                    # Set both sizes
                    filesize_compressed = file_path.stat().st_size
                    filesize_uncompressed = None
                else:
                    # For uncompressed files, keep original filename and filetype
                    file_name = file_path.name
                    file_type = file_path.suffix
                    # Only set uncompressed size
                    filesize_uncompressed = file_path.stat().st_size
                
                # Acquire atomic import lock (handles queued/failed and reclaims stuck processing)
                acquired, task_id, reason = acquire_import_task_lock(conn, file_path, 'ipfix_raw', task_name=task_name)
                if not acquired:
                    if reason == 'completed':
                        logging.info(f" File {file_name} has already been processed (task_id: {task_id})")
                        continue
                    if reason == 'processing':
                        logging.info(f" Skipping file (being processed by another task): {file_name}")
                        continue
                    logging.error(f" Could not acquire import lock for {file_name} (reason: {reason})")
                    continue
                
                if filesize_compressed is not None:
                    logging.info(
                        f" Importing file: {file_name} (Type: {file_type or 'compressed'}, Compressed: {filesize_compressed / 1024:.2f} KB)"
                    )
                else:
                    logging.info(f" Importing file: {file_name} (Type: {file_type}, Size: {filesize_uncompressed / 1024:.2f} KB)")
                
                # task_id is provided by the acquired lock (either reclaimed or newly created)
                
                start_time = time.time()
                
                # Call the bulk import function with task_id stamping
                import_successful, row_count = insert_pcap_csv_data(str(file_path), 'ipfix_raw', clickhouse_database, task_id)
                if import_successful:
                    logging.info(f" Bulk import complete for {file_path}")
                else:
                    logging.error(f" Bulk import failed for {file_path}")
                    invalid_files.append(file_path)
                    mistake_dir = ensure_pcap_error_directory_exists()
                    mistake_file_path = mistake_dir / file_name
                    shutil.move(str(file_path), str(mistake_file_path))
                    logging.info(f" Moved failed file to mistake directory: {mistake_file_path}")
                    continue
                # Calculate execution time
                execution_time = int((time.time() - start_time) * 1000)
                # Update task status to completed in PostgreSQL
                update_task_status(
                    conn, 
                    task_id, 
                    'completed', 
                    execution_time=execution_time,
                    row_count=row_count
                )
                # Run ClickHouse IPFIX aggregation for this task (idempotent, per-task)
                run_ipfix_aggregation_for_task(task_id, conn, file_path)
                # TEMPORARY: Do NOT delete files after import
                # delete_file(file_path)
                logging.info(f" File kept (not deleted): {file_name}")
                processed_files.append(file_path)
                files_processed_count += 1
                logging.info(f" Successfully imported {file_name} in {execution_time}ms ({files_processed_count}/{max_files_to_process})")
                
            except Exception as e:
                error_msg = str(e)
                logging.error(f" Error importing file {file_name}: {error_msg}")
                if 'task_id' in locals():
                    update_task_status(conn, task_id, 'failed', error=error_msg)
                invalid_files.append(file_path)
                continue
            
            # Add a small delay between files
            time.sleep(1)
        
        # Print processing summary
        logging.info("="*50)
        logging.info(f" Import Summary:")
        logging.info(f" Successfully imported files: {len(processed_files)}")
        if processed_files:
            logging.info(f" Imported files: {', '.join(f.name for f in processed_files)}")
        logging.info(f" Total invalid files: {len(invalid_files)}")
        if invalid_files:
            logging.info(f" Invalid files: {', '.join(f.name for f in invalid_files)}")
        logging.info("="*50)
        
    except Exception as e:
        logging.error(f" Error in process_pcap_import_files: {str(e)}")
        raise 

# Used by PCMD import dags to process JSON files for import
def process_pcmd_import_files(conn, file_types, processed_data_dir, clickhouse_database, destination_table, site: str = None, task_name: str = None)-> None:
    """Process PCMD JSON files for import to MME table
    
    Args:
        site: Site identifier (e.g., 'kts', 'tbls') to inject into records
        task_name: Airflow task ID for tracking
    """
    try:
        # Log the directory being used
        logging.info(f" Using directory: {processed_data_dir}")
        
        # Get all files with specified extensions
        all_files = []
        for ext in file_types:
            all_files.extend(processed_data_dir.glob(f"*{ext}"))
        
        logging.info(f" Found {len(all_files)} files in directory")
        
        if not all_files:
            logging.warning(" No files found with specified extensions")
            return
        
        processed_files = []
        invalid_files = []
        max_files_to_process = 4  # Limit to 4 files per run
        files_processed_count = 0

        # Batch pre-check: avoid per-file DB roundtrips for files already known as processing/completed
        # We still call acquire_import_task_lock for candidates to preserve existing locking behavior.
        candidate_files = [fp for fp in all_files if not fp.name.startswith('.')]
        candidate_filenames = [fp.stem if str(fp).endswith('.gz') else fp.name for fp in candidate_files]
        prechecked_blocked_filenames: set[str] = set()
        if candidate_filenames:
            try:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT filename
                        FROM _tasks
                        WHERE filename = ANY(%s)
                          AND destination_table = %s
                          AND operation_type = %s
                          AND status IN ('processing', 'completed')
                        """,
                        (candidate_filenames, destination_table, 'import'),
                    )
                    prechecked_blocked_filenames = {row[0] for row in cur.fetchall()}
            except Exception as e:
                logging.warning(
                    f" Batch pre-check failed; falling back to per-file lock checks: {type(e).__name__}: {e}"
                )
        
        # Process each file
        for file_path in candidate_files:
            # Stop if we've already processed 4 files
            if files_processed_count >= max_files_to_process:
                logging.info(f" Reached maximum of {max_files_to_process} files per run, stopping")
                break
            task_id = None
            try:
                # Get file information
                file_name = file_path.name
                file_type = file_path.suffix
                filesize_compressed = None
                filesize_uncompressed = None
                
                # Handle filename and filetype
                if str(file_path).endswith('.gz'):
                    # For compressed files, remove .gz from filename and set filetype to NULL
                    file_name = file_path.stem  # This removes .gz
                    file_type = None
                    # Set both sizes
                    filesize_compressed = file_path.stat().st_size
                    filesize_uncompressed = None
                else:
                    # For uncompressed files, keep original filename and filetype
                    file_name = file_path.name
                    file_type = file_path.suffix
                    # Only set uncompressed size
                    filesize_uncompressed = file_path.stat().st_size

                # Fast local skip for files already processing/completed (based on batch pre-check)
                if file_name in prechecked_blocked_filenames:
                    logging.info(f" Skipping file (being processed by another task): {file_name}")
                    continue
                
                # Acquire atomic import lock (handles queued/failed and reclaims stuck processing)
                acquired, task_id, reason = acquire_import_task_lock(conn, file_path, destination_table, task_name=task_name)
                if not acquired:
                    if reason == 'completed':
                        logging.info(f" File {file_name} has already been processed (task_id: {task_id})")
                        continue
                    if reason == 'processing':
                        logging.info(f" Skipping file (being processed by another task): {file_name}")
                        continue
                    logging.error(f" Could not acquire import lock for {file_name} (reason: {reason})")
                    continue
                
                if filesize_compressed is not None:
                    logging.info(
                        f" Importing file: {file_name} (Type: {file_type or 'compressed'}, Compressed: {filesize_compressed / 1024:.2f} KB)"
                    )
                else:
                    logging.info(f" Importing file: {file_name} (Type: {file_type}, Size: {filesize_uncompressed / 1024:.2f} KB)")
                
                # task_id is provided by the acquired lock (either reclaimed or newly created)
                
                start_time = time.time()
                
                # Call the bulk import function with task_id and site stamping
                # Pass actual ClickHouse table name (pcmd_mme), not the suffixed destination_table
                import_successful, row_count = insert_pcmd_json_data(str(file_path), 'pcmd_mme', clickhouse_database, str(task_id), site=site)
                if import_successful:
                    logging.info(f"✅ Bulk import complete for {file_path}")
                else:
                    logging.error(f"❌ Bulk import failed for {file_path}")
                    invalid_files.append(file_path)
                    mistake_dir = ensure_pcmd_error_directory_exists(site)
                    mistake_file_path = mistake_dir / file_name
                    shutil.move(str(file_path), str(mistake_file_path))
                    logging.info(f"⚠️ Moved failed file to mistake directory: {mistake_file_path}")
                    continue
                # Calculate execution time
                execution_time = int((time.time() - start_time) * 1000)
                # Update task status to completed in PostgreSQL
                if task_id is not None:
                    update_task_status(
                        conn, 
                        task_id, 
                        'completed', 
                        execution_time=execution_time,
                        row_count=row_count
                    )
                # Delete the file after successful import
                delete_file(file_path)
                processed_files.append(file_path)
                files_processed_count += 1  # Increment counter after successful processing
                logging.info(f"✅ Successfully imported {file_name} in {execution_time}ms ({files_processed_count}/{max_files_to_process})")
                
            except FileNotFoundError:
                # In parallel runs, another task may have already imported+deleted this file
                logging.info(f" Skipping missing file (already handled by another task): {file_path.name}")
                continue
            except Exception as e:
                error_msg = str(e)
                logging.error(f"❌ Error importing file {file_name}: {error_msg}")
                if task_id is not None:
                    update_task_status(conn, task_id, 'failed', error=error_msg)
                invalid_files.append(file_path)
                continue
            
            # Add a small delay between files
            time.sleep(1)
        
        # Print processing summary
        logging.info("="*50)
        logging.info(f"📊 Import Summary:")
        logging.info(f"✅ Successfully imported files: {len(processed_files)}")
        if processed_files:
            logging.info(f"📄 Imported files: {', '.join(f.name for f in processed_files)}")
        logging.info(f"📄 Total invalid files: {len(invalid_files)}")
        if invalid_files:
            logging.info(f"⚠️ Invalid files: {', '.join(f.name for f in invalid_files)}")
        logging.info("="*50)
        
    except Exception as e:
        logging.error(f"❌ Error in process_pcmd_import_files: {str(e)}")
        raise 

# Used by Nokia PGW/SGW import DAGs to setup environment
def setup_pgw_import_environment() -> tuple:
    """Setup common environment for PGW/SGW import operations
    
    Returns:
        tuple: (postgres_conn, clickhouse_database)
    """
    from functions.tables.table_creations import create_pgw_records_table
    
    # Get PostgreSQL connection for tasks
    conn = get_postgres_connection()
    
    # Create a single ClickHouse client for all operations
    clickhouse_client = get_clickhouse_native_client()
    
    # Get ClickHouse database
    clickhouse_database = os.environ.get("CLICKHOUSE_DATABASE")
    
    # Create tables
    schema = os.environ.get("POSTGRES_SCHEMA")
    create_tasks_table(conn, schema)  # Create tasks table in PostgreSQL
    create_pgw_records_table(clickhouse_database, clickhouse_client)  # Create pgw_records table in ClickHouse
    
    return conn, clickhouse_database


def setup_pgw_sgw_csv_import_environment() -> tuple:
    """Setup common environment for PGW/SGW CSV import operations."""
    conn = get_postgres_connection()
    clickhouse_client = get_clickhouse_native_client()
    clickhouse_database = os.environ.get("CLICKHOUSE_DATABASE")
    schema = os.environ.get("POSTGRES_SCHEMA")
    create_tasks_table(conn, schema)
    create_pgw_sgw_csv_table(clickhouse_database, clickhouse_client)
    return conn, clickhouse_database


# Used by Nokia PGW/SGW import DAGs to process JSONL files
def process_pgw_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name: str = None) -> None:
    """Process PGW/SGW JSONL files for import to ClickHouse"""
    from functions.insert_and_update.insert_pgw_sgw_operations import insert_pgw_jsonl_data
    from pathlib import Path
    
    try:
        # Log the directory being used
        logging.info(f" Using PGW directory: {processed_data_dir}")
        
        # Ensure directory exists
        if not processed_data_dir.exists():
            logging.warning(f" Directory does not exist: {processed_data_dir}")
            return
        
        # Get all files with specified extensions
        all_files = []
        for ext in file_types:
            all_files.extend(processed_data_dir.glob(f"*{ext}"))
        
        logging.info(f" Found {len(all_files)} PGW/SGW files in directory")
        
        if not all_files:
            logging.warning(" No PGW/SGW files found with specified extensions")
            return
        
        processed_files = []
        invalid_files = []
        
        # Process each file
        for file_path in all_files:
            if file_path.name.startswith('.'):
                continue
            try:
                # Get file information
                file_name = file_path.name
                file_type = file_path.suffix
                filesize_compressed = None
                filesize_uncompressed = None
                
                # Handle filename and filetype
                if str(file_path).endswith('.gz'):
                    # For compressed files, remove .gz from filename
                    file_name = file_path.stem
                    file_type = None
                    filesize_compressed = file_path.stat().st_size
                    with gzip.open(file_path, 'rt') as f:
                        filesize_uncompressed = len(f.read().encode('utf-8'))
                else:
                    # For uncompressed files
                    file_name = file_path.name
                    file_type = file_path.suffix
                    filesize_uncompressed = file_path.stat().st_size
                
                # Acquire atomic import lock
                acquired, task_id, reason = acquire_import_task_lock(conn, file_path, 'pgw_sgw', task_name=task_name)
                if not acquired:
                    if reason == 'completed':
                        logging.info(f" File {file_name} has already been processed (task_id: {task_id})")
                        continue
                    if reason == 'processing':
                        logging.info(f" Skipping file (being processed by another task): {file_name}")
                        logging.info(f"⏭️ Skipping file (being processed by another task): {file_name}")
                        continue
                    logging.error(f"❌ Could not acquire import lock for {file_name} (reason: {reason})")
                    continue
                
                logging.info(f"📥 Processing PGW file: {file_name}")
                
                # Start timing
                start_time = time.time()
                
                # Import the JSONL file to ClickHouse
                import_successful, row_count = insert_pgw_jsonl_data(
                    str(file_path),
                    'pgw_sgw',
                    clickhouse_database,
                    str(task_id)
                )
                
                if import_successful:
                    logging.info(f"✅ Bulk import complete for {file_path}")
                else:
                    logging.error(f"❌ Bulk import failed for {file_path}")
                    invalid_files.append(file_path)
                    mistake_dir = ensure_pgw_sgw_error_directory_exists()
                    mistake_file_path = mistake_dir / file_name
                    shutil.move(str(file_path), str(mistake_file_path))
                    logging.info(f"⚠️ Moved failed file to error directory: {mistake_file_path}")
                    continue
                
                # Calculate execution time
                execution_time = int((time.time() - start_time) * 1000)
                
                # Update task status to completed in PostgreSQL
                update_task_status(
                    conn,
                    task_id,
                    'completed',
                    execution_time=execution_time,
                    row_count=row_count
                )
                
                # Delete the file after successful import
                delete_file(file_path)
                processed_files.append(file_path)
                logging.info(f"✅ Successfully imported {file_name} in {execution_time}ms ({row_count} records)")
                
            except Exception as e:
                error_msg = str(e)
                logging.error(f"❌ Error importing PGW file {file_name}: {error_msg}")
                if 'task_id' in locals():
                    update_task_status(conn, task_id, 'failed', error=error_msg)
                invalid_files.append(file_path)
                continue
            
            # Add a small delay between files
            time.sleep(1)
        
        # Print processing summary
        logging.info("="*50)
        logging.info(f"📊 PGW/SGW Import Summary:")
        logging.info(f"✅ Successfully imported files: {len(processed_files)}")
        if processed_files:
            logging.info(f"📄 Imported files: {', '.join(f.name for f in processed_files)}")
        logging.info(f"📄 Total invalid files: {len(invalid_files)}")
        if invalid_files:
            logging.info(f"⚠️ Invalid files: {', '.join(f.name for f in invalid_files)}")
        logging.info("="*50)
        
    except Exception as e:
        logging.error(f"❌ Error in process_pgw_import_files: {str(e)}")
        raise


# Used by Nokia PGW/SGW import DAGs to process CSV files
def process_pgw_sgw_csv_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name: str = None) -> None:
    """Process PGW/SGW CSV files for import to ClickHouse."""
    from functions.insert_and_update.insert_pgw_sgw_operations import insert_pgw_csv_data
    from pathlib import Path

    try:
        logging.info(f"📂 Using PGW/SGW CSV directory: {processed_data_dir}")

        if not processed_data_dir.exists():
            logging.warning(f"⚠️ Directory does not exist: {processed_data_dir}")
            return

        all_files = []
        for ext in file_types:
            all_files.extend(processed_data_dir.glob(f"*{ext}"))

        logging.info(f"📁 Found {len(all_files)} PGW/SGW CSV files in directory")

        if not all_files:
            logging.warning("⚠️ No PGW/SGW CSV files found with specified extensions")
            return

        processed_files = []
        invalid_files = []

        for file_path in all_files:
            if file_path.name.startswith('.'):
                continue
            task_id = None
            try:
                file_name = file_path.name
                file_type = file_path.suffix
                filesize_compressed = None
                filesize_uncompressed = None

                if str(file_path).endswith('.gz'):
                    file_name = file_path.stem
                    file_type = None
                    filesize_compressed = file_path.stat().st_size
                    with gzip.open(file_path, 'rt') as f:
                        filesize_uncompressed = len(f.read().encode('utf-8'))
                else:
                    file_name = file_path.name
                    file_type = file_path.suffix
                    filesize_uncompressed = file_path.stat().st_size

                acquired, task_id, reason = acquire_import_task_lock(conn, file_path, 'pgw_sgw_csv', task_name=task_name)
                if not acquired:
                    if reason == 'completed':
                        logging.info(f"ℹ️ File {file_name} has already been processed (task_id: {task_id})")
                        continue
                    if reason == 'processing':
                        logging.info(f"⏭️ Skipping file (being processed by another task): {file_name}")
                        continue
                    logging.error(f"❌ Could not acquire import lock for {file_name} (reason: {reason})")
                    continue

                if filesize_compressed is not None:
                    logging.info(
                        f"📥 Processing PGW/SGW CSV file: {file_name} "
                        f"(Type: {file_type or 'compressed'}, Compressed: {filesize_compressed / 1024:.2f} KB, "
                        f"Uncompressed: {filesize_uncompressed / 1024:.2f} KB)"
                    )
                else:
                    logging.info(f"📥 Processing PGW/SGW CSV file: {file_name} (Type: {file_type}, Size: {filesize_uncompressed / 1024:.2f} KB)")

                start_time = time.time()
                import_successful, row_count = insert_pgw_csv_data(
                    file_path,
                    'pgw_sgw_csv',
                    clickhouse_database,
                    task_id
                )

                if import_successful:
                    logging.info(f"✅ Bulk import complete for {file_path}")
                else:
                    logging.error(f"❌ Bulk import failed for {file_path}")
                    invalid_files.append(file_path)
                    mistake_dir = ensure_pgw_sgw_csv_error_directory_exists()
                    mistake_file_path = mistake_dir / file_path.name
                    shutil.move(str(file_path), str(mistake_file_path))
                    logging.info(f"⚠️ Moved failed file to error directory: {mistake_file_path}")
                    continue

                execution_time = int((time.time() - start_time) * 1000)
                update_task_status(
                    conn,
                    task_id,
                    'completed',
                    execution_time=execution_time,
                    row_count=row_count
                )

                delete_file(file_path)
                processed_files.append(file_path)
                logging.info(f"✅ Successfully imported {file_name} in {execution_time}ms ({row_count} records)")

            except Exception as e:
                error_msg = str(e)
                logging.error(f"❌ Error importing PGW/SGW CSV file {file_name}: {error_msg}")
                if 'task_id' in locals():
                    update_task_status(conn, task_id, 'failed', error=error_msg)
                invalid_files.append(file_path)
                continue

            time.sleep(1)

        logging.info("="*50)
        logging.info("📊 PGW/SGW CSV Import Summary:")
        logging.info(f"✅ Successfully imported files: {len(processed_files)}")
        if processed_files:
            logging.info(f"📄 Imported files: {', '.join(f.name for f in processed_files)}")
        logging.info(f"📄 Total invalid files: {len(invalid_files)}")
        if invalid_files:
            logging.info(f"⚠️ Invalid files: {', '.join(f.name for f in invalid_files)}")
        logging.info("="*50)

    except Exception as e:
        logging.error(f"❌ Error in process_pgw_sgw_csv_import_files: {str(e)}")
        raise


# Used by Nokia SGSN import DAGs to process JSONL files
def process_sgsn_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name: str = None) -> None:
    """Process SGSN JSONL files for import to ClickHouse"""
    from functions.insert_and_update.insert_sgsn_operations import insert_sgsn_jsonl_data
    from pathlib import Path
    
    try:
        # Log the directory being used
        logging.info(f"📂 Using SGSN directory: {processed_data_dir}")
        
        # Ensure directory exists
        if not processed_data_dir.exists():
            logging.warning(f"⚠️ Directory does not exist: {processed_data_dir}")
            return
        
        # Get all files with specified extensions
        all_files = []
        for ext in file_types:
            all_files.extend(processed_data_dir.glob(f"*{ext}"))
        
        logging.info(f"📁 Found {len(all_files)} SGSN files in directory")
        
        if not all_files:
            logging.warning("⚠️ No SGSN files found with specified extensions")
            return
        
        processed_files = []
        invalid_files = []
        
        # Process each file
        for file_path in all_files:
            try:
                # Get file information
                file_name = file_path.name
                file_type = file_path.suffix
                filesize_compressed = None
                filesize_uncompressed = None
                
                # Handle filename and filetype
                if str(file_path).endswith('.gz'):
                    # For compressed files, remove .gz from filename
                    file_name = file_path.stem
                    file_type = None
                    filesize_compressed = file_path.stat().st_size
                    with gzip.open(file_path, 'rt') as f:
                        filesize_uncompressed = len(f.read().encode('utf-8'))
                else:
                    # For uncompressed files
                    file_name = file_path.name
                    file_type = file_path.suffix
                    filesize_uncompressed = file_path.stat().st_size
                
                # Acquire atomic import lock
                acquired, task_id, reason = acquire_import_task_lock(conn, file_path, 'sgsn', task_name=task_name)
                if not acquired:
                    if reason == 'completed':
                        logging.info(f"ℹ️ File {file_name} has already been processed (task_id: {task_id})")
                        continue
                    if reason == 'processing':
                        logging.info(f"⏭️ Skipping file (being processed by another task): {file_name}")
                        continue
                    logging.error(f"❌ Could not acquire import lock for {file_name} (reason: {reason})")
                    continue
                
                logging.info(f"📥 Processing SGSN file: {file_name}")
                
                # Start timing
                start_time = time.time()
                
                # Import the JSONL file to ClickHouse
                import_successful, row_count = insert_sgsn_jsonl_data(
                    file_path,
                    clickhouse_database,
                    task_id
                )
                
                if import_successful:
                    logging.info(f"✅ Bulk import complete for {file_path}")
                else:
                    logging.error(f"❌ Bulk import failed for {file_path}")
                    invalid_files.append(file_path)
                    mistake_dir = ensure_sgsn_error_directory_exists()
                    mistake_file_path = mistake_dir / file_name
                    shutil.move(str(file_path), str(mistake_file_path))
                    logging.info(f"⚠️ Moved failed file to error directory: {mistake_file_path}")
                    continue
                
                # Calculate execution time
                execution_time = int((time.time() - start_time) * 1000)
                
                # Update task status to completed in PostgreSQL
                update_task_status(
                    conn,
                    task_id,
                    'completed',
                    execution_time=execution_time,
                    row_count=row_count
                )
                
                # Delete the file after successful import
                delete_file(file_path)
                processed_files.append(file_path)
                logging.info(f"✅ Successfully imported {file_name} in {execution_time}ms ({row_count} records)")
                
            except Exception as e:
                error_msg = str(e)
                logging.error(f"❌ Error importing SGSN file {file_name}: {error_msg}")
                if 'task_id' in locals():
                    update_task_status(conn, task_id, 'failed', error=error_msg)
                invalid_files.append(file_path)
                continue
            
            # Add a small delay between files
            time.sleep(1)
        
        # Print processing summary
        logging.info("="*50)
        logging.info(f"📊 SGSN Import Summary:")
        logging.info(f"✅ Successfully imported files: {len(processed_files)}")
        if processed_files:
            logging.info(f"📄 Imported files: {', '.join(f.name for f in processed_files)}")
        logging.info(f"📄 Total invalid files: {len(invalid_files)}")
        if invalid_files:
            logging.info(f"⚠️ Invalid files: {', '.join(f.name for f in invalid_files)}")
        logging.info("="*50)
        
    except Exception as e:
        logging.error(f"❌ Error in process_sgsn_import_files: {str(e)}")
        raise


# Used by Ericsson SDP import DAGs to process JSONL files
def process_sdp_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name: str = None) -> None:
    """Process SDP JSONL files for import to ClickHouse"""
    from functions.insert_and_update.insert_sdp_operations import insert_sdp_jsonl_data
    from pathlib import Path
    
    try:
        # Log the directory being used
        logging.info(f"📂 Using SDP directory: {processed_data_dir}")
        
        # Ensure directory exists
        if not processed_data_dir.exists():
            logging.warning(f"⚠️ Directory does not exist: {processed_data_dir}")
            return
        
        # Get all files with specified extensions
        all_files = []
        for ext in file_types:
            all_files.extend(processed_data_dir.glob(f"*{ext}"))
        
        logging.info(f"📁 Found {len(all_files)} SDP files in directory")
        
        if not all_files:
            logging.warning("⚠️ No SDP files found with specified extensions")
            return
        
        processed_files = []
        invalid_files = []
        
        # Process each file
        for file_path in all_files:
            try:
                # Get file information
                file_name = file_path.name
                file_type = file_path.suffix
                filesize_compressed = None
                filesize_uncompressed = None
                
                # Handle filename and filetype
                if str(file_path).endswith('.gz'):
                    # For compressed files, remove .gz from filename
                    file_name = file_path.stem
                    file_type = None
                    filesize_compressed = file_path.stat().st_size
                    with gzip.open(file_path, 'rt') as f:
                        filesize_uncompressed = len(f.read().encode('utf-8'))
                else:
                    # For uncompressed files
                    file_name = file_path.name
                    file_type = file_path.suffix
                    filesize_uncompressed = file_path.stat().st_size
                
                # Acquire atomic import lock
                acquired, task_id, reason = acquire_import_task_lock(conn, file_path, 'sdp', task_name=task_name)
                if not acquired:
                    if reason == 'completed':
                        logging.info(f"ℹ️ File {file_name} has already been processed (task_id: {task_id})")
                        continue
                    if reason == 'processing':
                        logging.info(f"⏭️ Skipping file (being processed by another task): {file_name}")
                        continue
                    logging.error(f"❌ Could not acquire import lock for {file_name} (reason: {reason})")
                    continue
                
                logging.info(f"📥 Processing SDP file: {file_name}")
                
                # Start timing
                start_time = time.time()
                
                # Import the JSONL file to ClickHouse
                import_successful, row_count = insert_sdp_jsonl_data(
                    file_path,
                    clickhouse_database,
                    task_id
                )
                
                if import_successful:
                    logging.info(f"✅ Bulk import complete for {file_path}")
                else:
                    logging.error(f"❌ Bulk import failed for {file_path}")
                    invalid_files.append(file_path)
                    mistake_dir = ensure_sdp_error_directory_exists()
                    mistake_file_path = mistake_dir / file_name
                    shutil.move(str(file_path), str(mistake_file_path))
                    logging.info(f"⚠️ Moved failed file to error directory: {mistake_file_path}")
                    continue
                
                # Calculate execution time
                execution_time = int((time.time() - start_time) * 1000)
                
                # Update task status to completed in PostgreSQL
                update_task_status(
                    conn,
                    task_id,
                    'completed',
                    execution_time=execution_time,
                    row_count=row_count
                )
                
                # Delete the file after successful import
                delete_file(file_path)
                processed_files.append(file_path)
                logging.info(f"✅ Successfully imported {file_name} in {execution_time}ms ({row_count} records)")
                
            except Exception as e:
                error_msg = str(e)
                logging.error(f"❌ Error importing SDP file {file_name}: {error_msg}")
                if 'task_id' in locals():
                    update_task_status(conn, task_id, 'failed', error=error_msg)
                invalid_files.append(file_path)
                continue
            
            # Add a small delay between files
            time.sleep(1)
        
        # Print processing summary
        logging.info("="*50)
        logging.info(f"📊 SDP Import Summary:")
        logging.info(f"✅ Successfully imported files: {len(processed_files)}")
        if processed_files:
            logging.info(f"📄 Imported files: {', '.join(f.name for f in processed_files)}")
        logging.info(f"📄 Total invalid files: {len(invalid_files)}")
        if invalid_files:
            logging.info(f"⚠️ Invalid files: {', '.join(f.name for f in invalid_files)}")
        logging.info("="*50)
        
    except Exception as e:
        logging.error(f"❌ Error in process_sdp_import_files: {str(e)}")
        raise


# Used by Ericsson AIR import DAGs to process JSONL files
def process_air_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name: str = None) -> None:
    """Process AIR JSONL files for import to ClickHouse"""
    from functions.insert_and_update.insert_air_operations import insert_air_jsonl_data
    from pathlib import Path
    
    try:
        # Log the directory being used
        logging.info(f"📂 Using AIR directory: {processed_data_dir}")
        
        # Get all files with specified extensions
        all_files = []
        for ext in file_types:
            all_files.extend(processed_data_dir.glob(f"*{ext}"))
        
        logging.info(f"📁 Found {len(all_files)} AIR files in directory")
        
        if not all_files:
            logging.warning("⚠️ No AIR files found with specified extensions")
            return
        
        processed_files = []
        invalid_files = []
        
        # Process each file
        for file_path in all_files:
            try:
                # Get file information
                file_name = file_path.name
                file_type = file_path.suffix
                filesize_compressed = None
                filesize_uncompressed = None
                
                # Handle filename and filetype
                if str(file_path).endswith('.gz'):
                    # For compressed files
                    file_name = file_path.stem
                    file_type = None
                    filesize_compressed = file_path.stat().st_size
                    with gzip.open(file_path, 'rt') as f:
                        filesize_uncompressed = len(f.read().encode('utf-8'))
                else:
                    # For uncompressed files
                    file_name = file_path.name
                    file_type = file_path.suffix
                    filesize_uncompressed = file_path.stat().st_size
                
                # Acquire atomic import lock
                acquired, task_id, reason = acquire_import_task_lock(conn, file_path, 'air', task_name=task_name)
                if not acquired:
                    if reason == 'completed':
                        logging.info(f"ℹ️ File {file_name} has already been processed (task_id: {task_id})")
                        continue
                    if reason == 'processing':
                        logging.info(f"⏭️ Skipping file (being processed by another task): {file_name}")
                        continue
                    logging.error(f"❌ Could not acquire import lock for {file_name} (reason: {reason})")
                    continue
                
                logging.info(f"📥 Processing AIR file: {file_name}")
                
                # Start timing
                start_time = time.time()
                
                # Import the JSONL file to ClickHouse
                import_successful, row_count = insert_air_jsonl_data(
                    file_path,
                    clickhouse_database,
                    task_id
                )
                
                # Calculate execution time
                execution_time = int((time.time() - start_time) * 1000)
                
                if not import_successful:
                    logging.error(f"❌ Failed to import {file_name}")
                    update_task_status(
                        conn=conn,
                        task_id=task_id,
                        status='failed',
                        error='Import failed',
                        execution_time=execution_time,
                        row_count=0
                    )
                    invalid_files.append(file_path)
                    mistake_dir = ensure_air_error_directory_exists()
                    mistake_file_path = mistake_dir / file_name
                    try:
                        shutil.move(str(file_path), str(mistake_file_path))
                        logging.info(f"⚠️ Moved failed file to error directory: {mistake_file_path}")
                    except Exception as move_error:
                        logging.warning(f"⚠️ Could not move file to error directory: {move_error}")
                    continue
                
                # Update task status to completed
                update_task_status(
                    conn=conn,
                    task_id=task_id,
                    status='completed',
                    execution_time=execution_time,
                    row_count=row_count
                )
                
                # Delete the file after successful import
                delete_file(file_path)
                processed_files.append(file_path)
                logging.info(f"✅ Successfully imported {file_name} in {execution_time}ms ({row_count} records)")
                
            except Exception as e:
                error_msg = str(e)
                logging.error(f"❌ Error processing {file_path.name}: {error_msg}")
                if 'task_id' in locals():
                    update_task_status(conn, task_id, 'failed', error=error_msg)
                invalid_files.append(file_path)
                mistake_dir = ensure_air_error_directory_exists()
                mistake_file_path = mistake_dir / file_path.name
                try:
                    shutil.move(str(file_path), str(mistake_file_path))
                    logging.info(f"⚠️ Moved failed file to error directory: {mistake_file_path}")
                except Exception as move_error:
                    logging.warning(f"⚠️ Could not move file to error directory: {move_error}")
                continue
        
        # Summary
        logging.info("="*50)
        logging.info(f"📊 AIR Import Summary:")
        logging.info(f"📄 Total files processed: {len(processed_files)}")
        if processed_files:
            logging.info(f"📄 Imported files: {', '.join(f.name for f in processed_files)}")
        logging.info(f"📄 Total invalid files: {len(invalid_files)}")
        if invalid_files:
            logging.info(f"⚠️ Invalid files: {', '.join(f.name for f in invalid_files)}")
        logging.info("="*50)
        
    except Exception as e:
        logging.error(f"❌ Error in process_air_import_files: {str(e)}")
        raise


# Used by Ericsson CCN/OCC import DAGs to process JSONL files
def process_ccn_occ_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name: str = None) -> None:
    """Process CCN/OCC JSONL files for import to ClickHouse"""
    from functions.insert_and_update.insert_ccn_occ_operations import insert_ccn_occ_jsonl_data
    from pathlib import Path
    
    try:
        # Log the directory being used
        logging.info(f"📂 Using CCN/OCC directory: {processed_data_dir}")
        
        # Get all files with specified extensions
        all_files = []
        for ext in file_types:
            all_files.extend(processed_data_dir.glob(f"*{ext}"))
        
        logging.info(f"📁 Found {len(all_files)} CCN/OCC files in directory")
        
        if not all_files:
            logging.warning("⚠️ No CCN/OCC files found with specified extensions")
            return
        
        processed_files = []
        invalid_files = []
        
        # Process each file
        for file_path in all_files:
            try:
                # Get file information
                file_name = file_path.name
                file_type = file_path.suffix
                filesize_compressed = None
                filesize_uncompressed = None
                
                # Handle filename and filetype
                if str(file_path).endswith('.gz'):
                    # For compressed files
                    file_name = file_path.stem
                    file_type = None
                    filesize_compressed = file_path.stat().st_size
                    with gzip.open(file_path, 'rt') as f:
                        filesize_uncompressed = len(f.read().encode('utf-8'))
                else:
                    # For uncompressed files
                    file_name = file_path.name
                    file_type = file_path.suffix
                    filesize_uncompressed = file_path.stat().st_size
                
                # Acquire atomic import lock
                acquired, task_id, reason = acquire_import_task_lock(conn, file_path, 'ccn_occ', task_name=task_name)
                if not acquired:
                    if reason == 'completed':
                        logging.info(f"ℹ️ File {file_name} has already been processed (task_id: {task_id})")
                        continue
                    if reason == 'processing':
                        logging.info(f"⏭️ Skipping file (being processed by another task): {file_name}")
                        continue
                    logging.error(f"❌ Could not acquire import lock for {file_name} (reason: {reason})")
                    continue
                
                logging.info(f"📥 Processing CCN/OCC file: {file_name}")
                
                # Start timing
                start_time = time.time()
                
                # Import the JSONL file to ClickHouse
                import_successful, row_count = insert_ccn_occ_jsonl_data(
                    file_path,
                    clickhouse_database,
                    task_id
                )
                
                # Calculate execution time
                execution_time = int((time.time() - start_time) * 1000)
                
                if not import_successful:
                    logging.error(f"❌ Failed to import {file_name}")
                    update_task_status(
                        conn=conn,
                        task_id=task_id,
                        status='failed',
                        error='Import failed',
                        execution_time=execution_time,
                        row_count=0
                    )
                    invalid_files.append(file_path)
                    continue
                
                # Update task status to completed
                update_task_status(
                    conn=conn,
                    task_id=task_id,
                    status='completed',
                    execution_time=execution_time,
                    row_count=row_count
                )
                
                # Delete the file after successful import
                delete_file(file_path)
                processed_files.append(file_path)
                logging.info(f"✅ Successfully imported {file_name} in {execution_time}ms ({row_count} records)")
                
            except Exception as e:
                error_msg = str(e)
                logging.error(f"❌ Error processing {file_path.name}: {error_msg}")
                if 'task_id' in locals():
                    update_task_status(conn, task_id, 'failed', error=error_msg)
                invalid_files.append(file_path)
                mistake_dir = ensure_ccn_occ_error_directory_exists()
                mistake_file_path = mistake_dir / file_path.name
                try:
                    shutil.move(str(file_path), str(mistake_file_path))
                    logging.info(f"⚠️ Moved failed file to error directory: {mistake_file_path}")
                except Exception as move_error:
                    logging.warning(f"⚠️ Could not move file to error directory: {move_error}")
                continue
        
        # Summary
        logging.info("="*50)
        logging.info(f"📊 CCN/OCC Import Summary:")
        logging.info(f"📄 Total files processed: {len(processed_files)}")
        if processed_files:
            logging.info(f"📄 Imported files: {', '.join(f.name for f in processed_files)}")
        logging.info(f"📄 Total invalid files: {len(invalid_files)}")
        if invalid_files:
            logging.info(f"⚠️ Invalid files: {', '.join(f.name for f in invalid_files)}")
        logging.info("="*50)
        
    except Exception as e:
        logging.error(f"❌ Error in process_ccn_occ_import_files: {str(e)}")
        raise
