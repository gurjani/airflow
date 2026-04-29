import logging
from functions.insert_and_update.insert_operations import insert_sftp_file_metadata
from pathlib import Path
from datetime import datetime
import os
import re
from typing import Optional
from airflow.sdk import Variable
from functions.tables.table_creations import create_sftp_files_table
from functions.authentication.clickhouse_auth import get_clickhouse_native_client

# Setup environment for SFTP file discovery
def setup_get_files_environment(context):
    try:
        from_date = Variable.get(context.get('from_date_var'), None)
        to_date = Variable.get(context.get('to_date_var'), None)
        sftp_conn_id_var = Variable.get(context.get('sftp_conn_id_var'), 'sftp_1')
        server_name = context.get('server_name', 'DEFAULT')
        root_path = context.get('root_path', '')
        file_pattern = context.get('file_pattern', None)
        skip_date_filter = context.get('skip_date_filter', False)
        
        if skip_date_filter:
            logging.info(f" Date filtering disabled - processing all directories")
        else:
            logging.info(f" Using folder age threshold of {from_date} to {to_date}")
        logging.info(f" Using SFTP connection: sftp://{sftp_conn_id_var}")
        logging.info(f" Server name: {server_name}")
        logging.info(f" Root path: {root_path}")
        if file_pattern:
            logging.info(f" File pattern filter: {file_pattern}")
        clickhouse_client = get_clickhouse_native_client()
        clickhouse_database = os.environ.get("CLICKHOUSE_DATABASE")
        create_sftp_files_table(clickhouse_database, clickhouse_client)
        return clickhouse_database, clickhouse_client, server_name, root_path, file_pattern, skip_date_filter
    except Exception as e:
        logging.error(f" Error in setup_get_files_environment: {str(e)}")
        raise


def parse_datetime_filter_value(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    value = str(value).strip()
    if not value:
        return None

    for fmt in (
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d.%H:%M",
        "%Y-%m-%d.%H",
        "%Y-%m-%d",
        "%Y%m%d%H%M",
        "%Y%m%d%H",
        "%Y%m%d",
    ):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def extract_datetime_from_filename(file_name: str) -> Optional[datetime]:
    if not file_name:
        return None
    # PCMD format: 2026-03-04.04:23.+0400.MMEpcmd.json
    m = re.match(r"^(\d{4}-\d{2}-\d{2}\.\d{2}:\d{2})", file_name)
    if m:
        try:
            return datetime.strptime(m.group(1), "%Y-%m-%d.%H:%M")
        except ValueError:
            return None
    # PCMD format with hour only: 2026-03-04.04
    m = re.match(r"^(\d{4}-\d{2}-\d{2}\.\d{2})", file_name)
    if m:
        try:
            return datetime.strptime(m.group(1), "%Y-%m-%d.%H")
        except ValueError:
            return None
    # PCAP format: filename_20260304042300.pcap.gz
    m = re.search(r"_(\d{14})\.pcap\.gz$", file_name)
    if m:
        try:
            return datetime.strptime(m.group(1), "%Y%m%d%H%M%S")
        except ValueError:
            return None
    return None


# Used by get_files DAG for SFTP file discovery and metadata recording
def process_sftp_directory(
    sftp_client,
    date_dir: str,
    database_name: str,
    clickhouse_client,
    server_name: str = 'DEFAULT',
    file_pattern: str = None,
    file_from_datetime: Optional[datetime] = None,
    file_to_datetime: Optional[datetime] = None,
)-> tuple:
    """
    Process all files in a given SFTP directory, record their metadata in the database.
    
    Args:
        file_pattern: Optional pattern to filter files (e.g., 'MME' to only process MME files)
    
    Returns: processed_count, skipped_files_count, error_count
    """
    processed_count = 0
    skipped_files_count = 0
    error_count = 0
    try:
        files = sftp_client.listdir(date_dir)
        for file_name in files:
            if file_name in ['.', '..']:
                continue
            
            # Apply file pattern filter if specified
            if file_pattern and file_pattern not in file_name:
                continue

            if file_from_datetime or file_to_datetime:
                file_dt = extract_datetime_from_filename(file_name)
                if file_dt is None:
                    skipped_files_count += 1
                    continue
                if file_from_datetime and file_dt < file_from_datetime:
                    skipped_files_count += 1
                    continue
                if file_to_datetime and file_dt > file_to_datetime:
                    skipped_files_count += 1
                    continue
                
            file_path = f"{date_dir}/{file_name}"
            try:
                # Inline get_file_metadata logic
                try:
                    file_attrs = sftp_client.stat(file_path)
                    file_mod_time = datetime.fromtimestamp(file_attrs.st_mtime)
                    file_name_actual = Path(file_path).name
                    metadata = (file_path, file_name_actual, file_mod_time)
                except Exception as e:
                    logging.error(f" Error getting metadata for {file_path}: {e}")
                    continue
                file_path, file_name, file_mod_time = metadata
                if insert_sftp_file_metadata(file_path, file_name, date_dir, file_mod_time, database_name, clickhouse_client, server_name):
                    processed_count += 1
                else:
                    skipped_files_count += 1
            except Exception as e:
                error_count += 1
                logging.error(f" Error processing file {file_name}: {e}")
                continue
    except Exception as e:
        logging.warning(f" Could not get files for path {date_dir}: {e}")
    return processed_count, skipped_files_count, error_count