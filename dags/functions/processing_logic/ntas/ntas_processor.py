"""
NTAS file processor for Airflow DAGs.
Processes Nokia NTAS CDR files and converts them to JSONL.
"""
import gzip
import logging
import os
import shutil
from pathlib import Path

from functions.authentication.postgres_auth import get_postgres_connection
from functions.directory_stuff.directory_management import (
    ensure_ntas_backup_directory_exists,
    ensure_ntas_downloads_exist,
    ensure_ntas_error_directory_exists,
    ensure_ntas_processed_data_exists,
)
from functions.insert_and_update.insert_operations import insert_file_processing_record
from functions.insert_and_update.record_updates import mark_file_processed
from functions.processing_logic.ntas.ntas_decoder import decode_ntas_file
from functions.status_check.file_status_check import (
    is_file_processed,
    is_file_processing,
    is_file_stuck_processing,
)
from functions.tables.table_creations import create_processed_files_table


def process_ntas_file(**context) -> None:
    """Process NTAS files using the project's standard processor flow."""
    from airflow.sdk import Variable

    task_id = context['task_instance'].task_id
    max_errors_per_run_var = context.get('max_errors_per_run_var', 'flow3_ntas_max_errors_per_run')
    file_patterns_var = context.get('file_patterns_var', 'flow3_ntas_file_patterns')

    try:
        max_errors_per_run = int(Variable.get(max_errors_per_run_var, default='5'))
        file_patterns = [p.strip() for p in Variable.get(
            file_patterns_var,
            default='*.dat,*.dat.gz,*.cdr,*.cdr.gz,*.ntas,*.ntas.gz',
        ).split(',') if p.strip()]
        keep_source_files = Variable.get('flow3_ntas_keep_source_files', default='true').lower() == 'true'
        compact_output = Variable.get('flow3_ntas_compact_output', default='true').lower() == 'true'
    except Exception:
        max_errors_per_run = 5
        file_patterns = ['*.dat', '*.dat.gz', '*.cdr', '*.cdr.gz', '*.ntas', '*.ntas.gz']
        keep_source_files = True
        compact_output = True

    try:
        conn = get_postgres_connection()
        schema = os.environ.get("POSTGRES_SCHEMA")
        create_processed_files_table(conn, schema)

        downloads_dir = ensure_ntas_downloads_exist()
        processed_data_dir = ensure_ntas_processed_data_exists()
        error_dir = ensure_ntas_error_directory_exists()
        backup_dir = ensure_ntas_backup_directory_exists()
    except Exception as exc:
        logging.error("Error in NTAS setup: %s", exc)
        raise

    files_to_process = []
    for pattern in file_patterns:
        needle = pattern.replace('*', '').lower()
        for root, _dirs, files in os.walk(downloads_dir):
            for file_name in files:
                if needle and needle not in file_name.lower():
                    continue
                rel_path = os.path.relpath(os.path.join(root, file_name), downloads_dir)
                files_to_process.append(rel_path)

    files_to_process = sorted(
        set(files_to_process),
        key=lambda rel_path: os.path.getmtime(os.path.join(downloads_dir, rel_path)),
    )

    if not files_to_process:
        logging.info("No NTAS files found to process")
        conn.close()
        return

    dag_type = 'processor_ntas'
    error_count = 0
    processed_any = False

    for rel_path in files_to_process:
        if error_count >= max_errors_per_run:
            logging.warning("Reached NTAS max errors (%s), stopping", max_errors_per_run)
            break

        base_name = os.path.basename(rel_path)
        if base_name.endswith('.tmp') or base_name.startswith('.'):
            continue

        source_file_path = os.path.join(downloads_dir, rel_path)
        file_path_obj = Path(downloads_dir) / rel_path

        if is_file_processed(conn, file_path_obj, dag_type):
            continue

        is_stuck = is_file_stuck_processing(conn, file_path_obj, dag_type)
        if is_stuck:
            logging.warning("Found stuck NTAS file, reprocessing: %s", rel_path)
        else:
            status = is_file_processing(conn, file_path_obj, dag_type, return_status=True)
            if status == 'failed':
                logging.info("Skipping NTAS file previously marked failed: %s", rel_path)
                continue
            if status == 'processing':
                logging.info("Skipping NTAS file already being processed: %s", rel_path)
                continue

        if not insert_file_processing_record(conn, file_path_obj, dag_type, task_name=task_id):
            continue

        try:
            logging.info("Processing NTAS file: %s", rel_path)

            output_base = base_name[:-3] if base_name.lower().endswith('.gz') else base_name
            output_name = output_base + '.jsonl.gz'
            output_file_path = os.path.join(processed_data_dir, output_name)
            backup_file_path = os.path.join(backup_dir, output_name)
            temp_processed_file_path = os.path.join(processed_data_dir, f".{output_name}.{os.getpid()}.tmp")
            temp_raw_path = temp_processed_file_path + '.raw'

            record_count = decode_ntas_file(
                input_path=source_file_path,
                output_path=temp_raw_path,
                compact_output=compact_output,
            )

            if record_count == 0:
                if os.path.exists(temp_raw_path):
                    os.remove(temp_raw_path)
                mark_file_processed(conn, file_path_obj, dag_type, status='failed', error='No records found in file')
                raise Exception('No records found in file')

            with open(temp_raw_path, 'rb') as f_in:
                with gzip.open(temp_processed_file_path, 'wb', compresslevel=6) as f_out:
                    shutil.copyfileobj(f_in, f_out)

            os.remove(temp_raw_path)

            if os.path.exists(output_file_path):
                if os.path.exists(temp_processed_file_path):
                    os.remove(temp_processed_file_path)
            else:
                os.replace(temp_processed_file_path, output_file_path)

            shutil.copy2(output_file_path, backup_file_path)

            if not mark_file_processed(conn, file_path_obj, dag_type, status='completed'):
                raise Exception(f"Failed to mark NTAS file as completed: {rel_path}")

            if keep_source_files:
                logging.info("Keeping NTAS source file for local testing: %s", rel_path)
            else:
                os.remove(source_file_path)
                logging.info("Deleted NTAS source file: %s", rel_path)

            processed_any = True
            logging.info("Successfully processed NTAS file: %s (%s records)", rel_path, record_count)
            break
        except Exception as exc:
            error_count += 1
            logging.error("Error processing NTAS file %s: %s", rel_path, exc, exc_info=True)

            try:
                error_msg = str(exc).replace("'", "''")
                error_msg = error_msg.split(":")[-1].strip() if ":" in error_msg else error_msg
                mark_file_processed(conn, file_path_obj, dag_type, status='failed', error=error_msg)
            except Exception as mark_error:
                logging.error("Failed to mark NTAS file as failed: %s", mark_error)

            try:
                error_file_path = os.path.join(error_dir, os.path.basename(rel_path))
                if os.path.exists(source_file_path):
                    shutil.move(source_file_path, error_file_path)
                    logging.info("Moved failed NTAS file to error directory: %s", error_file_path)
            except Exception as move_error:
                logging.error("Could not move NTAS file to error directory: %s", move_error)

            if 'temp_raw_path' in locals() and os.path.exists(temp_raw_path):
                try:
                    os.remove(temp_raw_path)
                except Exception:
                    pass

            if 'temp_processed_file_path' in locals() and os.path.exists(temp_processed_file_path):
                try:
                    os.remove(temp_processed_file_path)
                except Exception:
                    pass

            if error_count >= max_errors_per_run:
                logging.error("NTAS error threshold reached (%s/%s)", error_count, max_errors_per_run)
                raise

    conn.close()

    if not processed_any:
        logging.info("No NTAS files were processed")
    else:
        logging.info("NTAS processing completed successfully")
