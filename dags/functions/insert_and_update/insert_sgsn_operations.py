#!/usr/bin/env python3
"""
SGSN PDP Records import operations for ClickHouse
Handles JSONL file imports with chunked streaming
"""

import logging
import json
import subprocess
import gzip
import time
import os
from pathlib import Path
from datetime import datetime


def serialize_complex_value(value):
    """Convert complex nested structures to JSON strings for ClickHouse."""
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False, separators=(',', ':'))
    return value


def insert_sgsn_jsonl_data(jsonl_file_path: Path, database_name: str, task_id: int) -> tuple[bool, int]:
    """
    Import SGSN JSONL data into ClickHouse using chunked streaming.
    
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
        
        query = f"INSERT INTO {database_name}.sgsn FORMAT JSONEachRow"
        
        if not isinstance(jsonl_file_path, Path):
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
            start_ts = time.time()
            logging.info(f"📥 Starting SGSN JSONL import for {jsonl_file_path}")
            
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

                    # Handle record format - could be dict or array
                    if isinstance(record, list) and len(record) >= 2:
                        # Array format: ["recordTypeName", {data}]
                        record_data = record[1]
                        if line_number <= 2:  # Debug first 2 records
                            logging.info(f"🔍 Record {line_number}: extracted {len(record_data)} fields from array")
                    elif isinstance(record, dict):
                        record_data = record
                        if line_number <= 2:
                            logging.info(f"🔍 Record {line_number}: using dict with {len(record_data)} fields")
                    else:
                        logging.error(f"❌ Unexpected record format at line {line_number}: {type(record)}")
                        continue
                    
                    if not record_data:
                        logging.error(f"❌ Empty record_data at line {line_number}")
                        continue

                    # Parse recordOpeningTime if present
                    if 'recordOpeningTime' in record_data:
                        timestamp_str = record_data.get('recordOpeningTime')
                        # Keep original string for the audit column
                        record_data['recordOpeningTime_str'] = timestamp_str
                        try:
                            dt = datetime.strptime(timestamp_str[:14], '%Y%m%d%H%M%S')
                            record_data['recordOpeningTime'] = dt.strftime('%Y-%m-%d %H:%M:%S')
                        except Exception:
                            record_data['recordOpeningTime'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

                    # All complex fields in SGSN are arrays/objects that need to be serialized to strings
                    array_fields = {
                        'sgsnAddress', 'ggsnAddressUsed', 'servedPDPAddress',
                        'msNetworkCapability', 'cellIdentifier',
                        'diagnostics', 'recordExtensions', 'listOfTrafficVolumes'
                    }
                    
                    normalized_record = {}
                    for key, value in record_data.items():
                        # ClickHouse converts column names to lowercase, so we need to convert keys to lowercase
                        key_lower = key.lower()
                        
                        # Handle different field types appropriately
                        if key in array_fields:
                            # Array/object fields - must be serialized to strings
                            normalized_record[key_lower] = serialize_complex_value(value)
                        else:
                            # Regular fields - keep as-is or serialize if complex
                            normalized_record[key_lower] = serialize_complex_value(value) if isinstance(value, (list, dict)) else value
                    
                    if line_number == 1:  # Debug first record only
                        logging.info(f"🔍 Record {line_number}: normalized_record has {len(normalized_record)} fields")
                        logging.info(f"🔍 All field names: {list(normalized_record.keys())}")
                        # Check specific fields
                        logging.info(f"🔍 diagnostics value: {normalized_record.get('diagnostics', 'MISSING')[:100] if normalized_record.get('diagnostics') else 'EMPTY'}")
                        logging.info(f"🔍 sgsnchange value: {normalized_record.get('sgsnchange', 'MISSING')}")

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

                    # JSON.dumps will properly serialize nested objects for ClickHouse JSON type
                    json_line = json.dumps(clean_record, ensure_ascii=False, separators=(",", ":"))
                    
                    if line_number == 1:  # Debug first record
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
            logging.info(f"✅ SGSN chunked import complete for {jsonl_file_path} in {duration:.1f}s. Rows: {rows_streamed}")
            return True, rows_streamed
        except Exception as stream_err:
            logging.error(f"❌ Streaming failed: {stream_err}")
            return False, 0

    except Exception as e:
        logging.error(f"❌ SGSN import error: {str(e)}")
        return False, 0
