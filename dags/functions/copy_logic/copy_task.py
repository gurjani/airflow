import logging
from functions.copy_logic.copy_processor import setup_copy_environment, process_single_file
from functions.copy_logic.retrieve_files import get_queued_files
from airflow.sdk import Variable

def copy_task(**context):
    """Task to copy files from SFTP"""
    try:
        conn, sftp_hook, clickhouse_database, clickhouse_client, sftp_downloads_dir = setup_copy_environment(context)
        processed_count = 0
        skipped_count = 0
        error_count = 0
        batch_size = 20  # Reasonable batch size for iterative fetching
        max_files_per_run = int(Variable.get(context.get('max_files_per_run_var'), default=4))
        max_errors_key = context.get('max_errors_per_run_var')
        max_errors_per_run = int(Variable.get(max_errors_key, default=3)) if max_errors_key else 3
        consecutive_all_skipped = 0  # Track batches where all files are skipped
        page_offset = 0  # Paginate through ClickHouse queue when batches yield no progress
        
        while processed_count < max_files_per_run:
            queued_files = get_queued_files(context, batch_size, clickhouse_database, clickhouse_client, offset=page_offset)
            if not queued_files:
                if page_offset > 0:
                    logging.info("📭 Reached end of ClickHouse queue (no more files beyond current offset)")
                else:
                    logging.info("📭 No more queued files available")
                break
            
            skipped_reasons = {}


            batch_processed = 0
            batch_skipped = 0
            
            for file_info in queued_files:
                if processed_count >= max_files_per_run:
                    break
                processed, skipped, reason = process_single_file(context, file_info, sftp_hook, sftp_downloads_dir, conn, clickhouse_database, clickhouse_client)
                if processed:
                    processed_count += 1
                    batch_processed += 1
                if skipped:
                    skipped_count += 1
                    batch_skipped += 1
                    file_name = file_info.get('file_name', 'Unknown')
                    # Only log skipped files if reason is not 'completed'
                    if reason != 'completed':
                        logging.info(f"⏭️ Skipping file '{file_name}' (Reason: {reason})")
                    if reason not in skipped_reasons:
                        skipped_reasons[reason] = 0
                    skipped_reasons[reason] += 1
                # Count errors (not processed and not skipped)
                if not processed and not skipped:
                    error_count += 1
                    if error_count >= max_errors_per_run:
                        logging.error(f" Error threshold reached ({error_count}/{max_errors_per_run}). Aborting task early.")
                        raise Exception("Error threshold reached in copy_task")
            
            # Safeguard: if entire batch was skipped and no files were processed, break to prevent infinite loop
            if batch_processed == 0 and batch_skipped == len(queued_files):
                # No progress on this page → advance to next page
                consecutive_all_skipped += 1
                page_offset += batch_size
                logging.warning(f"⚠️ Batch {consecutive_all_skipped}: No progress on page; advancing to next page (offset={page_offset})")
                continue
            else:
                # Progress was made → restart from top of the queue to honor chronological order
                consecutive_all_skipped = 0
                page_offset = 0
        
        logging.info(f" Processed {processed_count} files")
        logging.info(f" Skipped {skipped_count} files")
    except Exception as e:
        logging.error(f"ERROR: Error in copy_task: {e}")
        raise