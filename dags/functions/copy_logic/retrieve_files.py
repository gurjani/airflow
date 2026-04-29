import logging
from datetime import datetime
import pytz
from airflow.sdk import Variable

# Tbilisi timezone
TBILISI_TZ = pytz.timezone('Asia/Tbilisi')

# Used by copy dags to get queued files from ClickHouse
def get_queued_files(context, limit: int, database_name: str, client, offset: int = 0)-> list:
    """Get queued files from ClickHouse
    
    This function retrieves a list of files that are in 'queued' status from the ClickHouse database.
    Files are ordered by last_modified timestamp to process oldest files first.
    
    Args:
        use_sftp_conn_id (str): The SFTP connection ID to filter files by
        limit (int): Maximum number of files to retrieve
        database_name (str): ClickHouse database name
        client: ClickHouse client instance
        offset (int): Pagination offset (for scanning beyond the first page)
        
    Returns:
        list: List of dictionaries containing file information:
            - file_path: Full path to the file
            - file_name: Name of the file
            - parent_dir: Parent directory path
            - sftp_name: SFTP connection name
            - last_modified: Timestamp when file was last modified
            
    Raises:
        Exception: If the ClickHouse query fails
    """
    # Use server_name from context, fallback to deriving from SFTP connection ID
    server_name = context.get('server_name')
    if not server_name:
        sftp_conn_id_key = context.get('use_sftp_conn_id_var')
        server_name = Variable.get(sftp_conn_id_key, 'sftp_1') if sftp_conn_id_key else 'sftp_1'
    try:
        query = f"""
        SELECT file_path, file_name, parent_dir, sftp_name, last_modified
        FROM {database_name}._sftp_files
        WHERE status = 'queued'
        AND sftp_name = '{server_name}'
        ORDER BY last_modified ASC
        LIMIT {offset}, {limit}
        """
        
        # Only log server name on first call (offset=0)
        if offset == 0:
            logging.info(f"Querying for files with server name: {server_name}")
        logging.debug(f"Query: {query}")
        result = client.execute(query)
        
        queued_files = []
        for row in result:
            file_path, file_name, parent_dir, sftp_name, last_modified = row
            
            # Handle timestamp parsing
            if isinstance(last_modified, str):
                try:
                    last_modified = datetime.strptime(last_modified.split('.')[0], '%Y-%m-%d %H:%M:%S')
                except ValueError:
                    logging.warning(f"⚠️ Could not parse timestamp: {last_modified}, using current time")
                    last_modified = datetime.now(TBILISI_TZ)
            
            queued_files.append({
                'file_path': file_path,
                'file_name': file_name,
                'parent_dir': parent_dir,
                'sftp_name': sftp_name,
                'last_modified': last_modified
            })
        
        return queued_files
        
    except Exception as e:
        raise Exception(f"Failed to get queued files: {str(e)}") 