import logging
import os
from airflow.sdk import Variable
from pathlib import Path

# Copy dags For SFTP files (dag_type='copier')
# Processor dags For pcap files (dag_type='processor')
# Processor dags For PCMD files (dag_type='pcmd_processor_kts', 'pcmd_processor_tbls', etc.)
# for ._processed_files table
def is_file_processed(conn, file_path: Path, dag_type: str) -> bool:
    """
    Check if a file has already been successfully processed.
    
    Args:
        conn: PostgreSQL connection
        file_path: Path of the file to check
        bool: True if file is completed, False otherwise
    """
    try:
        # Convert string to Path if needed
        if isinstance(file_path, str):
            file_path = Path(file_path)
        
        # Determine the appropriate downloads directory based on dag_type
        if dag_type in ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls'):
            relative_path = file_path
        elif isinstance(dag_type, str) and dag_type.startswith('pcmd_processor_'):
            src = dag_type.split('pcmd_processor_', 1)[1]
            sftp_downloads_dir_path = Path(Variable.get(f"pcmd_{src}_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_dns_kts':
            base_dir = Path(Variable.get("dns_kts_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_dns_tbls':
            base_dir = Path(Variable.get("dns_tbls_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_dns':
            base_dir = Path(Variable.get("dns_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_air':
            base_dir = Path(Variable.get("air_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_sdp':
            base_dir = Path(Variable.get("sdp_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_sgsn':
            base_dir = Path(Variable.get("sgsn_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_ccn_occ':
            base_dir = Path(Variable.get("ccn_occ_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_pgw_sgw_jsonl':
            base_dir = Path(Variable.get("pgw_sgw_jsonl_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_pgw_sgw_csv':
            base_dir = Path(Variable.get("pgw_sgw_csv_jsonl_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_pcap':
            base_dir = Path(Variable.get("pcap_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path

        with conn.cursor() as cur:
            cur.execute("""
            SELECT status
            FROM _processed_files
            WHERE (
                CASE 
                    WHEN %s IN ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls') THEN file_path = %s
                    ELSE relative_path = %s
                END
            )
            AND dag_type = %s
            AND status = 'completed'
            """, (dag_type, str(file_path), str(relative_path), dag_type))
            
            return bool(cur.fetchone())
    except Exception as e:
        logging.error(f" Error checking file completion status: {e}")
        return False

# Copy dags For SFTP files (dag_type='pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls')
# Processor dags For pcap files (dag_type='pcap_processor')
# for ._processed_files table
def is_file_processing(conn, file_path: Path, dag_type: str, return_status: bool = False):
    """Check if a file is currently being processed or has failed.

    Args:
        conn: PostgreSQL connection
        file_path: Path of the file to check
        dag_type: Type of record ('copier' or 'processor')
        return_status: When False (default), behave like the legacy version and
            return a boolean. When True, return the concrete status string
            ("processing" or "failed") or ``None`` if no matching row exists,
            and do not emit any log messages.

    Returns:
        bool | str | None: When ``return_status`` is False, returns a boolean
        indicating whether the file is either processing or failed. When
        ``return_status`` is True, returns the status string ("processing" or
        "failed") or ``None`` if no row is found.
    """
    try:
        # Convert string to Path if needed
        if isinstance(file_path, str):
            file_path = Path(file_path)
        
        # Determine the appropriate downloads directory based on dag_type
        if dag_type in ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls'):
            relative_path = file_path
        elif isinstance(dag_type, str) and dag_type.startswith('pcmd_processor_'):
            src = dag_type.split('pcmd_processor_', 1)[1]
            sftp_downloads_dir_path = Path(Variable.get(f"pcmd_{src}_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_dns_kts':
            base_dir = Path(Variable.get("dns_kts_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_dns_tbls':
            base_dir = Path(Variable.get("dns_tbls_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_dns':
            base_dir = Path(Variable.get("dns_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_air':
            base_dir = Path(Variable.get("air_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_sdp':
            base_dir = Path(Variable.get("sdp_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_sgsn':
            base_dir = Path(Variable.get("sgsn_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_ccn_occ':
            base_dir = Path(Variable.get("ccn_occ_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_pgw_sgw_jsonl':
            base_dir = Path(Variable.get("pgw_sgw_jsonl_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_pgw_sgw_csv':
            base_dir = Path(Variable.get("pgw_sgw_csv_jsonl_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_pgw_sgw_jsonl':
            base_dir = Path(Variable.get("pgw_sgw_jsonl_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path
        elif dag_type == 'processor_pcap':
            base_dir = Path(Variable.get("pcap_downloads_dir"))
            relative_path = file_path.relative_to(base_dir) if file_path.is_absolute() else file_path

        with conn.cursor() as cur:
            cur.execute("""
            SELECT status
            FROM _processed_files
            WHERE (
                CASE 
                    WHEN %s IN ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls') THEN file_path = %s
                    ELSE relative_path = %s
                END
            )
            AND dag_type = %s
            AND status IN ('processing', 'failed')
            ORDER BY processed_at DESC
            LIMIT 1
            """, (dag_type, str(file_path), str(relative_path), dag_type))

            result = cur.fetchone()
            if not result:
                # No relevant status row
                return None if return_status else False

            status = result[0]

            # When a concrete status is requested, do not log here – let the
            # caller decide how (or whether) to log based on the status.
            if return_status:
                return status

            # Legacy behaviour: log for failed files and collapse both
            # "processing" and "failed" into a single True/False signal.
            if status == 'failed':
                logging.info(f"⏭️ Skipping file (previously failed): {file_path}")
            return True
    except Exception as e:
        logging.error(f"❌ Error checking file processing status: {e}")
        return False

# Used by copier and processor dags to check if a file is stuck in processing state
def is_file_stuck_processing(conn, file_path : Path, dag_type : str) -> bool:
    """Check if a file is stuck in processing state
    
    A file is considered stuck if:
    1. It has been in 'processing' state for more than 30 minutes
    2. The dag_type matches the current operation
    
    Args:
        conn: PostgreSQL connection
        file_path (Path): Path to the file
        dag_type (str): Type of DAG ('processor' or 'copier')
        sftp_downloads_dir (str): Path to the SFTP downloads directory
            
    Returns:
        bool: True if file is stuck in processing, False otherwise
    """
    try:
        # Convert string to Path if needed
        if isinstance(file_path, str):
            file_path = Path(file_path)
        
        # Determine the appropriate downloads directory based on dag_type
        if dag_type in ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls'):
            relative_path = file_path
        elif isinstance(dag_type, str) and dag_type.startswith('pcmd_processor_'):
            src = dag_type.split('pcmd_processor_', 1)[1]
            sftp_downloads_dir_path = Path(Variable.get(f"pcmd_{src}_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_dns_kts':
            sftp_downloads_dir_path = Path(Variable.get("dns_kts_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_dns_tbls':
            sftp_downloads_dir_path = Path(Variable.get("dns_tbls_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_pcap':
            sftp_downloads_dir_path = Path(Variable.get("pcap_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_air':
            sftp_downloads_dir_path = Path(Variable.get("air_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_sdp':
            sftp_downloads_dir_path = Path(Variable.get("sdp_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_sgsn':
            sftp_downloads_dir_path = Path(Variable.get("sgsn_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_ccn_occ':
            sftp_downloads_dir_path = Path(Variable.get("ccn_occ_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_pgw_sgw_jsonl':
            sftp_downloads_dir_path = Path(Variable.get("pgw_sgw_jsonl_downloads_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        elif dag_type == 'processor_pgw_sgw_csv':
            sftp_downloads_dir_path = Path(Variable.get("pgw_sgw_csv_jsonl_dir"))
            relative_path = file_path.relative_to(sftp_downloads_dir_path)
        
        file_name = file_path.name
        #logging.info(f"🔍 Checking if file is stuck: {file_name}")
        
        # Check for stuck processing and if another DAG is reprocessing
        with conn.cursor() as cur:
            cur.execute("""
            SELECT 1
            FROM _processed_files
            WHERE (
                CASE 
                    WHEN %s IN ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls') THEN file_path = %s
                    ELSE relative_path = %s
                END
            )
            AND dag_type = %s
            AND status = 'processing'
            AND processed_at < NOW() - INTERVAL '30 minutes'
            LIMIT 1
            """, (dag_type, str(file_path), str(relative_path), dag_type))
            
            is_stuck = bool(cur.fetchone())
            if is_stuck:
                logging.warning(f"⚠️ File is stuck in processing: {file_name}")
            else:
                # logging.info(f"✅ File is not stuck: {file_name}")
                pass
            return is_stuck
            
    except Exception as e:
        logging.error(f"❌ Error checking stuck processing: {str(e)}")
        return False 
