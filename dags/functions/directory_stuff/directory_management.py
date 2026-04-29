import logging
from pathlib import Path
import os
from airflow.sdk import Variable
# Used by copy dags to create and validate pcap_downloads directory
def ensure_pcap_sftp_downloads_exist() -> Path:
    """
    Ensures pcap_downloads directory exists for a flow.
    
    Returns:
        Path: pcap_downloads_dir as Path object
    """
    sftp_downloads_dir = Path(Variable.get("pcap_downloads_dir", default="/opt/airflow/pcap_downloads"))
    
    if not sftp_downloads_dir.exists():
        logging.info(f"Creating directory: {sftp_downloads_dir}")
        sftp_downloads_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"Directory exists: {sftp_downloads_dir}")
        
    return sftp_downloads_dir

# Used by processor dags to create final pcap_processed_data directory
def ensure_pcap_processed_data_exists() -> Path:
    """
    Ensures final pcap_processed_data directory exists for processed files.  
    Returns:
        Path: pcap_processed_data_dir as Path object
    """
    processed_data_dir = Path(Variable.get("pcap_processed_data_dir", default="/opt/airflow/pcap_processed_data"))
    
    if not processed_data_dir.exists():
        logging.info(f"Creating processed_data directory: {processed_data_dir}")
        processed_data_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"Processed_data directory exists: {processed_data_dir}")
        
    return processed_data_dir

# Used by processing and import dags to create mistake directory for failed files
def ensure_pcap_error_directory_exists() -> Path:
    """
    Ensures mistake directory exists for failed files.
    Returns:
        Path: pcap_mistake_dir as Path object
    """
    mistake_dir = Path(Variable.get("pcap_mistake_dir", default="/opt/airflow/pcap_mistake"))
    
    if not mistake_dir.exists():
        logging.info(f"Creating mistake directory: {mistake_dir}")
        mistake_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"Mistake directory exists: {mistake_dir}")
        
    return mistake_dir 

def ensure_pcap_backup_directory_exists() -> Path:
    """
    Ensures backup directory exists for failed files.
    Returns:
        Path: pcap_backup_dir as Path object
    """
    backup_dir = Path(Variable.get("pcap_backup_dir", default="/opt/airflow/pcap_backup"))
    if not backup_dir.exists():
        logging.info(f"📁 Creating backup directory: {backup_dir}")
        backup_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 Backup directory exists: {backup_dir}")
    return backup_dir

def ensure_dns_sftp_downloads_exist_for(source_type: str) -> Path:
    """
    Ensures DNS SFTP downloads directory exists for a specific source (e.g., kts/tbls).
    """
    src = str(source_type or '').lower()
    if src in ('kts', 'kut'):
        var, default = "dns_kts_downloads_dir", "/opt/airflow/sftp_downloads_dev_dns_kts"
    elif src in ('tbl', 'tbls'):
        var, default = "dns_tbls_downloads_dir", "/opt/airflow/sftp_downloads_dev_dns_tbls"
    else:
        var, default = "dns_downloads_dir", "/opt/airflow/sftp_downloads_dev_dns_kts"
    path = Path(Variable.get(var, default=default))
    if not path.exists():
        logging.info(f"Creating directory: {path}")
        path.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"Directory exists: {path}")
    return path

def ensure_dns_processed_data_exists_for(source_type: str) -> Path:
    """
    Ensures DNS processed data directory exists for a specific source.
    """
    src = str(source_type or '').lower()
    if src in ('kts', 'kut'):
        var, default = "dns_kts_processed_data_dir", "/opt/airflow/processed_data_dev_dns_kts"
    elif src in ('tbl', 'tbls'):
        var, default = "dns_tbls_processed_data_dir", "/opt/airflow/processed_data_dev_dns_tbls"
    else:
        var, default = "dns_processed_data_dir", "/opt/airflow/processed_data_dev_dns_kts"
    path = Path(Variable.get(var, default=default))
    if not path.exists():
        logging.info(f"Creating processed_data directory: {path}")
        path.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"Processed_data directory exists: {path}")
    return path

def ensure_dns_error_directory_exists_for(source_type: str) -> Path:
    """
    Ensures DNS error directory exists for a specific source.
    """
    src = str(source_type or '').lower()
    if src in ('kts', 'kut'):
        var, default = "dns_kts_mistake_dir", "/opt/airflow/mistake_dev_dns_kts"
    elif src in ('tbl', 'tbls'):
        var, default = "dns_tbls_mistake_dir", "/opt/airflow/mistake_dev_dns_tbls"
    else:
        var, default = "dns_mistake_dir", "/opt/airflow/mistake_dev_dns_kts"
    path = Path(Variable.get(var, default=default))
    if not path.exists():
        logging.info(f"Creating mistake directory: {path}")
        path.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"Mistake directory exists: {path}")
    return path

def ensure_dns_backup_directory_exists_for(source_type: str) -> Path:
    """
    Ensures DNS backup directory exists for a specific source.
    """
    src = str(source_type or '').lower()
    if src in ('kts', 'kut'):
        var, default = "dns_kts_backup_dir", "/opt/airflow/dns_kts_backup"
    elif src in ('tbl', 'tbls'):
        var, default = "dns_tbls_backup_dir", "/opt/airflow/dns_tbls_backup"
    else:
        var, default = "dns_backup_dir", "/opt/airflow/dns_backup"
    path = Path(Variable.get(var, default=default))
    if not path.exists():
        logging.info(f"📁 Creating backup directory: {path}")
        path.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 Backup directory exists: {path}")
    return path

# Used by PCMD processor dags to create and validate pcmd_downloads directory
def ensure_pcmd_sftp_downloads_exist(source_type: str) -> Path:
    """
    Ensures PCMD downloads directory exists for PCMD processing.
    Args:
        source_type: Either 'kts' or 'tbls'
    Returns:
        Path: pcmd_downloads_dir as Path object
    """
    pcmd_downloads_dir = Path(Variable.get(f"pcmd_{source_type}_downloads_dir", default=f"/opt/airflow/sftp_downloads_dev_{source_type}"))
    if not pcmd_downloads_dir.exists():
        logging.info(f"📁 Creating PCMD {source_type.upper()} downloads directory: {pcmd_downloads_dir}")
        try:
            pcmd_downloads_dir.mkdir(parents=True, exist_ok=True)
            logging.info(f"✅ Successfully created directory: {pcmd_downloads_dir}")
            # Verify it was actually created
            if not pcmd_downloads_dir.exists():
                raise OSError(f"Directory was not created despite mkdir() call: {pcmd_downloads_dir}")
        except Exception as e:
            logging.error(f"❌ Failed to create directory {pcmd_downloads_dir}: {type(e).__name__}: {e}")
            raise
    else:
        logging.info(f"📁 PCMD {source_type.upper()} downloads directory exists: {pcmd_downloads_dir}")
    return pcmd_downloads_dir

# Used by PCMD processor dags to create final pcmd_processed_data directory
def ensure_pcmd_processed_data_exists(source_type: str) -> Path:
    """
    Ensures PCMD processed data directory exists for processed PCMD files.
    Args:
        source_type: Either 'kts' or 'tbls'
    Returns:
        Path: pcmd_processed_data_dir as Path object
    """
    # Prefer ENV first, then Airflow Variable, then container-default
    env_key = f"PCMD_{source_type.upper()}_PROCESSED_DIR"
    env_val = os.environ.get(env_key)
    if env_val:
        pcmd_processed_data_dir = Path(env_val)
    else:
        pcmd_processed_data_dir = Path(Variable.get(
            f"pcmd_{source_type}_processed_data_dir",
            default=f"/opt/airflow/processed_data_dev_pcmd_{source_type}"
        ))
    if not pcmd_processed_data_dir.exists():
        logging.info(f"📁 Creating PCMD {source_type.upper()} processed data directory: {pcmd_processed_data_dir}")
        try:
            pcmd_processed_data_dir.mkdir(parents=True, exist_ok=True)
            logging.info(f"✅ Successfully created directory: {pcmd_processed_data_dir}")
            if not pcmd_processed_data_dir.exists():
                raise OSError(f"Directory was not created despite mkdir() call: {pcmd_processed_data_dir}")
        except Exception as e:
            logging.error(f"❌ Failed to create directory {pcmd_processed_data_dir}: {type(e).__name__}: {e}")
            raise
    else:
        logging.info(f"📁 PCMD {source_type.upper()} processed data directory exists: {pcmd_processed_data_dir}")
    return pcmd_processed_data_dir

# Used by PCMD processor dags to create error directory for failed files
def ensure_pcmd_error_directory_exists(source_type: str) -> Path:
    """
    Ensures PCMD error directory exists for failed files.
    Args:
        source_type: Either 'kts' or 'tbls'
    Returns:
        Path: pcmd_error_dir as Path object
    """
    pcmd_error_dir = Path(Variable.get(f"pcmd_{source_type}_mistake_dir", default=f"/opt/airflow/mistake_dev_{source_type}"))
    if not pcmd_error_dir.exists():
        logging.info(f"📁 Creating PCMD {source_type.upper()} error directory: {pcmd_error_dir}")
        try:
            pcmd_error_dir.mkdir(parents=True, exist_ok=True)
            logging.info(f"✅ Successfully created directory: {pcmd_error_dir}")
            if not pcmd_error_dir.exists():
                raise OSError(f"Directory was not created despite mkdir() call: {pcmd_error_dir}")
        except Exception as e:
            logging.error(f"❌ Failed to create directory {pcmd_error_dir}: {type(e).__name__}: {e}")
            raise
    else:
        logging.info(f"📁 PCMD {source_type.upper()} error directory exists: {pcmd_error_dir}")
    return pcmd_error_dir

# Used by PCMD processor dags to create backup directory for processed files
def ensure_pcmd_backup_directory_exists(source_type: str) -> Path:
    """
    Ensures PCMD backup directory exists for processed files.
    Args:
        source_type: Either 'kts' or 'tbls'
    Returns:
        Path: pcmd_backup_dir as Path object
    """
    pcmd_backup_dir = Path(Variable.get(f"pcmd_{source_type}_backup_dir", default=f"/opt/airflow/backup_dev_{source_type}"))
    if not pcmd_backup_dir.exists():
        logging.info(f"📁 Creating PCMD {source_type.upper()} backup directory: {pcmd_backup_dir}")
        try:
            pcmd_backup_dir.mkdir(parents=True, exist_ok=True)
            logging.info(f"✅ Successfully created directory: {pcmd_backup_dir}")
            if not pcmd_backup_dir.exists():
                raise OSError(f"Directory was not created despite mkdir() call: {pcmd_backup_dir}")
        except Exception as e:
            logging.error(f"❌ Failed to create directory {pcmd_backup_dir}: {type(e).__name__}: {e}")
            raise
    else:
        logging.info(f"📁 PCMD {source_type.upper()} backup directory exists: {pcmd_backup_dir}")
    return pcmd_backup_dir

# Used by PGW_SGW processor dags to create and validate pgw_sgw_downloads directory
def ensure_pgw_sgw_downloads_exist() -> Path:
    """
    Ensures PGW_SGW downloads directory exists for PGW_SGW processing.
    Returns:
        Path: pgw_sgw_downloads_dir as Path object
    """
    pgw_sgw_downloads_dir = Path(Variable.get("pgw_sgw_downloads_dir", default="/opt/airflow/pgw_sgw_downloads"))
    if not pgw_sgw_downloads_dir.exists():
        logging.info(f"📁 Creating PGW_SGW downloads directory: {pgw_sgw_downloads_dir}")
        pgw_sgw_downloads_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW downloads directory exists: {pgw_sgw_downloads_dir}")
    return pgw_sgw_downloads_dir

# Used by PGW_SGW processor dags to create final pgw_sgw_processed_data directory
def ensure_pgw_sgw_processed_data_exists() -> Path:
    """
    Ensures PGW_SGW processed data directory exists for processed PGW_SGW files.
    Returns:
        Path: pgw_sgw_processed_data_dir as Path object
    """
    env_key = "PGW_SGW_PROCESSED_DIR"
    env_val = os.environ.get(env_key)
    if env_val:
        pgw_sgw_processed_data_dir = Path(env_val)
    else:
        pgw_sgw_processed_data_dir = Path(Variable.get(
            "pgw_sgw_processed_data_dir",
            default="/opt/airflow/pgw_sgw_processed_data"
        ))
    if not pgw_sgw_processed_data_dir.exists():
        logging.info(f"📁 Creating PGW_SGW processed data directory: {pgw_sgw_processed_data_dir}")
        pgw_sgw_processed_data_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW processed data directory exists: {pgw_sgw_processed_data_dir}")
    return pgw_sgw_processed_data_dir

# Used by PGW_SGW processor dags to create error directory for failed files
def ensure_pgw_sgw_error_directory_exists() -> Path:
    """
    Ensures PGW_SGW error directory exists for failed files.
    Returns:
        Path: pgw_sgw_error_dir as Path object
    """
    pgw_sgw_error_dir = Path(Variable.get("pgw_sgw_mistake_dir", default="/opt/airflow/pgw_sgw_mistake"))
    if not pgw_sgw_error_dir.exists():
        logging.info(f"📁 Creating PGW_SGW error directory: {pgw_sgw_error_dir}")
        pgw_sgw_error_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW error directory exists: {pgw_sgw_error_dir}")
    return pgw_sgw_error_dir

# Used by PGW_SGW processor dags to create backup directory for processed files
def ensure_pgw_sgw_backup_directory_exists() -> Path:
    """
    Ensures PGW_SGW backup directory exists for processed files.
    Returns:
        Path: pgw_sgw_backup_dir as Path object
    """
    pgw_sgw_backup_dir = Path(Variable.get("pgw_sgw_backup_dir", default="/opt/airflow/pgw_sgw_backup"))
    if not pgw_sgw_backup_dir.exists():
        logging.info(f"📁 Creating PGW_SGW backup directory: {pgw_sgw_backup_dir}")
        pgw_sgw_backup_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW backup directory exists: {pgw_sgw_backup_dir}")
    return pgw_sgw_backup_dir

# Used by SGSN processor dags to create and validate sgsn_downloads directory
def ensure_sgsn_downloads_exist() -> Path:
    """
    Ensures SGSN downloads directory exists for SGSN processing.
    Returns:
        Path: sgsn_downloads_dir as Path object
    """
    sgsn_downloads_dir = Path(Variable.get("sgsn_downloads_dir", default="/opt/airflow/sgsn_downloads"))
    if not sgsn_downloads_dir.exists():
        logging.info(f"📁 Creating SGSN downloads directory: {sgsn_downloads_dir}")
        sgsn_downloads_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 SGSN downloads directory exists: {sgsn_downloads_dir}")
    return sgsn_downloads_dir

# Used by SGSN processor dags to create final sgsn_processed_data directory
def ensure_sgsn_processed_data_exists() -> Path:
    """
    Ensures SGSN processed data directory exists for processed SGSN files.
    Returns:
        Path: sgsn_processed_data_dir as Path object
    """
    env_key = "SGSN_PROCESSED_DIR"
    env_val = os.environ.get(env_key)
    if env_val:
        sgsn_processed_data_dir = Path(env_val)
    else:
        sgsn_processed_data_dir = Path(Variable.get(
            "sgsn_processed_data_dir",
            default="/opt/airflow/sgsn_processed_data"
        ))
    if not sgsn_processed_data_dir.exists():
        logging.info(f"📁 Creating SGSN processed data directory: {sgsn_processed_data_dir}")
        sgsn_processed_data_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 SGSN processed data directory exists: {sgsn_processed_data_dir}")
    return sgsn_processed_data_dir

# Used by SGSN processor dags to create error directory for failed files
def ensure_sgsn_error_directory_exists() -> Path:
    """
    Ensures SGSN error directory exists for failed files.
    Returns:
        Path: sgsn_error_dir as Path object
    """
    sgsn_error_dir = Path(Variable.get("sgsn_mistake_dir", default="/opt/airflow/sgsn_mistake"))
    if not sgsn_error_dir.exists():
        logging.info(f"📁 Creating SGSN error directory: {sgsn_error_dir}")
        sgsn_error_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 SGSN error directory exists: {sgsn_error_dir}")
    return sgsn_error_dir

# Used by SGSN processor dags to create backup directory for processed files
def ensure_sgsn_backup_directory_exists() -> Path:
    """
    Ensures SGSN backup directory exists for processed files.
    Returns:
        Path: sgsn_backup_dir as Path object
    """
    sgsn_backup_dir = Path(Variable.get("sgsn_backup_dir", default="/opt/airflow/sgsn_backup"))
    if not sgsn_backup_dir.exists():
        logging.info(f"📁 Creating SGSN backup directory: {sgsn_backup_dir}")
        sgsn_backup_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 SGSN backup directory exists: {sgsn_backup_dir}")
    return sgsn_backup_dir

# Used by NTAS processor dags to create and validate ntas_downloads directory
def ensure_ntas_downloads_exist() -> Path:
    """
    Ensures NTAS downloads directory exists for NTAS processing.
    Returns:
        Path: ntas_downloads_dir as Path object
    """
    ntas_downloads_dir = Path(Variable.get("ntas_downloads_dir", default="/opt/airflow/ntas_downloads"))
    if not ntas_downloads_dir.exists():
        logging.info(f"Creating NTAS downloads directory: {ntas_downloads_dir}")
        ntas_downloads_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"NTAS downloads directory exists: {ntas_downloads_dir}")
    return ntas_downloads_dir

# Used by NTAS processor dags to create final ntas_processed_data directory
def ensure_ntas_processed_data_exists() -> Path:
    """
    Ensures NTAS processed data directory exists for processed NTAS files.
    Returns:
        Path: ntas_processed_data_dir as Path object
    """
    env_key = "NTAS_PROCESSED_DIR"
    env_val = os.environ.get(env_key)
    if env_val:
        ntas_processed_data_dir = Path(env_val)
    else:
        ntas_processed_data_dir = Path(Variable.get(
            "ntas_processed_data_dir",
            default="/opt/airflow/ntas_processed_data"
        ))
    if not ntas_processed_data_dir.exists():
        logging.info(f"Creating NTAS processed data directory: {ntas_processed_data_dir}")
        ntas_processed_data_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"NTAS processed data directory exists: {ntas_processed_data_dir}")
    return ntas_processed_data_dir

# Used by NTAS processor dags to create error directory for failed files
def ensure_ntas_error_directory_exists() -> Path:
    """
    Ensures NTAS error directory exists for failed files.
    Returns:
        Path: ntas_error_dir as Path object
    """
    ntas_error_dir = Path(Variable.get("ntas_mistake_dir", default="/opt/airflow/ntas_mistake"))
    if not ntas_error_dir.exists():
        logging.info(f"Creating NTAS error directory: {ntas_error_dir}")
        ntas_error_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"NTAS error directory exists: {ntas_error_dir}")
    return ntas_error_dir

# Used by NTAS processor dags to create backup directory for processed files
def ensure_ntas_backup_directory_exists() -> Path:
    """
    Ensures NTAS backup directory exists for processed files.
    Returns:
        Path: ntas_backup_dir as Path object
    """
    ntas_backup_dir = Path(Variable.get("ntas_backup_dir", default="/opt/airflow/ntas_backup"))
    if not ntas_backup_dir.exists():
        logging.info(f"Creating NTAS backup directory: {ntas_backup_dir}")
        ntas_backup_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"NTAS backup directory exists: {ntas_backup_dir}")
    return ntas_backup_dir

# Used by SDP processor dags to create and validate sdp_downloads directory
def ensure_sdp_downloads_exist() -> Path:
    """
    Ensures SDP downloads directory exists for SDP processing.
    Returns:
        Path: sdp_downloads_dir as Path object
    """
    sdp_downloads_dir = Path(Variable.get("sdp_downloads_dir", default="/opt/airflow/sdp_downloads"))
    if not sdp_downloads_dir.exists():
        logging.info(f"📁 Creating SDP downloads directory: {sdp_downloads_dir}")
        sdp_downloads_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 SDP downloads directory exists: {sdp_downloads_dir}")
    return sdp_downloads_dir

# Used by SDP processor dags to create final sdp_processed_data directory
def ensure_sdp_processed_data_exists() -> Path:
    """
    Ensures SDP processed data directory exists for processed SDP files.
    Returns:
        Path: sdp_processed_data_dir as Path object
    """
    env_key = "SDP_PROCESSED_DIR"
    env_val = os.environ.get(env_key)
    if env_val:
        sdp_processed_data_dir = Path(env_val)
    else:
        sdp_processed_data_dir = Path(Variable.get(
            "sdp_processed_data_dir",
            default="/opt/airflow/sdp_processed_data"
        ))
    if not sdp_processed_data_dir.exists():
        logging.info(f"📁 Creating SDP processed data directory: {sdp_processed_data_dir}")
        sdp_processed_data_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 SDP processed data directory exists: {sdp_processed_data_dir}")
    return sdp_processed_data_dir

# Used by SDP processor dags to create error directory for failed files
def ensure_sdp_error_directory_exists() -> Path:
    """
    Ensures SDP error directory exists for failed files.
    Returns:
        Path: sdp_error_dir as Path object
    """
    sdp_error_dir = Path(Variable.get("sdp_mistake_dir", default="/opt/airflow/sdp_mistake"))
    if not sdp_error_dir.exists():
        logging.info(f"📁 Creating SDP error directory: {sdp_error_dir}")
        sdp_error_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 SDP error directory exists: {sdp_error_dir}")
    return sdp_error_dir

# Used by SDP processor dags to create backup directory for processed files
def ensure_sdp_backup_directory_exists() -> Path:
    """
    Ensures SDP backup directory exists for processed files.
    Returns:
        Path: sdp_backup_dir as Path object
    """
    sdp_backup_dir = Path(Variable.get("sdp_backup_dir", default="/opt/airflow/sdp_backup"))
    if not sdp_backup_dir.exists():
        logging.info(f"📁 Creating SDP backup directory: {sdp_backup_dir}")
        try:
            sdp_backup_dir.mkdir(parents=True, exist_ok=True)
            logging.info(f"✅ Successfully created directory: {sdp_backup_dir}")
            if not sdp_backup_dir.exists():
                raise OSError(f"Directory was not created despite mkdir() call: {sdp_backup_dir}")
        except Exception as e:
            logging.error(f"❌ Failed to create directory {sdp_backup_dir}: {type(e).__name__}: {e}")
            raise
    else:
        logging.info(f"📁 SDP backup directory exists: {sdp_backup_dir}")
    return sdp_backup_dir

# Used by AIR processor dags to create and validate air_downloads directory
def ensure_air_downloads_exist() -> Path:
    """
    Ensures AIR downloads directory exists for AIR processing.
    Uses the container path where the volume is mounted.
    Returns:
        Path: air_downloads_dir as Path object
    """
    air_downloads_dir = Path("/opt/airflow/sftp_downloads_prod_air")
    if not air_downloads_dir.exists():
        logging.info(f"📁 Creating AIR downloads directory: {air_downloads_dir}")
        try:
            air_downloads_dir.mkdir(parents=True, exist_ok=True)
            logging.info(f"✅ Successfully created directory: {air_downloads_dir}")
            if not air_downloads_dir.exists():
                raise OSError(f"Directory was not created despite mkdir() call: {air_downloads_dir}")
        except Exception as e:
            logging.error(f"❌ Failed to create directory {air_downloads_dir}: {type(e).__name__}: {e}")
            raise
    else:
        logging.info(f"📁 AIR downloads directory exists: {air_downloads_dir}")
    return air_downloads_dir

# Used by AIR processor dags to create final air_processed_data directory
def ensure_air_processed_data_exists() -> Path:
    """
    Ensures AIR processed data directory exists for processed AIR files.
    Returns:
        Path: air_processed_data_dir as Path object
    """
    air_processed_data_dir = Path(Variable.get(
        "air_processed_data_dir",
        default="/opt/airflow/processed_data_prod_air"
    ))
    if not air_processed_data_dir.exists():
        logging.info(f"📁 Creating AIR processed data directory: {air_processed_data_dir}")
        try:
            air_processed_data_dir.mkdir(parents=True, exist_ok=True)
            logging.info(f"✅ Successfully created directory: {air_processed_data_dir}")
            if not air_processed_data_dir.exists():
                raise OSError(f"Directory was not created despite mkdir() call: {air_processed_data_dir}")
        except Exception as e:
            logging.error(f"❌ Failed to create directory {air_processed_data_dir}: {type(e).__name__}: {e}")
            raise
    else:
        logging.info(f"📁 AIR processed data directory exists: {air_processed_data_dir}")
    return air_processed_data_dir

# Used by AIR processor dags to create error directory for failed files
def ensure_air_error_directory_exists() -> Path:
    """
    Ensures AIR error directory exists for failed files.
    Returns:
        Path: air_error_dir as Path object
    """
    air_error_dir = Path(Variable.get(
        "air_mistake_dir",
        default="/opt/airflow/mistake_prod_air"
    ))
    if not air_error_dir.exists():
        logging.info(f"📁 Creating AIR error directory: {air_error_dir}")
        try:
            air_error_dir.mkdir(parents=True, exist_ok=True)
            logging.info(f"✅ Successfully created directory: {air_error_dir}")
            if not air_error_dir.exists():
                raise OSError(f"Directory was not created despite mkdir() call: {air_error_dir}")
        except Exception as e:
            logging.error(f"❌ Failed to create directory {air_error_dir}: {type(e).__name__}: {e}")
            raise
    else:
        logging.info(f"📁 AIR error directory exists: {air_error_dir}")
    return air_error_dir

# Used by AIR processor dags to create backup directory for processed files
def ensure_air_backup_directory_exists() -> Path:
    """
    Ensures AIR backup directory exists for processed files.
    Returns:
        Path: air_backup_dir as Path object
    """
    air_backup_dir = Path(Variable.get(
        "air_backup_dir",
        default="/opt/airflow/backup_prod_air"
    ))
    if not air_backup_dir.exists():
        logging.info(f"📁 Creating AIR backup directory: {air_backup_dir}")
        try:
            air_backup_dir.mkdir(parents=True, exist_ok=True)
            logging.info(f"✅ Successfully created directory: {air_backup_dir}")
            if not air_backup_dir.exists():
                raise OSError(f"Directory was not created despite mkdir() call: {air_backup_dir}")
        except Exception as e:
            logging.error(f"❌ Failed to create directory {air_backup_dir}: {type(e).__name__}: {e}")
            raise
    else:
        logging.info(f"📁 AIR backup directory exists: {air_backup_dir}")
    return air_backup_dir

# Used by CCN_OCC processor dags to create and validate ccn_occ_downloads directory
def ensure_ccn_occ_downloads_exist() -> Path:
    """
    Ensures CCN_OCC downloads directory exists for CCN_OCC processing.
    Returns:
        Path: ccn_occ_downloads_dir as Path object
    """
    ccn_occ_downloads_dir = Path(Variable.get("ccn_occ_downloads_dir", default="/opt/airflow/ccn_occ_downloads"))
    if not ccn_occ_downloads_dir.exists():
        logging.info(f"📁 Creating CCN_OCC downloads directory: {ccn_occ_downloads_dir}")
        ccn_occ_downloads_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 CCN_OCC downloads directory exists: {ccn_occ_downloads_dir}")
    return ccn_occ_downloads_dir

# Used by CCN_OCC processor dags to create final ccn_occ_processed_data directory
def ensure_ccn_occ_processed_data_exists() -> Path:
    """
    Ensures CCN_OCC processed data directory exists for processed CCN_OCC files.
    Returns:
        Path: ccn_occ_processed_data_dir as Path object
    """
    env_key = "CCN_OCC_PROCESSED_DIR"
    env_val = os.environ.get(env_key)
    if env_val:
        ccn_occ_processed_data_dir = Path(env_val)
    else:
        ccn_occ_processed_data_dir = Path(Variable.get(
            "ccn_occ_processed_data_dir",
            default="/opt/airflow/ccn_occ_processed_data"
        ))
    if not ccn_occ_processed_data_dir.exists():
        logging.info(f"📁 Creating CCN_OCC processed data directory: {ccn_occ_processed_data_dir}")
        ccn_occ_processed_data_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 CCN_OCC processed data directory exists: {ccn_occ_processed_data_dir}")
    return ccn_occ_processed_data_dir

# Used by CCN_OCC processor dags to create error directory for failed files
def ensure_ccn_occ_error_directory_exists() -> Path:
    """
    Ensures CCN_OCC error directory exists for failed files.
    Returns:
        Path: ccn_occ_error_dir as Path object
    """
    ccn_occ_error_dir = Path(Variable.get("ccn_occ_mistake_dir", default="/opt/airflow/ccn_occ_mistake"))
    if not ccn_occ_error_dir.exists():
        logging.info(f"📁 Creating CCN_OCC error directory: {ccn_occ_error_dir}")
        ccn_occ_error_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 CCN_OCC error directory exists: {ccn_occ_error_dir}")
    return ccn_occ_error_dir

# Used by CCN_OCC processor dags to create backup directory for processed files
def ensure_ccn_occ_backup_directory_exists() -> Path:
    """
    Ensures CCN_OCC backup directory exists for processed files.
    Returns:
        Path: ccn_occ_backup_dir as Path object
    """
    ccn_occ_backup_dir = Path(Variable.get("ccn_occ_backup_dir", default="/opt/airflow/ccn_occ_backup"))
    if not ccn_occ_backup_dir.exists():
        logging.info(f"📁 Creating CCN_OCC backup directory: {ccn_occ_backup_dir}")
        ccn_occ_backup_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 CCN_OCC backup directory exists: {ccn_occ_backup_dir}")
    return ccn_occ_backup_dir

# ============================================================================
# PGW_SGW JSONL Conversion Directory Management Functions
# ============================================================================

def ensure_pgw_sgw_jsonl_downloads_exist() -> Path:
    """
    Ensures PGW_SGW JSONL downloads directory exists for BER input files.
    Returns:
        Path: pgw_sgw_jsonl_downloads_dir as Path object
    """
    downloads_dir = Path(Variable.get("pgw_sgw_jsonl_downloads_dir", default="/opt/airflow/sftp_downloads_dev_pgw_sgw_jsonl"))
    if not downloads_dir.exists():
        logging.info(f"📁 Creating PGW_SGW JSONL downloads directory: {downloads_dir}")
        downloads_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW JSONL downloads directory exists: {downloads_dir}")
    return downloads_dir

def ensure_pgw_sgw_jsonl_processed_data_exists() -> Path:
    """
    Ensures PGW_SGW JSONL processed data directory exists for converted JSONL files.
    Returns:
        Path: pgw_sgw_jsonl_processed_data_dir as Path object
    """
    processed_data_dir = Path(Variable.get("pgw_sgw_jsonl_processed_data_dir", default="/opt/airflow/processed_data_dev_pgw_sgw_jsonl"))
    if not processed_data_dir.exists():
        logging.info(f"📁 Creating PGW_SGW JSONL processed data directory: {processed_data_dir}")
        processed_data_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW JSONL processed data directory exists: {processed_data_dir}")
    return processed_data_dir

def ensure_pgw_sgw_jsonl_error_directory_exists() -> Path:
    """
    Ensures PGW_SGW JSONL error directory exists for failed files.
    Returns:
        Path: pgw_sgw_jsonl_mistake_dir as Path object
    """
    error_dir = Path(Variable.get("pgw_sgw_jsonl_mistake_dir", default="/opt/airflow/mistake_dev_pgw_sgw_jsonl"))
    if not error_dir.exists():
        logging.info(f"📁 Creating PGW_SGW JSONL error directory: {error_dir}")
        error_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW JSONL error directory exists: {error_dir}")
    return error_dir

def ensure_pgw_sgw_jsonl_backup_directory_exists() -> Path:
    """
    Ensures PGW_SGW JSONL backup directory exists for processed files.
    Returns:
        Path: pgw_sgw_jsonl_backup_dir as Path object
    """
    backup_dir = Path(Variable.get("pgw_sgw_jsonl_backup_dir", default="/opt/airflow/backup_dev_pgw_sgw_jsonl"))
    if not backup_dir.exists():
        logging.info(f"📁 Creating PGW_SGW JSONL backup directory: {backup_dir}")
        backup_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW JSONL backup directory exists: {backup_dir}")
    return backup_dir

# ============================================================================
# PGW_SGW CSV Conversion Directory Management Functions
# ============================================================================

def ensure_pgw_sgw_csv_dir_exists() -> Path:
    """
    Ensures PGW_SGW CSV JSONL input directory exists.
    Returns:
        Path: pgw_sgw_csv_jsonl_dir as Path object
    """
    jsonl_dir = Path(Variable.get("pgw_sgw_csv_jsonl_dir", default="/opt/airflow/sftp_downloads_dev_pgw_sgw_csv"))
    if not jsonl_dir.exists():
        logging.info(f"📁 Creating PGW_SGW CSV JSONL directory: {jsonl_dir}")
        jsonl_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW CSV JSONL directory exists: {jsonl_dir}")
    return jsonl_dir

def ensure_pgw_sgw_csv_processed_exists() -> Path:
    """
    Ensures PGW_SGW CSV processed directory exists for converted CSV files.
    Returns:
        Path: pgw_sgw_csv_processed_dir as Path object
    """
    csv_processed_dir = Path(Variable.get("pgw_sgw_csv_processed_dir", default="/opt/airflow/processed_data_dev_pgw_sgw_csv"))
    if not csv_processed_dir.exists():
        logging.info(f"📁 Creating PGW_SGW CSV processed directory: {csv_processed_dir}")
        csv_processed_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW CSV processed directory exists: {csv_processed_dir}")
    return csv_processed_dir

def ensure_pgw_sgw_csv_error_directory_exists() -> Path:
    """
    Ensures PGW_SGW CSV error directory exists for failed files.
    Returns:
        Path: pgw_sgw_csv_mistake_dir as Path object
    """
    error_dir = Path(Variable.get("pgw_sgw_csv_mistake_dir", default="/opt/airflow/mistake_dev_pgw_sgw_csv"))
    if not error_dir.exists():
        logging.info(f"📁 Creating PGW_SGW CSV error directory: {error_dir}")
        error_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW CSV error directory exists: {error_dir}")
    return error_dir

def ensure_pgw_sgw_csv_backup_directory_exists() -> Path:
    """
    Ensures PGW_SGW CSV backup directory exists for processed files.
    Returns:
        Path: pgw_sgw_csv_backup_dir as Path object
    """
    backup_dir = Path(Variable.get("pgw_sgw_csv_backup_dir", default="/opt/airflow/backup_dev_pgw_sgw_csv"))
    if not backup_dir.exists():
        logging.info(f"📁 Creating PGW_SGW CSV backup directory: {backup_dir}")
        backup_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 PGW_SGW CSV backup directory exists: {backup_dir}")
    return backup_dir

# ============================================================================
# DNS Directory Management Functions
# ============================================================================

def ensure_dns_sftp_downloads_exist() -> Path:
    """
    Ensures DNS SFTP downloads directory exists for DNS processing.
    Returns:
        Path: dns_sftp_downloads_dir as Path object
    """
    sftp_downloads_dir = Path(Variable.get("dns_downloads_dir", default="/opt/airflow/dns_downloads"))
    if not sftp_downloads_dir.exists():
        logging.info(f"Creating directory: {sftp_downloads_dir}")
        sftp_downloads_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"Directory exists: {sftp_downloads_dir}")
    return sftp_downloads_dir

def ensure_dns_processed_data_exists() -> Path:
    """
    Ensures DNS processed data directory exists for processed DNS files.
    Returns:
        Path: dns_processed_data_dir as Path object
    """
    env_key = "DNS_PROCESSED_DIR"
    env_val = os.environ.get(env_key)
    if env_val:
        processed_data_dir = Path(env_val)
    else:
        processed_data_dir = Path(Variable.get("dns_processed_data_dir", default="/opt/airflow/dns_processed_data"))
    if not processed_data_dir.exists():
        logging.info(f"Creating processed_data directory: {processed_data_dir}")
        processed_data_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"Processed_data directory exists: {processed_data_dir}")
    return processed_data_dir

def ensure_dns_error_directory_exists() -> Path:
    """
    Ensures DNS error directory exists for failed files.
    Returns:
        Path: dns_error_dir as Path object
    """
    mistake_dir = Path(Variable.get("dns_mistake_dir", default="/opt/airflow/dns_mistake"))
    if not mistake_dir.exists():
        logging.info(f"Creating mistake directory: {mistake_dir}")
        mistake_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"Mistake directory exists: {mistake_dir}")
    return mistake_dir

def ensure_dns_backup_directory_exists() -> Path:
    """
    Ensures DNS backup directory exists for processed files.
    Returns:
        Path: dns_backup_dir as Path object
    """
    backup_dir = Path(Variable.get("dns_backup_dir", default="/opt/airflow/dns_backup"))
    if not backup_dir.exists():
        logging.info(f"📁 Creating backup directory: {backup_dir}")
        backup_dir.mkdir(parents=True, exist_ok=True)
    else:
        logging.info(f"📁 Backup directory exists: {backup_dir}")
    return backup_dir
