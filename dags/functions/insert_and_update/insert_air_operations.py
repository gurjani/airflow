#!/usr/bin/env python3
"""
AIR Records import operations for ClickHouse
Handles JSONL file imports with chunked streaming for Ericsson AIR CDR data
"""

import logging
import json
import subprocess
import gzip
import time
import os
from pathlib import Path


def serialize_complex_value(value):
    """Convert complex nested structures to JSON strings for ClickHouse."""
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False, separators=(',', ':'))
    return value


def insert_air_jsonl_data(jsonl_file_path: Path, database_name: str, task_id: int) -> tuple[bool, int]:
    """
    Import AIR JSONL data into ClickHouse using chunked streaming.
    
    Args:
        jsonl_file_path: Path to the JSONL file (can be .jsonl or .jsonl.gz)
        database_name: ClickHouse database name
        task_id: PostgreSQL task ID for tracking
        
    Returns:
        tuple: (success: bool, row_count: int)
    """
    try:
        # Get ClickHouse credentials from environment
        CLICKHOUSE_HOST = os.environ.get("CLICKHOUSE_HOST", "localhost")
        CLICKHOUSE_PORT = os.environ.get("CLICKHOUSE_NATIVE_PORT", "9000")
        CLICKHOUSE_USER = os.environ.get("CLICKHOUSE_USER", "default")
        CLICKHOUSE_PASSWORD = os.environ.get("CLICKHOUSE_PASSWORD", "")
        
        query = f"INSERT INTO {database_name}.air FORMAT JSONEachRow"
        
        if not isinstance(jsonl_file_path, Path):
            jsonl_file_path = Path(jsonl_file_path)
        
        if not jsonl_file_path.exists() or not jsonl_file_path.is_file():
            logging.error(f"❌ JSONL path invalid: {jsonl_file_path}")
            return False, 0

        is_gzipped = str(jsonl_file_path).lower().endswith('.gz')

        cmd = [
            "clickhouse-client",
            "--host", CLICKHOUSE_HOST,
            "--port", CLICKHOUSE_PORT,
            "--user", CLICKHOUSE_USER,
            "--password", CLICKHOUSE_PASSWORD,
            "--query", query
        ]

        batch_size = 1000
        batch_lines = []
        rows_streamed = 0
        start_ts = time.time()
        source_file = jsonl_file_path.name

        try:
            open_func = gzip.open if is_gzipped else open
            with open_func(jsonl_file_path, 'rt', encoding='utf-8') as f:
                line_number = 0
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    
                    line_number += 1
                    
                    try:
                        record = json.loads(line)
                    except json.JSONDecodeError as decode_err:
                        logging.error(f"❌ Invalid JSON at line {line_number}: {decode_err}")
                        return False, 0

                    # Handle record format - array with [recordType, data]
                    if isinstance(record, list) and len(record) >= 2:
                        record_type = record[0]
                        record_data = record[1]
                        if line_number <= 2:
                            logging.info(f"🔍 Record {line_number}: type={record_type}, {len(record_data)} fields")
                    else:
                        logging.error(f"❌ Unexpected record format at line {line_number}: {type(record)}")
                        continue
                    
                    if not record_data:
                        logging.error(f"❌ Empty record_data at line {line_number}")
                        continue

                    # Store the full record data as JSON string (contains arrays and complex structures)
                    normalized_record = {
                        'record_type': record_type,
                        'record_data': json.dumps(record_data, ensure_ascii=False, separators=(',', ':'))
                    }

                    # Extract top-level scalar fields for querying
                    for key, value in record_data.items():
                        # Skip complex nested objects/arrays - they're already in record_data
                        if key in ('accountInformationBeforeRefill', 'accountInformationAfterRefill', 
                                   'selectionTreeParameter', 'treeDefinedFields'):
                            # These are complex objects/arrays - serialize to string
                            normalized_record[key] = serialize_complex_value(value)
                        elif not isinstance(value, (list, dict)):
                            # Simple scalar values - add directly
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
                    
                    if line_number == 1:
                        logging.info(f"🔍 First JSON line (first 500 chars): {json_line[:500]}")
                    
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
            logging.info(f"✅ AIR chunked import complete for {jsonl_file_path} in {duration:.1f}s. Rows: {rows_streamed}")
            return True, rows_streamed
        except Exception as stream_err:
            logging.error(f"❌ Streaming failed: {stream_err}")
            return False, 0

    except Exception as e:
        logging.error(f"❌ AIR import error: {str(e)}")
        return False, 0
