import logging
import socket
import psutil
from airflow.sdk import Variable

def check_disk_availability(context) -> bool:
    """Check if there is enough disk space available"""
    try:
        # Get disk path and minimum space from Airflow variables
        disk_path = Variable.get(context.get('disk_path_to_monitor_var'), default="/Data/airflow/sftp_downloads")
        min_disk_gb = float(Variable.get(context.get('min_disk_gb_var'), default="80"))
        # Get disk usage
        disk_usage = psutil.disk_usage(disk_path)
        available_gb = disk_usage.free / (1024 * 1024 * 1024)  # Convert to GB
        logging.info(f"Server: {socket.gethostname()} - Disk status for {disk_path}: {available_gb:.2f}GB available, minimum required: {min_disk_gb}GB")
        return available_gb >= min_disk_gb
    except Exception as e:
        logging.error(f"Error checking disk space: {str(e)}")
        return False
