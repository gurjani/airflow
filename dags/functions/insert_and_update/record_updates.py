import os
import logging
import time
from pathlib import Path
from datetime import datetime, timedelta, timezone
from airflow.sdk import Variable

# Used by import dags to update task status in _tasks table
def update_task_status(conn, task_id: int, status: str, error=None, execution_time=None, row_count=None)-> None:
    """Update task status in PostgreSQL."""
    try:
        with conn.cursor() as cur:
            update_fields = []
            params = []
            
            if status:
                update_fields.append("status = %s")
                params.append(status)
            
            if error is not None:
                update_fields.append("error = %s")
                params.append(error)
            
            if execution_time is not None:
                update_fields.append("execution_time_milliseconds = %s")
                params.append(execution_time)
            
            if row_count is not None:
                update_fields.append("row_count = %s")
                params.append(row_count)
            
            if status == 'completed':
                update_fields.append("completed_at = CURRENT_TIMESTAMP")
            
            update_fields.append("updated_at = CURRENT_TIMESTAMP")
            
            query = f"""
            UPDATE _tasks 
            SET {', '.join(update_fields)}
            WHERE task_id = %s
            """
            
            params.append(task_id)
            cur.execute(query, params)
            conn.commit()
            
    except Exception as e:
        conn.rollback()
        logging.error(f"❌ Error updating task status: {str(e)}")
        raise

# Used by processor and copy dags to mark a file as completed in _processed_files table
def mark_file_processed(conn, file_path: Path, dag_type: str, status='completed', error=None, server: str = 'PCAP')-> bool:
    """Mark a file's processing record as completed/failed if it's currently in 'processing'.
    Performs a single UPDATE based on unique key (file_path for copier, relative_path otherwise), dag_type, and server.
    Returns True only if a row was updated."""
    # Convert string to Path if needed
    if isinstance(file_path, str):
        file_path = Path(file_path)
    
    file_name = file_path.name
    try:
        # Determine the appropriate downloads directory based on dag_type
        if dag_type in ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls'):
            # Copy DAGs always use full file_path as the key; relative_path is not used
            sftp_downloads_dir_path = Path(Variable.get("pcap_downloads_dir", default=os.environ.get('PCAP_DOWNLOADS_DIR')))
            match_file_path = str(file_path)
            match_relative_path = None
        elif 'pcmd_processor_kts' in dag_type:
            sftp_downloads_dir_path = Path(Variable.get("pcmd_kts_downloads_dir"))
            rel = file_path.relative_to(sftp_downloads_dir_path)
            match_file_path = None
            match_relative_path = str(rel)
        elif 'pcmd_processor_tbls' in dag_type:
            sftp_downloads_dir_path = Path(Variable.get("pcmd_tbls_downloads_dir"))
            rel = file_path.relative_to(sftp_downloads_dir_path)
            match_file_path = None
            match_relative_path = str(rel)
        elif dag_type == 'processor_dns_kts':
            base_dir = Path(Variable.get("dns_kts_downloads_dir"))
            rel = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
            match_file_path = None
            match_relative_path = str(rel)
        elif dag_type == 'processor_dns_tbls':
            base_dir = Path(Variable.get("dns_tbls_downloads_dir"))
            rel = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
            match_file_path = None
            match_relative_path = str(rel)
        elif dag_type == 'processor_air':
            base_dir = Path(Variable.get('air_downloads_dir'))
            rel = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
            match_file_path = None
            match_relative_path = str(rel)
        elif dag_type == 'processor_sdp':
            base_dir = Path(Variable.get('sdp_downloads_dir'))
            rel = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
            match_file_path = None
            match_relative_path = str(rel)
        elif dag_type == 'processor_sgsn':
            base_dir = Path(Variable.get('sgsn_downloads_dir'))
            rel = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
            match_file_path = None
            match_relative_path = str(rel)
        elif dag_type == 'processor_ccn_occ':
            base_dir = Path(Variable.get('ccn_occ_downloads_dir'))
            rel = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
            match_file_path = None
            match_relative_path = str(rel)
        elif dag_type == 'processor_pgw_sgw_jsonl':
            base_dir = Path(Variable.get('pgw_sgw_jsonl_downloads_dir'))
            rel = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
            match_file_path = None
            match_relative_path = str(rel)
        elif dag_type == 'processor_pgw_sgw_csv':
            base_dir = Path(Variable.get('pgw_sgw_csv_jsonl_dir'))
            rel = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
            match_file_path = None
            match_relative_path = str(rel)
        elif dag_type == 'processor_pcap':
            sftp_downloads_dir_path = Path(Variable.get("pcap_downloads_dir", default=os.environ.get('PCAP_DOWNLOADS_DIR')))
            if file_path.is_absolute():
                rel = file_path.relative_to(sftp_downloads_dir_path)
            else:
                rel = file_path
            match_file_path = None
            match_relative_path = str(rel)

        max_db_retries = 3
        retry_count = 0
        
        while retry_count < max_db_retries:
            try:
                with conn.cursor() as cur:
                    # Direct update by unique key and status
                    cur.execute(
                        """
                        UPDATE _processed_files
                        SET status = %s,
                            error = %s
                        WHERE (
                            (%s IN ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls') AND file_path = %s)
                            OR (%s NOT IN ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls') AND relative_path = %s)
                        )
                          AND dag_type = %s
                          AND server = %s
                          AND status = 'processing'
                        """,
                        (
                            status,
                            error,
                            dag_type,
                            match_file_path,
                            dag_type,
                            match_relative_path,
                            dag_type,
                            server,
                        ),
                    )
                    
                    if cur.rowcount > 0:
                        conn.commit()
                        logging.info(f"✅ Successfully marked {file_name} as {status}")
                        return True
                    else:
                        conn.rollback()
                        logging.error(f"❌ Could not find processing record for {file_name}")
                        return False
            except Exception as e:
                retry_count += 1
                if retry_count < max_db_retries:
                    logging.warning(f"⚠️ Database error (attempt {retry_count}/{max_db_retries}) for {file_name}: {str(e)}")
                    time.sleep(1)
                else:
                    logging.error(f"❌ Failed to mark file as {status} after {max_db_retries} attempts: {str(e)}")
                    return False
        return False
    except Exception as e:
        logging.error(f"Error computing match keys: {str(e)}")
        return False 

# Used by processor and copy dags to mark a file as processing in PostgreSQL
def update_file_processing_record(conn, file_path: Path, dag_type: str, processed_at=None, cur=None)-> bool:
    """Update an existing record in _processed_files table in PostgreSQL to mark a file as being processed, including stuck file logic."""
    file_name = file_path.name
    try:
        # Determine the appropriate downloads directory based on dag_type
        if dag_type in ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls'):
            sftp_downloads_dir_path = Path(Variable.get("pcap_downloads_dir", default=os.environ.get('PCAP_DOWNLOADS_DIR')))
            relative_path = file_path
        elif 'pcmd_processor_kts' in dag_type:
            sftp_downloads_dir_path = Path(Variable.get("pcmd_kts_downloads_dir", default="/opt/airflow/sftp_downloads_dev_kts"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif 'pcmd_processor_tbls' in dag_type:
            sftp_downloads_dir_path = Path(Variable.get("pcmd_tbls_downloads_dir", default="/opt/airflow/sftp_downloads_dev_tbls"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        else:
            sftp_downloads_dir_path = Path(Variable.get("pcap_downloads_dir", default=os.environ.get('PCAP_DOWNLOADS_DIR')))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)

        # Use provided cursor or create new one
        cursor = cur if cur else conn.cursor()
        
        # If status is processing, check for stuck file
        if processed_at is not None:
            # Use timezone-aware datetime to match PostgreSQL timestamp
            now_utc = datetime.now(timezone.utc)
            if processed_at < now_utc - timedelta(minutes=60):
                logging.info(f"🔄 File is stuck, will update status to 'processing' again")
                cursor.execute("""
                UPDATE _processed_files
                SET status = 'processing', processed_at = CURRENT_TIMESTAMP
                WHERE file_name = %s
                  AND status = 'processing'
                  AND dag_type = %s
                  AND processed_at = %s
                """, (file_name, dag_type, processed_at))
                
                if not cur:
                    conn.commit()
                logging.info(f"✅ Updated stuck file to processing: {file_name}")
                return True

        # Otherwise, just update status
        logging.info(f"📝 Updating existing record with parameters:")
        logging.info(f"  - dag_type: {dag_type}")
        logging.info(f"  - file_path: {file_path}")
        logging.info(f"  - relative_path: {relative_path}")
        
        cursor.execute("""
        UPDATE _processed_files
        SET status = 'processing'
        WHERE (
            (%s IN ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls') AND file_path = %s)
            OR (%s NOT IN ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls') AND relative_path = %s)
        )
        AND dag_type = %s
        AND status != 'completed'
        """, (dag_type, str(file_path), dag_type, str(relative_path), dag_type))
        
        # Check if any rows were actually updated
        rows_affected = cursor.rowcount
        
        if not cur:
            conn.commit()
            
        if rows_affected > 0:
            logging.info(f"✅ Updated file status to processing: {file_name}")
            return True
        else:
            logging.warning(f"⚠️ File not updated (already completed or not found): {file_name}")
            return False

    except Exception as e:
        if not cur:
            conn.rollback()
        logging.error(f"❌ Error in update_file_processing_record: {str(e)}")
        return False