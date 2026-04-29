import os
import logging
from logging.handlers import TimedRotatingFileHandler

def configure_logging():
    log_dir = os.getenv('AIRFLOW__LOGGING__BASE_LOG_FOLDER')

    # Rotate log file every day at midnight. Keep 1 day of old logs.
    handler = TimedRotatingFileHandler(
        filename=os.path.join(log_dir, 'airflow.log'),
        when='midnight',
        backupCount=1,
        encoding='utf-8',
        delay=True
    )
    handler.setLevel(logging.INFO)
    handler.suffix = "%Y-%m-%d"
    handler.extMatch = r"^\d{4}-\d{2}-\d{2}$"

    # Compress rotated logs
    def namer(name):
        return name + ".gz"
    def rotator(source, dest):
        import gzip, shutil
        with open(source, 'rb') as f_in:
            with gzip.open(dest, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
        os.remove(source)

    handler.namer = namer
    handler.rotator = rotator

    logging.getLogger().addHandler(handler)

LOGGING_CONFIG_CLASS = "airflow_local_config.configure_logging"
