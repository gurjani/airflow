import logging
from airflow.sdk import Variable
from airflow.providers.sftp.hooks.sftp import SFTPHook

from functions.get_files_logic.directory_date_check import is_valid_date_directory
from functions.get_files_logic.get_files_processor import (
    parse_datetime_filter_value,
    process_sftp_directory,
    setup_get_files_environment,
)

def get_files_task(**context):
    """Get files from SFTP server and store their metadata"""
    sftp_client = None
    try:
        sftp_conn_id = Variable.get(context.get('sftp_conn_id_var'), 'sftp_1')    
        clickhouse_database, clickhouse_client, server_name, root_path, file_pattern, skip_date_filter = setup_get_files_environment(context)
        sftp_hook = SFTPHook(ssh_conn_id=sftp_conn_id)
        sftp_client = sftp_hook.get_conn()
        base_path = root_path
        all_dirs = sftp_client.listdir(base_path)
        active_dirs = []
        skipped_dirs_count = 0
        processed_count = 0
        skipped_files_count = 0
        error_count = 0
        
        if skip_date_filter:
            # TBLS/KTS servers: files are directly in root path, no subdirectories
            logging.info(f"📁 Processing files directly in {base_path}")
            from_date_value = Variable.get(context.get('from_date_var'), None)
            to_date_value = Variable.get(context.get('to_date_var'), None)
            file_from_datetime = parse_datetime_filter_value(from_date_value)
            file_to_datetime = parse_datetime_filter_value(to_date_value)
            p, s, e = process_sftp_directory(
                sftp_client,
                base_path,
                clickhouse_database,
                clickhouse_client,
                server_name,
                file_pattern,
                file_from_datetime=file_from_datetime,
                file_to_datetime=file_to_datetime,
            )
            processed_count += p
            skipped_files_count += s
            error_count += e
        else:
            # DEFAULT server: scan date-based subdirectories first
            from_date_value = Variable.get(context.get('from_date_var'), None)
            to_date_value = Variable.get(context.get('to_date_var'), None)
            file_from_datetime = parse_datetime_filter_value(from_date_value)
            file_to_datetime = parse_datetime_filter_value(to_date_value)
            for dir_name in all_dirs:
                if dir_name in ['.', '..']:
                    continue
                if not is_valid_date_directory(context, dir_name):
                    skipped_dirs_count += 1
                    continue
                active_dirs.append(dir_name)
            
            for dir_name in active_dirs:
                date_dir = f"{base_path}/{dir_name}"
                p, s, e = process_sftp_directory(sftp_client, date_dir, clickhouse_database, clickhouse_client, server_name, file_pattern, file_from_datetime, file_to_datetime)
                processed_count += p
                skipped_files_count += s
                error_count += e
        logging.info("="*50)
        logging.info(f"📊 Processing Summary for {context.get('flow_name_var', 'flow1')} - {server_name}:")
        logging.info(f"✅ Successfully recorded files: {processed_count}")
        logging.info(f"❌ Files with errors: {error_count}")
        logging.info(f"⏭️ Skipped files: {skipped_files_count}")
        logging.info(f"⏭️ Skipped directories: {skipped_dirs_count}")
        logging.info("="*50)
        return processed_count, skipped_files_count, error_count
    except Exception as e:
        logging.error(f"❌ Error in get_files_task: {e}")
        raise
    finally:
        # Close SFTP connection to release resources
        if sftp_client is not None:
            try:
                sftp_client.close()
                logging.debug("✅ SFTP connection closed")
            except Exception as e:
                logging.warning(f"⚠️ Error closing SFTP connection: {e}")