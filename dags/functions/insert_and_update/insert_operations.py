import subprocess
import logging
import time
import gzip
from datetime import datetime
from pathlib import Path
import os
import json
from airflow.sdk import Variable
from functions.insert_and_update.record_updates import update_task_status


# Used by get_files dag to Insert data into ClickHouse
def insert_sftp_file_metadata(file_path: Path, file_name: str, dir_path: str, file_mod_time: datetime, database_name: str, client, server_name: str = 'DEFAULT') -> bool:
    """
    Insert SFTP file metadata into _sftp_files table.
    Used by flow10 for SFTP file discovery.
    
    Args:
        file_path: Full path to file on SFTP
        file_name: Name of the file
        dir_path: Parent directory path
        sftp_conn_id: SFTP connection ID
        file_mod_time: File modification time
        database_name: ClickHouse database name
        client: ClickHouse client instance
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Check if file is already recorded
        check_query = f"""
        SELECT 1 FROM {database_name}._sftp_files 
        WHERE file_path = '{file_path}' AND sftp_name = '{server_name}'
        LIMIT 1
        """
        
        result = client.execute(check_query)
        
        if result:
            # logging.info(f"⏭️ Skipping already recorded file: {file_name}")
            return False
        
        # Insert file metadata into database
        client.execute(
            f"INSERT INTO {database_name}._sftp_files (file_path, file_name, parent_dir, sftp_name, last_modified, status) VALUES",
            [(file_path, file_name, dir_path, server_name, file_mod_time, 'queued')]
        )
            
        logging.info(f"✅ Recorded file: {file_name}")
        return True
            
    except Exception as e:
        logging.error(f"❌ Error recording file {file_name}: {e}")
        return False

# Used by import dags to insert data into PostgreSQL, status marked as "queued"
def create_task_record(conn, file_path: Path, destination_table: str, operation_type: str = 'import', task_name: str = None)-> int:
    """Insert a new record into _tasks table in PostgreSQL with file information and 'queued' status.
    Returns the task_id of the newly created record."""
    try:
        with conn.cursor() as cur:
            # Get file information
            file_path = Path(file_path)
            filename = file_path.name
            filetype = file_path.suffix
            filesize_compressed = None
            filesize_uncompressed = None
            
            # Handle filename and filetype
            if str(file_path).endswith('.gz'):
                filename = file_path.stem
                filetype = None
                filesize_compressed = file_path.stat().st_size
                with gzip.open(file_path, 'rt') as f:
                    filesize_uncompressed = len(f.read().encode('utf-8'))
            else:
                filename = file_path.name
                filetype = file_path.suffix
                filesize_uncompressed = file_path.stat().st_size
            
            # Insert the new task record
            cur.execute("""
            INSERT INTO _tasks 
            (filename, filetype, filesize_compressed, filesize_uncompressed, status, created_at, destination_table, operation_type, task_name)
            VALUES (%s, %s, %s, %s, 'queued', CURRENT_TIMESTAMP, %s, %s, %s)
            RETURNING task_id
            """, (filename, filetype, filesize_compressed, filesize_uncompressed, destination_table, operation_type, task_name))
            
            task_id = cur.fetchone()[0]
            conn.commit()
            
            return task_id
            
    except Exception as e:
        conn.rollback()
        logging.error(f"❌ Error creating task record: {str(e)}")
        raise

# Used by import dags to atomically acquire/restore a processing lock in _tasks
def acquire_import_task_lock(
    conn,
    file_path: Path,
    destination_table: str,
    processing_threshold_minutes: int = 10,
    task_name: str = None,
) -> tuple[bool, int | None, str]:
    """
    Acquire a processing lock for an import task in PostgreSQL _tasks table.

    Behavior mirrors insert_file_processing_record for processors:
    - If latest task for (filename,destination_table) is queued/failed → set to processing and return its task_id
    - If it's processing but older than threshold → reclaim and set to processing, return task_id
    - If it's processing and fresh → do not acquire, return (False, task_id, 'processing')
    - If it's completed → do not acquire, return (False, task_id, 'completed')
    - If no record exists → create queued record, immediately set to processing, return new task_id
    """
    try:
        if isinstance(file_path, str):
            file_path = Path(file_path)
        filename = file_path.stem if str(file_path).endswith('.gz') else file_path.name

        filetype = None
        filesize_compressed = None
        filesize_uncompressed = None
        if str(file_path).endswith('.gz'):
            filetype = None
            try:
                filesize_compressed = file_path.stat().st_size
            except Exception:
                filesize_compressed = None
        else:
            filetype = file_path.suffix
            try:
                filesize_uncompressed = file_path.stat().st_size
            except Exception:
                filesize_uncompressed = None

        with conn.cursor() as cur:
            cur.execute(
                f"""
                INSERT INTO _tasks
                    (filename, filetype, filesize_compressed, filesize_uncompressed, status, created_at, updated_at, destination_table, operation_type, task_name)
                VALUES
                    (%s, %s, %s, %s, 'processing', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP, %s, %s, %s)
                ON CONFLICT ON CONSTRAINT unique_task_per_file_dest_op
                DO UPDATE SET
                    status = 'processing',
                    updated_at = CURRENT_TIMESTAMP,
                    error = NULL
                WHERE _tasks.status IN ('queued','failed')
                   OR (
                        _tasks.status = 'processing'
                        AND COALESCE(_tasks.updated_at, _tasks.created_at) < CURRENT_TIMESTAMP - INTERVAL '{processing_threshold_minutes} minutes'
                   )
                RETURNING task_id
                """,
                (filename, filetype, filesize_compressed, filesize_uncompressed, destination_table, 'import', task_name),
            )

            row = cur.fetchone()
            if row:
                task_id = int(row[0])
                conn.commit()
                logging.info(f"✅ Acquired import task lock for {filename} (task_id={task_id})")
                return True, task_id, 'acquired'

            # Lock not acquired -> read current state for reason
            cur.execute(
                """
                SELECT task_id, status
                FROM _tasks
                WHERE filename = %s AND destination_table = %s AND operation_type = %s
                LIMIT 1
                """,
                (filename, destination_table, 'import'),
            )
            info = cur.fetchone()
            conn.rollback()
            if info:
                latest_task_id, status = info
                if status == 'completed':
                    return False, int(latest_task_id), 'completed'
                if status == 'processing':
                    return False, int(latest_task_id), 'processing'
                return False, int(latest_task_id), 'unknown'
            return False, None, 'error'

    except Exception as e:
        conn.rollback()
        logging.error(f"❌ Error in acquire_import_task_lock: {e}")
        return False, None, 'error'

# Used by processor and copy dags to insert data in PostgreSQL, status marked as "processing"
def insert_file_processing_record(conn, file_path: Path, dag_type: str, task_name: str = None, server: str = 'PCAP', cur=None)-> bool:
    """Atomically acquire a processing lock by inserting/updating _processed_files.

    Returns True only if a row was inserted or updated (i.e., lock acquired or reclaimed from a stuck/non-processing state).
    """
    # Convert string to Path if needed
    if isinstance(file_path, str):
        file_path = Path(file_path)
    
    file_name = file_path.name
    if dag_type in ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls'):
        # Copy DAGs use file_path as the unique key; relative_path is not used
        relative_path = file_path
        file_path_value = file_path
        conflict_constraint = 'unique_file_per_dag_server'
    elif dag_type == 'processor_pcap':
        base_dir = Path(Variable.get('pcap_downloads_dir', default=os.environ.get('PCAP_DOWNLOADS_DIR')))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif isinstance(dag_type, str) and dag_type.startswith('pcmd_processor_'):
        # Generic PCMD processor: pcmd_processor_<source>
        src = dag_type.split('pcmd_processor_', 1)[1]
        sftp_downloads_dir = Path(Variable.get(f'pcmd_{src}_downloads_dir'))
        relative_path = file_path.relative_to(sftp_downloads_dir)
        file_path_value = sftp_downloads_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif dag_type == 'processor_dns':
        base_dir = Path(Variable.get('dns_downloads_dir'))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif dag_type == 'processor_dns_kts':
        base_dir = Path(Variable.get('dns_kts_downloads_dir'))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif dag_type == 'processor_dns_tbls':
        base_dir = Path(Variable.get('dns_tbls_downloads_dir'))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif dag_type == 'processor_air':
        base_dir = Path(Variable.get('air_downloads_dir'))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif dag_type == 'processor_sdp':
        base_dir = Path(Variable.get('sdp_downloads_dir'))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif dag_type == 'processor_sgsn':
        base_dir = Path(Variable.get('sgsn_downloads_dir'))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif dag_type == 'processor_ccn_occ':
        base_dir = Path(Variable.get('ccn_occ_downloads_dir'))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif dag_type == 'processor_pgw_sgw_jsonl':
        base_dir = Path(Variable.get('pgw_sgw_jsonl_downloads_dir'))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    elif dag_type == 'processor_pgw_sgw_csv':
        base_dir = Path(Variable.get('pgw_sgw_csv_jsonl_dir'))
        if file_path.is_absolute():
            relative_path = file_path.relative_to(base_dir)
            file_path_value = base_dir / relative_path
        else:
            relative_path = file_path
            file_path_value = base_dir / relative_path
        conflict_constraint = 'unique_relative_path_per_dag_server'
    try:
        # Use provided cursor or create new one
        cursor = cur if cur else conn.cursor()

        # Atomic processing lock acquisition / reclamation
        #
        # This single UPSERT replaces the need for a separate "update_file_processing_record" call.
        # It works as follows:
        # - INSERT a new row with status='processing' when no row exists for the unique key
        #   (file_path+dag_type for copier; relative_path+dag_type otherwise).
        # - ON CONFLICT, UPDATE only when the existing row is eligible to be reclaimed:
        #     * status IN ('queued','failed'), OR
        #     * status='processing' AND processed_at older than 30 minutes (stuck)
        # - When updating, it also stamps processed_at=CURRENT_TIMESTAMP, clears error, and records task_name
        # - The WHERE clause on the DO UPDATE ensures we only modify eligible rows; otherwise no row is returned,
        #   and the caller treats this as "lock not acquired".
        #
        # In short, this is the canonical, race-safe way to mark a file as processing and reclaim stuck locks.
        # Single upsert that only updates if the existing row is stuck processing (>30m) or not currently processing/completed
        query = f"""
        INSERT INTO _processed_files 
            (relative_path, file_name, status, error, dag_type, file_path, task_name, server)
        VALUES (
            CASE WHEN %s IN ('pcap_copier', 'pcmd_copier_kts', 'pcmd_copier_tbls') THEN NULL ELSE %s END,
            %s,
            'processing',
            NULL,
            %s,
            %s,
            %s,
            %s
        )
        ON CONFLICT ON CONSTRAINT {conflict_constraint}
        DO UPDATE SET 
            status = CASE 
                        WHEN _processed_files.status IN ('queued','failed') THEN 'processing'
                        WHEN _processed_files.status = 'processing' AND _processed_files.processed_at < CURRENT_TIMESTAMP - INTERVAL '30 minutes' THEN 'processing'
                        ELSE _processed_files.status
                     END,
            processed_at = CASE 
                              WHEN _processed_files.status IN ('queued','failed')
                                   OR (_processed_files.status = 'processing' AND _processed_files.processed_at < CURRENT_TIMESTAMP - INTERVAL '30 minutes')
                              THEN CURRENT_TIMESTAMP
                              ELSE _processed_files.processed_at
                           END,
            error = NULL,
            task_name = %s,
            server = %s
        WHERE (_processed_files.status IN ('queued','failed'))
           OR (_processed_files.status = 'processing' AND _processed_files.processed_at < CURRENT_TIMESTAMP - INTERVAL '30 minutes')
        RETURNING 1
        """

        cursor.execute(
            query,
            (
                dag_type,
                str(relative_path),
                file_name,
                dag_type,
                str(file_path_value),
                task_name,
                server,
                task_name,
                server,
            ),
        )

        row = cursor.fetchone()
        if not cur:
            # Commit only if we created the cursor
            if row:
                conn.commit()
            else:
                conn.rollback()

        if row:
            logging.info(f"✅ Acquired processing lock for: {file_name}")
            return True
        else:
            logging.debug(f"⏭️ Could not acquire processing lock (already processing/completed): {file_name}")
            return False

    except Exception as e:
        if not cur:
            conn.rollback()
        logging.error(f"❌ Error in insert_file_processing_record: {str(e)}")
        return False


# Used by Nokia PGW_SGW import DAGs to insert JSONL data into ClickHouse pgw_records table
def insert_pgw_jsonl_data(jsonl_file_path, table_name: str, database_name: str, task_id: str) -> tuple[bool, int]:
    """Bulk import PGW/SGW JSONL data into ClickHouse pgw_records table.

    Streams the JSONL file directly to ClickHouse with gzip compression,
    injects task_id and source_file into each JSON object on-the-fly.

    Args:
        jsonl_file_path: Path to JSONL file to import
        table_name: Target ClickHouse table name (pgw_records)
        database_name: Target ClickHouse database name
        task_id: Task ID (UUID) to inject into records

    Returns:
        tuple: (success: bool, row_count: int) - success status and number of rows inserted
    """
    CLICKHOUSE_HOST = os.environ["CLICKHOUSE_HOST"]
    CLICKHOUSE_PORT = int(os.environ["CLICKHOUSE_NATIVE_PORT"])
    CLICKHOUSE_USER = os.environ["CLICKHOUSE_USER"]
    CLICKHOUSE_PASSWORD = os.environ["CLICKHOUSE_PASSWORD"]

    query = f"INSERT INTO {database_name}.{table_name} FORMAT JSONEachRow"

    try:
        start_ts = time.time()
        logging.info(f"📥 Starting PGW JSONL import for {jsonl_file_path}")

        if isinstance(jsonl_file_path, str):
            jsonl_file_path = Path(jsonl_file_path)
        if not jsonl_file_path.exists() or not jsonl_file_path.is_file():
            logging.error(f"❌ JSONL path invalid: {jsonl_file_path}")
            return False, 0

        is_gzipped = str(jsonl_file_path).lower().endswith('.gz')

        cmd = [
            "clickhouse-client",
            "--host", CLICKHOUSE_HOST,
            "--port", str(CLICKHOUSE_PORT),
            "--user", CLICKHOUSE_USER,
            "--password", CLICKHOUSE_PASSWORD,
            "--database", database_name,
            "--query", query,
            "--input_format_parallel_parsing", "0"
        ]

        rows_streamed = 0
        source_file = jsonl_file_path.name
        batch_size = 1000
        batch_lines: list[str] = []

        try:
            src_f = gzip.open(jsonl_file_path, 'rt', encoding='utf-8') if is_gzipped else open(jsonl_file_path, 'r', encoding='utf-8')
            with src_f as src:
                for line_number, raw_line in enumerate(src, start=1):
                    line = raw_line.strip()
                    if not line:
                        continue
                    try:
                        record = json.loads(line)
                    except json.JSONDecodeError as decode_err:
                        logging.error(f"❌ Invalid JSON at line {line_number}: {decode_err}")
                        return False, 0

                    if isinstance(record, list) and len(record) >= 2:
                        record_data = record[1]
                        record_data['record_type_name'] = record[0]
                    elif isinstance(record, dict):
                        record_data = record
                    else:
                        logging.error(f"❌ Unexpected record format at line {line_number}: {type(record)}")
                        continue

                    if 'recordOpeningTime' in record_data:
                        timestamp_str = record_data.get('recordOpeningTime')
                        try:
                            dt = datetime.strptime(timestamp_str[:14], '%Y%m%d%H%M%S')
                            record_data['recordOpeningTime'] = dt.strftime('%Y-%m-%d %H:%M:%S')
                        except Exception:
                            record_data['recordOpeningTime'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

                    # JSON columns that need special handling (must be objects, not arrays)
                    json_object_columns = set()
                    
                    # String columns that contain serialized JSON (arrays or complex structures)
                    json_string_columns = {
                        'p_GWAddress',
                        'servingNodeAddress',
                        'servedPDPPDNAddress',
                        'listOfServiceData',
                        'listOfRANSecondaryRATUsageReports',
                    }
                    
                    normalized_record = {}
                    for key, value in record_data.items():
                        # Handle JSON object columns
                        if key in json_object_columns:
                            # Ensure a JSON object for ClickHouse JSON columns
                            if isinstance(value, str):
                                try:
                                    parsed = json.loads(value)
                                    value = parsed
                                except Exception:
                                    pass
                            # If it's a list/tuple, wrap into an object only if not empty
                            if isinstance(value, (list, tuple)):
                                if value:  # Only wrap if non-empty
                                    value = {"items": value}
                                else:
                                    value = {"empty": True}  # Default JSON object for empty arrays
                            # If it's not a dict at this point, wrap into {"value": v}
                            elif not isinstance(value, dict):
                                value = {"value": value}
                        # Handle JSON string columns (serialize arrays/objects to strings)
                        elif key in json_string_columns:
                            if isinstance(value, (list, dict)):
                                value = json.dumps(value, ensure_ascii=False, separators=(',', ':'))
                            elif not isinstance(value, str):
                                value = str(value) if value is not None else ''
                        normalized_record[key] = value

                    # Coerce task_id to UUID string for ClickHouse
                    tid = str(task_id)
                    if not (len(tid) == 36 and tid.count('-') == 4):
                        try:
                            n = int(task_id)
                            tail = format(n, 'x').zfill(12)[-12:]
                            tid = f"00000000-0000-0000-0000-{tail}"
                        except Exception:
                            tid = "00000000-0000-0000-0000-000000000000"

                    clean_record = {"task_id": tid, "source_file": source_file}
                    clean_record.update(normalized_record)

                    json_line = json.dumps(clean_record, ensure_ascii=False, separators=(",", ":"))
                    batch_lines.append(json_line)

                    if len(batch_lines) >= batch_size:
                        payload = ("\n".join(batch_lines) + "\n").encode('utf-8')
                        result = subprocess.run(cmd, input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
                        if result.returncode != 0:
                            logging.error(f"❌ Batch insert failed (rc={result.returncode}). stderr: {result.stderr.decode('utf-8', errors='ignore')[:2000]}")
                            return False, 0
                        rows_streamed += len(batch_lines)
                        batch_lines.clear()

                if batch_lines:
                    payload = ("\n".join(batch_lines) + "\n").encode('utf-8')
                    result = subprocess.run(cmd, input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
                    if result.returncode != 0:
                        logging.error(f"❌ Final batch failed (rc={result.returncode}). stderr: {result.stderr.decode('utf-8', errors='ignore')[:2000]}")
                        return False, 0
                    rows_streamed += len(batch_lines)
                    batch_lines.clear()

            duration = time.time() - start_ts
            logging.info(f"✅ PGW chunked import complete for {jsonl_file_path} in {duration:.1f}s. Rows: {rows_streamed}")
            return True, rows_streamed
        except Exception as stream_err:
            logging.error(f"❌ Streaming failed: {stream_err}")
            return False, 0

    except Exception as e:
        logging.error(f"❌ PGW import error: {str(e)}")
        return False, 0
