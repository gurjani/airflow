from datetime import datetime, timedelta
import logging
import os
from airflow.sdk import Variable
from pathlib import Path

# Used by procecsor dags to clean up old files from backup
def cleanup_backup():
    """Clean up files older than 5 days from backup"""
    
    backup_dir = Path(Variable.get("pcap_backup_dir", default=os.environ.get('PCAP_BACKUP_DIR')))
    if not backup_dir.exists():
        logging.warning("Backup directory does not exist")
        return

    cutoff_date = datetime.now() - timedelta(days=5)
    deleted_count = 0
    
    for file_path in backup_dir.glob('*'):
        if file_path.is_file():
            file_age = datetime.fromtimestamp(file_path.stat().st_mtime)
            if file_age < cutoff_date:
                try:
                    file_path.unlink()
                    deleted_count += 1
                    logging.info(f"Deleted old file: {file_path.name}")
                except Exception as e:
                    logging.error(f"Failed to delete {file_path.name}: {str(e)}")
    
    logging.info(f"Cleanup completed. Deleted {deleted_count} files.") 