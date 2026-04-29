import logging
import re
import os
from pathlib import Path
from datetime import datetime, timezone
from airflow.sdk import Variable

from functions.insert_and_update.insert_operations import insert_file_processing_record
from functions.insert_and_update.record_updates import mark_file_processed
from functions.status_check.file_status_check import is_file_stuck_processing
from functions.status_check.file_status_check import is_file_processing
from functions.status_check.file_status_check import is_file_processed

# Used by copy dags to setup common environment for copy operations
def setup_copy_environment(context)-> tuple:
    """Setup common environment for copy operations
    
    Args:
        context: Airflow context
            
    Returns:
        tuple: (conn, sftp_hook, clickhouse_database, clickhouse_client, sftp_downloads_dir)
    """
    try:
        # Lazy imports to keep DAG parse/import fast (avoid heavy deps at module import time)
        from functions.authentication.postgres_auth import get_postgres_connection
        from functions.tables.table_creations import create_processed_files_table
        from functions.authentication.clickhouse_auth import get_clickhouse_native_client
        from airflow.providers.sftp.hooks.sftp import SFTPHook
        from functions.directory_stuff.directory_management import ensure_pcap_sftp_downloads_exist
        from functions.directory_stuff.directory_management import ensure_pcmd_sftp_downloads_exist
        from functions.directory_stuff.directory_management import (
            ensure_pgw_sgw_downloads_exist,
            ensure_sgsn_downloads_exist,
            ensure_sdp_downloads_exist,
            ensure_air_downloads_exist,
            ensure_ccn_occ_downloads_exist,
        )

        sftp_conn_id = Variable.get(context.get('use_sftp_conn_id_var'), 'sftp_1')
        max_files_per_run_var = Variable.get(context.get('max_files_per_run_var'), 4)
        profile_mask_var = Variable.get(context.get('profile_mask_var'),None)
                
                
        # Get PostgreSQL connection for processed files
        conn = get_postgres_connection()
        
        # Create processed files table if it doesn't exist
        schema=os.environ.get("POSTGRES_SCHEMA")
        create_processed_files_table(conn, schema)
        
        # Create a single ClickHouse client for all operations
        clickhouse_client = get_clickhouse_native_client()
        clickhouse_database = os.environ.get("CLICKHOUSE_DATABASE")
        
        # Create SFTP connection
        sftp_hook = SFTPHook(ssh_conn_id=sftp_conn_id)
        
        # Create appropriate downloads directory based on server name (strict, no fallback)
        server_name = context.get('server_name', '')
        name_norm = server_name.strip().upper() if isinstance(server_name, str) else ''
        if name_norm.startswith('PCMD_'):
            # Pattern: PCMD_<SRC>
            try:
                src = server_name.split('_', 1)[1].lower()
                sftp_downloads_dir = ensure_pcmd_sftp_downloads_exist(src)
            except Exception as e:
                raise ValueError(f"Invalid PCMD server_name '{server_name}': {e}")
        elif name_norm == 'PCAP':
            sftp_downloads_dir = ensure_pcap_sftp_downloads_exist()
        elif name_norm == 'PGW_SGW':
            sftp_downloads_dir = ensure_pgw_sgw_downloads_exist()
        elif name_norm == 'SGSN':
            sftp_downloads_dir = ensure_sgsn_downloads_exist()
        elif name_norm == 'SDP':
            sftp_downloads_dir = ensure_sdp_downloads_exist()
        elif name_norm == 'AIR':
            sftp_downloads_dir = ensure_air_downloads_exist()
        elif name_norm == 'CCN_OCC':
            sftp_downloads_dir = ensure_ccn_occ_downloads_exist()
        else:
            raise ValueError(f"Unknown server_name '{server_name}'. Configure a downloads directory handler.")
        
        logging.info(f" SFTP: sftp://{sftp_conn_id}")
        logging.info(f" Output: {sftp_downloads_dir}")
        logging.info(f" Profile mask configured: {profile_mask_var}")
        logging.info(f" Max files per run set to: {max_files_per_run_var}")

        return conn, sftp_hook, clickhouse_database, clickhouse_client, sftp_downloads_dir
    except Exception as e:
        logging.error(f" Error in setup_copy_environment: {str(e)}")
        raise

# Used by copy dags to process files from SFTP
def process_single_file(context, file_info: dict, sftp_hook, sftp_downloads_dir: Path, conn, clickhouse_database, clickhouse_client) -> tuple[bool, bool, str]:
    """Process a single file from SFTP to local storage"""
    file_path = Path(file_info['file_path'])
    file_name = file_info['file_name']
    profile_mask_key = context.get('profile_mask_var')
    profile_mask = Variable.get(profile_mask_key, None) if profile_mask_key else None
    server_name = context.get('server_name', 'PCAP')  # Get server name from context

    # Use more specific dag_type per source to allow targeted cleanup
    server_norm = server_name.strip().upper() if isinstance(server_name, str) else 'PCAP'
    if server_norm == 'PCAP':
        dag_type = 'pcap_copier'
    elif server_norm == 'PCMD_KTS':
        dag_type = 'pcmd_copier_kts'
    elif server_norm == 'PCMD_TBLS':
        dag_type = 'pcmd_copier_tbls'
    else:
        raise ValueError(f"Unknown server_name '{server_name}'. Must be PCAP, PCMD_KTS, or PCMD_TBLS")

    # Skip dotfiles (files starting with '.')
    if isinstance(file_name, str) and file_name.startswith('.'):
        return False, True, 'dotfile'

    # Handle profile mask - Airflow can return string "None" instead of None
    if profile_mask in [None, 'None', 'null', '']:
        profile_mask = None
    
    # If we have a profile mask, check if the file matches
    if profile_mask and not re.search(profile_mask, file_name):
        logging.info(f"SKIP: File doesn't match profile mask '{profile_mask}': {file_name}")
        return False, True, 'profile_mask'  # Not processed, skipped
    
    if profile_mask:
        # logging.info(f"MATCH: File matches profile mask '{profile_mask}': {file_name}")
        pass
    else:
        # logging.info(f"NO_MASK: No profile mask configured, processing file: {file_name}")
        pass
    
    sftp_downloads_file_path = sftp_downloads_dir / file_name
    # Sanitize local filename: replace colons with hyphens (colons invalid in filenames on some filesystems)
    sanitized_file_name = file_name.replace(':', '-').lstrip('.')
    # Use a temp file name without leading dot to avoid SFTP server issues
    temp_file_path = sftp_downloads_dir / f"{sanitized_file_name}.tmp"
    
    #logging.info(f"------------------------------")
    #logging.info(f" Processing file:")
    #logging.info(f" Source: {file_path}")
    #logging.info(f" Destination: {sftp_downloads_file_path}")

    try:
        # Status checks and cleanup
        try:
            # First check if file is completed
            if is_file_processed(conn, file_path, dag_type):
                logging.debug(f"✅ File already completed: {file_name}")
                return False, True, 'completed'  # Not processed, skipped
            
            # Check for stuck processing files (use simple elif pattern like PCAP processor)
            is_stuck = is_file_stuck_processing(conn, file_path, dag_type)
            if is_stuck:
                logging.warning(f"🔄 Found stuck processing file, will reprocess: {file_name}")
                # Continue with processing - don't skip stuck files (let insert_file_processing_record handle it)
            # Do not pre-skip on 'failed'. Let insert_file_processing_record() reacquire
            # queued/failed or reclaim stuck 'processing' (>30m). This unifies handling with processors.
        except Exception as status_exc:
            error_type = type(status_exc).__name__
            error_msg = str(status_exc)
            
            logging.error(f"❌ Status Check Failed for {file_name}:")
            logging.error(f"   🔍 Error type: {error_type}")
            logging.error(f"   💬 Error message: {error_msg}")
            
            # Optionally, mark as failed here
            try:
                detailed_error = f"{error_type}: {error_msg}" if error_msg else error_type
                mark_file_processed(conn, file_path, dag_type, status='failed', error=detailed_error, server=server_name)
            except Exception as mark_exc:
                mark_error_type = type(mark_exc).__name__
                logging.error(f"❌ Error marking file as failed during status check:")
                logging.error(f"   🔍 Error type: {mark_error_type}")
                logging.error(f"   💬 Error message: {mark_exc}")
            return False, False, 'status_check_error'

        # Mark as processing
        try:
            # Get task identifier for flow_name
            task_instance = context.get('task_instance') if context else None
            task_id = task_instance.task_id if task_instance else 'unknown'
            
            #logging.info(f"::::::::::::::::::::::::::::::")
            #logging.info(f" Attempting to mark file as processing: {file_name}")
            mark_result = insert_file_processing_record(conn, file_path, dag_type, task_name=task_id, server=server_name)
            if not mark_result:
                logging.info(f"⏭️ Skipping file (being processed by another task): {file_name}")
                return False, True, 'locked'  # Not processed, skipped
        except Exception as mark_exc:
            error_type = type(mark_exc).__name__
            error_msg = str(mark_exc)
            
            logging.error(f"❌ Mark Processing Failed for {file_name}:")
            logging.error(f"   🔍 Error type: {error_type}")
            logging.error(f"   💬 Error message: {error_msg}")
            
            try:
                detailed_error = f"{error_type}: {error_msg}" if error_msg else error_type
                mark_file_processed(conn, file_path, dag_type, status='failed', error=detailed_error, server=server_name)
            except Exception as mark2_exc:
                mark2_error_type = type(mark2_exc).__name__
                logging.error(f"❌ Error marking file as failed after insert_file_processing_record failure:")
                logging.error(f"   🔍 Error type: {mark2_error_type}")
                logging.error(f"   💬 Error message: {mark2_exc}")
            return False, False, 'mark_processing_error'

        # Remove existing file
        try:
            if sftp_downloads_file_path.exists():   
                logging.info(f" Removing existing sftp_downloads file: {sftp_downloads_file_path}")
                sftp_downloads_file_path.unlink()
        except Exception as rm_exc:
            logging.warning(f" Could not remove existing file {sftp_downloads_file_path}: {rm_exc}")

        # Download file
        try:
            logging.info(f"📁 Downloading: {file_path}")

            # Build list of candidate remote paths (with and without leading dot)
            remote_candidates = []
            primary_remote = str(file_path)
            remote_candidates.append(primary_remote)
            if isinstance(file_name, str) and file_name.startswith('.'):
                alt_name = file_name.lstrip('.')
                alt_remote = str(file_path.parent / alt_name)
                remote_candidates.append(alt_remote)

            # Ensure local download directory exists
            local_dir = temp_file_path.parent
            if not local_dir.exists():
                raise OSError(f"Local download directory does not exist: {local_dir}")

            # Manual SFTP streaming to local temp file
            sftp_client = sftp_hook.get_conn()
            downloaded = False
            last_err: Exception | None = None

            for candidate in remote_candidates:
                try:
                    logging.info(f"   Using remote path: {candidate}")
                    # Open remote file for reading
                    with sftp_client.open(candidate, 'rb') as remote_file:
                        # Explicitly create/truncate local temp file and stream contents
                        with open(temp_file_path, 'wb') as local_file:
                            while True:
                                chunk = remote_file.read(1024 * 64)
                                if not chunk:
                                    break
                                local_file.write(chunk)
                    downloaded = True
                    break
                except FileNotFoundError as e:
                    logging.warning(f"   Remote file not found at: {candidate}: {e}")
                    last_err = e
                    continue
                except Exception as e:
                    logging.error(f"   Error downloading from {candidate}: {type(e).__name__}: {e}")
                    last_err = e
                    break

            if not downloaded:
                if last_err is not None:
                    raise last_err
                raise FileNotFoundError(f"Failed to download file from any candidate path: {remote_candidates}")

            if not temp_file_path.exists():
                raise OSError(f"Failed to download file: {temp_file_path}")
            logging.info(f"✅ Download successful: {file_name}")
        except Exception as dl_exc:
            # Enhanced error logging for better diagnostics
            error_type = type(dl_exc).__name__
            error_msg = str(dl_exc)
            
            is_missing = (error_type == 'FileNotFoundError')
            log = logging.warning if is_missing else logging.error
            log(f"❌ SFTP Download {'Missing' if is_missing else 'Failed'} for {file_name}:")
            log(f"   🔍 Error type: {error_type}")
            log(f"   💬 Error message: {error_msg}")
            
            # Comprehensive diagnostics for SFTP download failures
            try:
                log(f"   🔍 Starting diagnostics for: {file_name}")
                # Establish a fresh SFTP connection for diagnostics to avoid using a closed socket
                sftp_client = None
                try:
                    from airflow.providers.sftp.hooks.sftp import SFTPHook
                    diag_conn_id_key = context.get('use_sftp_conn_id_var')
                    diag_conn_id = Variable.get(diag_conn_id_key, 'sftp_1') if diag_conn_id_key else 'sftp_1'
                    diag_hook = SFTPHook(ssh_conn_id=diag_conn_id)
                    sftp_client = diag_hook.get_conn()
                except Exception as conn_exc:
                    log(f"   ⚠️ Could not establish SFTP connection for diagnostics: {type(conn_exc).__name__}: {conn_exc}")
                    sftp_client = None
                
                # 1. Check if remote file exists and get detailed info
                try:
                    file_size = None
                    file_mode = None
                    file_mtime = None
                    if sftp_client:
                        try:
                            file_stat = sftp_client.stat(str(file_path))
                            file_size = file_stat.st_size
                            file_mode = file_stat.st_mode
                            file_mtime = datetime.fromtimestamp(file_stat.st_mtime, tz=timezone.utc).isoformat()
                        except Exception as stat_exc:
                            log(f"   ⚠️ Could not stat remote file: {type(stat_exc).__name__}: {stat_exc}")
                    else:
                        log(f"   ⚠️ Could not establish SFTP connection for diagnostics")
                    
                    size_str = f"{file_size:,}" if isinstance(file_size, (int, float)) else "unknown"
                    mb_str = f"{file_size/1024/1024:.2f} MB" if isinstance(file_size, (int, float)) else "unknown"
                    mtime_str = file_mtime if isinstance(file_mtime, str) else "unknown"
                    mode_str = oct(file_mode) if isinstance(file_mode, int) else "unknown"
                    log(f"   📊 Remote file exists - Size: {size_str} bytes ({mb_str})")
                    log(f"   📅 Modified: {mtime_str}")
                    log(f"   🔐 File permissions: {mode_str}")
                    
                    # Check if file is readable
                    try:
                        with sftp_client.open(str(file_path), 'rb') as test_file:
                            # Try to read first 1KB to test readability
                            test_chunk = test_file.read(1024)
                            log(f"   ✅ File is readable - Read {len(test_chunk)} bytes successfully")
                    except PermissionError:
                        log(f"   🚫 File exists but is NOT readable - Permission denied")
                    except Exception as read_exc:
                        log(f"   ❌ File read test failed: {type(read_exc).__name__}: {read_exc}")
                        
                except FileNotFoundError:
                    log(f"   ❌ Remote file does not exist on SFTP server")
                except PermissionError:
                    log(f"   🔒 Permission denied accessing remote file metadata")
                except Exception as stat_exc:
                    log(f"   ⚠️ Could not stat remote file: {type(stat_exc).__name__}: {stat_exc}")
                
                # 2. Check local directory and disk space
                try:
                    local_dir = temp_file_path.parent
                    if local_dir.exists():
                        # Check disk space
                        disk_usage = os.statvfs(local_dir)
                        free_space = disk_usage.f_frsize * disk_usage.f_bavail
                        total_space = disk_usage.f_frsize * disk_usage.f_blocks
                        used_space = total_space - free_space
                        
                        log(f"      Free: {free_space/1024/1024:.2f} MB")
                        log(f"      Used: {used_space/1024/1024:.2f} MB")
                        log(f"      Total: {total_space/1024/1024:.2f} MB")
                        
                        if file_size and free_space < file_size * 2:
                            log(f"   ⚠️ Insufficient disk space for download (need {file_size*2/1024/1024:.2f} MB)")
                        
                        # Check directory permissions
                        dir_stat = local_dir.stat()
                        log(f"   📁 Local directory permissions: {oct(dir_stat.st_mode)}")
                    else:
                        log(f"   ❌ Local directory does not exist: {local_dir}")
                except Exception as local_exc:
                    log(f"   ⚠️ Could not check local directory: {type(local_exc).__name__}: {local_exc}")
                
                # 3. Check file existence in directory listing
                # 3. Check file existence in directory listing
                if sftp_client:
                    try:
                        parent_dir = os.path.dirname(str(file_path))
                        target_filename = os.path.basename(str(file_path))
                        log(f"   🔍 Searching in directory: {parent_dir}")
                        log(f"   🔍 Looking for file: {target_filename}")
                        
                        dir_list = sftp_client.listdir(parent_dir)
                        
                        if target_filename in dir_list:
                            log(f"   ✅ File EXISTS in directory: {target_filename}")
                        else:
                            log(f"   ❌ File NOT FOUND in directory: {target_filename}")
                            # Show first few MME files for comparison
                            mme_files = [f for f in dir_list if 'MME' in f][:5]
                            log(f"   📋 Sample MME files: {mme_files}")
                            
                            # Check if there are any files with similar timestamps
                            similar_time_files = [f for f in dir_list if '2025-10-01.12:' in f][:3]
                            if similar_time_files:
                                log(f"   📋 Similar time files: {similar_time_files}")
                    except Exception as dir_exc:
                        log(f"   ❌ Directory check failed: {dir_exc}")
                else:
                    log(f"   ⏭️ Skipping directory listing - no diagnostic SFTP connection")

                # Close diagnostic SFTP connection
                try:
                    if sftp_client:
                        sftp_client.close()
                except Exception:
                    pass

            except Exception as diag_exc:
                log(f"   ⚠️ Could not perform diagnostics: {type(diag_exc).__name__}: {diag_exc}")
            
            try:
                if temp_file_path.exists():
                    temp_file_path.unlink()
            except Exception as cleanup_exc:
                log(f"   ⚠️ Error cleaning up temp file after download failure: {cleanup_exc}")
            try:
                # Store detailed error in database
                detailed_error = f"{error_type}: {error_msg}" if error_msg else error_type
                mark_file_processed(conn, file_path, dag_type, status='failed', error=detailed_error, server=server_name)
                
                # Mark as failed in ClickHouse so it won't be queried again
                try:
                    server_name = context.get('server_name', 'PCAP')
                    escaped_file_path = file_info['file_path'].replace("'", "\\'")
                    escaped_server_name = str(server_name).replace("'", "\\'")
                    
                    update_query = f"""
                    ALTER TABLE {clickhouse_database}._sftp_files
                    UPDATE status = 'failed'
                    WHERE file_path = '{escaped_file_path}'
                    AND sftp_name = '{escaped_server_name}'
                    """
                    clickhouse_client.execute(update_query)
                    logging.info(f"✅ ClickHouse status updated to 'failed' for: {file_name}")
                except Exception as ch_exc:
                    logging.error(f"❌ Failed to update ClickHouse status to 'failed': {ch_exc}")
                    
            except Exception as mark_exc:
                logging.error(f"❌ Error marking file as failed after download failure: {mark_exc}")
            return False, False, 'download_error'

        # Atomic rename
        try:
            # logging.info(f" Performing atomic rename")
            temp_file_path.rename(sftp_downloads_file_path)
            if not sftp_downloads_file_path.exists():
                raise OSError(f"Failed to perform atomic rename: {sftp_downloads_file_path}")
            # logging.info(f" Atomic rename completed successfully")
        except Exception as rename_exc:
            error_type = type(rename_exc).__name__
            error_msg = str(rename_exc)
            
            logging.error(f"❌ Atomic Rename Failed for {file_name}:")
            logging.error(f"   🔍 Error type: {error_type}")
            logging.error(f"   💬 Error message: {error_msg}")
            
            try:
                if temp_file_path.exists():
                    temp_file_path.unlink()
            except Exception as cleanup_exc:
                cleanup_error_type = type(cleanup_exc).__name__
                logging.warning(f"⚠️ Error cleaning up temp file after rename failure:")
                logging.warning(f"   🔍 Error type: {cleanup_error_type}")
                logging.warning(f"   💬 Error message: {cleanup_exc}")
            try:
                detailed_error = f"{error_type}: {error_msg}" if error_msg else error_type
                mark_file_processed(conn, file_path, dag_type, status='failed', error=detailed_error, server=server_name)
                
                # Mark as failed in ClickHouse
                try:
                    server_name = context.get('server_name', 'PCAP')
                    escaped_file_path = file_info['file_path'].replace("'", "\\'")
                    escaped_server_name = str(server_name).replace("'", "\\'")
                    
                    update_query = f"""
                    ALTER TABLE {clickhouse_database}._sftp_files
                    UPDATE status = 'failed'
                    WHERE file_path = '{escaped_file_path}'
                    AND sftp_name = '{escaped_server_name}'
                    """
                    clickhouse_client.execute(update_query)
                    logging.info(f"✅ ClickHouse status updated to 'failed' for: {file_name}")
                except Exception as ch_exc:
                    logging.error(f"❌ Failed to update ClickHouse status to 'failed': {ch_exc}")
                    
            except Exception as mark_exc:
                mark_error_type = type(mark_exc).__name__
                logging.error(f"❌ Error marking file as failed after rename failure:")
                logging.error(f"   🔍 Error type: {mark_error_type}")
                logging.error(f"   💬 Error message: {mark_exc}")
            return False, False, 'rename_error'

        # Clean up temp file if it still exists
        try:
            if temp_file_path.exists():
                # logging.info(f" Cleaning up temp file")
                temp_file_path.unlink()
        except Exception as cleanup_exc:
            logging.warning(f" Error cleaning up temp file after success: {cleanup_exc}")

        # Update status in ClickHouse
        try:
            # Use server_name from context instead of sftp_conn_id for matching
            server_name = context.get('server_name', 'PCAP')  # Default to PCAP if not provided
            
            # ClickHouse doesn't support %s parameterized queries like PostgreSQL
            # We need to properly escape the values in the query string
            escaped_file_path = file_info['file_path'].replace("'", "\\'")
            escaped_server_name = str(server_name).replace("'", "\\'")
            
            update_query = f"""
            ALTER TABLE {clickhouse_database}._sftp_files
            UPDATE status = 'completed'
            WHERE file_path = '{escaped_file_path}'
            AND sftp_name = '{escaped_server_name}'
            """
            logging.info(f"🔄 Updating ClickHouse status for: {file_path} (server: {server_name})")
            logging.debug(f"   Query: {update_query}")
            
            clickhouse_client.execute(update_query)
            logging.info(f"✅ ClickHouse status updated to 'completed' for: {file_name}")
        except Exception as ch_exc:
            error_type = type(ch_exc).__name__
            error_msg = str(ch_exc)
            
            logging.error(f"❌ ClickHouse Update Failed for {file_name}:")
            logging.error(f"   🔍 Error type: {error_type}")
            logging.error(f"   💬 Error message: {error_msg}")
            logging.error(f"   📝 Query: {update_query}")
            logging.error(f"   📁 file_path: {file_path}")
            logging.error(f"   🖥️ server_name: {server_name}")
            # This is critical - if ClickHouse isn't updated, file will be reprocessed
            # Consider failing the entire operation or implementing retry logic

        # Mark as processed
        try:
            if not mark_file_processed(conn, file_path, dag_type, server=server_name):
                logging.error(f" Failed to record file in _processed_files: {file_name}")
                return False, False, 'mark_processed_error'  # Not processed, not skipped
        except Exception as mark_exc:
            error_type = type(mark_exc).__name__
            error_msg = str(mark_exc)
            
            logging.error(f"❌ Mark Processed Failed for {file_name}:")
            logging.error(f"   🔍 Error type: {error_type}")
            logging.error(f"   💬 Error message: {error_msg}")
            return False, False, 'mark_processed_error'

        logging.info(f" Successfully processed and recorded: {file_name}")
        return True, False, 'processed'  # Processed, not skipped

    except Exception as e:
        error_type = type(e).__name__
        error_msg = str(e)
        
        logging.error(f"❌ Unhandled Error processing {file_name}:")
        logging.error(f"   🔍 Error type: {error_type}")
        logging.error(f"   💬 Error message: {error_msg}")
        
        try:
            if temp_file_path.exists():
                temp_file_path.unlink()
        except Exception as cleanup_exc:
            cleanup_error_type = type(cleanup_exc).__name__
            logging.warning(f"⚠️ Error cleaning up temp file after unhandled error:")
            logging.warning(f"   🔍 Error type: {cleanup_error_type}")
            logging.warning(f"   💬 Error message: {cleanup_exc}")
        try:
            detailed_error = f"{error_type}: {error_msg}" if error_msg else error_type
            mark_file_processed(conn, file_path, dag_type, status='failed', error=detailed_error, server=server_name)
            
            # Mark as failed in ClickHouse
            try:
                server_name = context.get('server_name', 'PCAP')
                escaped_file_path = file_info['file_path'].replace("'", "\\'")
                escaped_server_name = str(server_name).replace("'", "\\'")
                
                update_query = f"""
                ALTER TABLE {clickhouse_database}._sftp_files
                UPDATE status = 'failed'
                WHERE file_path = '{escaped_file_path}'
                AND sftp_name = '{escaped_server_name}'
                """
                clickhouse_client.execute(update_query)
                logging.info(f"✅ ClickHouse status updated to 'failed' for: {file_name}")
            except Exception as ch_exc:
                logging.error(f"❌ Failed to update ClickHouse status to 'failed': {ch_exc}")
                
        except Exception as mark_exc:
            mark_error_type = type(mark_exc).__name__
            logging.error(f"❌ Error marking file as failed after unhandled error:")
            logging.error(f"   🔍 Error type: {mark_error_type}")
            logging.error(f"   💬 Error message: {mark_exc}")
        return False, False, 'unhandled_error'