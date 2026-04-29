import logging
from datetime import datetime
from airflow.models import Variable
from functions.get_files_logic.get_files_processor import parse_datetime_filter_value

# Used by get_files DAG to validate SFTP directory names and age
def is_valid_date_directory(context, dir_name: str) -> bool:
    """
    Validate if a directory name is in YYYYMMDD format and falls within a given date range.
    
    Args:
        dir_name: Directory name to validate
    
    Returns:
        bool: True if directory is valid, False otherwise
    """
    # Skip if directory name is not in YYYYMMDD format
    if not (len(dir_name) == 8 and dir_name.isdigit()):
        # logging.info(f"⏭️ Skipping non-date directory: {dir_name}")
        return False

    try:
        dir_date = datetime.strptime(dir_name, "%Y%m%d")

        from_date_str = Variable.get(context.get('from_date_var'), None)
        to_date_str = Variable.get(context.get('to_date_var'), None)

        if not from_date_str or not to_date_str:
            logging.info("📄 from_date or to_date not provided in context; skipping directory.")
            return False

        from_datetime = parse_datetime_filter_value(from_date_str)
        to_datetime = parse_datetime_filter_value(to_date_str)
        
        if from_datetime is None or to_datetime is None:
            logging.warning(f"⚠️ Could not parse from_date '{from_date_str}' or to_date '{to_date_str}'")
            return False

        from_date = from_datetime.date()
        to_date = to_datetime.date()

        if from_date <= dir_date.date() <= to_date:
            logging.info(f"✅ Adding directory: {dir_name} (from {dir_date})")
            return True
        else:
            # logging.info(f"⏭️ Skipping directory outside range: {dir_name} (from {dir_date})")
            return False

    except ValueError as e:
        logging.warning(f"⚠️ Could not parse directory name {dir_name}: {e}")
        return False