#!/usr/bin/env python3
"""
PGW/SGW import operations for ClickHouse
Handles JSONL and CSV file imports with chunked streaming for Nokia PGW/SGW records
"""

import csv
import gzip
import io
import json
import logging
import os
import subprocess
import time
from datetime import datetime
from pathlib import Path

from functions.processing_logic.pgw_sgw_csv.pgw_sgw_csv_decoder import CSV_FIELD_ORDER


def insert_pgw_jsonl_data(jsonl_file_path, table_name: str, database_name: str, task_id: str) -> tuple[bool, int]:
    """Bulk import PGW/SGW JSONL data into ClickHouse pgw_records table.

    Streams the JSONL file directly to ClickHouse with gzip compression,
    injects task_id and source_file into each JSON object on-the-fly.

    Args:
        jsonl_file_path: Path to JSONL file to import
        table_name: Target ClickHouse table name (e.g., pgw_sgw)
        database_name: Target ClickHouse database name
        task_id: Task ID to inject into records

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
        logging.info(f"Starting PGW JSONL import for {jsonl_file_path}")

        if isinstance(jsonl_file_path, str):
            jsonl_file_path = Path(jsonl_file_path)
        if not jsonl_file_path.exists() or not jsonl_file_path.is_file():
            logging.error(f"JSONL path invalid: {jsonl_file_path}")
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
        first_record_logged = False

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
                        logging.error(f"Invalid JSON at line {line_number}: {decode_err}")
                        return False, 0

                    if isinstance(record, list) and len(record) >= 2:
                        record_data = record[1]
                        record_data['record_type_name'] = record[0]
                    elif isinstance(record, dict):
                        record_data = record
                    else:
                        logging.error(f"Unexpected record format at line {line_number}: {type(record)}")
                        continue

                    if 'recordOpeningTime' in record_data:
                        timestamp_str = record_data.get('recordOpeningTime')
                        try:
                            dt = datetime.strptime(timestamp_str[:14], '%Y%m%d%H%M%S')
                            record_data['recordOpeningTime'] = dt.strftime('%Y-%m-%d %H:%M:%S')
                        except Exception:
                            record_data['recordOpeningTime'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

                    json_object_columns = set()
                    json_string_columns = {
                        'p_GWAddress',
                        'servingNodeAddress',
                        'servedPDPPDNAddress',
                        'listOfServiceData',
                        'listOfRANSecondaryRATUsageReports',
                    }
                    array_string_columns = {
                        'servingNodeType',
                        'servingNodeiPv6Address',
                    }

                    normalized_record = {}
                    for key, value in record_data.items():
                        if key in json_object_columns:
                            if isinstance(value, str):
                                try:
                                    value = json.loads(value)
                                except Exception:
                                    pass
                            if isinstance(value, (list, tuple)):
                                value = {"0": value[0]} if value else {}
                            normalized_record[key] = value
                        elif key in json_string_columns:
                            normalized_record[key] = json.dumps(value, ensure_ascii=False, separators=(",", ":")) if isinstance(value, (list, dict)) else (value if value is not None else "")
                        elif key in array_string_columns:
                            if value is None:
                                normalized_record[key] = []
                            elif isinstance(value, (list, tuple)):
                                normalized_record[key] = ["" if v is None else str(v) for v in value]
                            elif isinstance(value, str):
                                normalized_record[key] = [value]
                            else:
                                normalized_record[key] = [json.dumps(value, ensure_ascii=False, separators=(",", ":"))]
                        else:
                            normalized_record[key] = value if not isinstance(value, (list, dict)) else json.dumps(value, ensure_ascii=False, separators=(",", ":"))

                    normalized_record["source_file"] = source_file
                    json_line = json.dumps(normalized_record, ensure_ascii=False, separators=(",", ":"))

                    if not first_record_logged:
                        logging.info(f"PGW JSONL normalized first record: {json_line[:500]}")
                        logging.info(f"PGW JSONL normalized first record tail: {json_line[-200:]}")
                        first_record_logged = True
                    batch_lines.append(json_line)

                    if len(batch_lines) >= batch_size:
                        payload = ("\n".join(batch_lines) + "\n").encode('utf-8')
                        result = subprocess.run(cmd, input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
                        if result.returncode != 0:
                            logging.error(f"Batch insert failed (rc={result.returncode}). stderr: {result.stderr.decode('utf-8', errors='ignore')[:2000]}")
                            return False, 0
                        rows_streamed += len(batch_lines)
                        batch_lines.clear()

                if batch_lines:
                    payload = ("\n".join(batch_lines) + "\n").encode('utf-8')
                    result = subprocess.run(cmd, input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
                    if result.returncode != 0:
                        logging.error(f"Final batch failed (rc={result.returncode}). stderr: {result.stderr.decode('utf-8', errors='ignore')[:2000]}")
                        return False, 0
                    rows_streamed += len(batch_lines)
                    batch_lines.clear()

            duration = time.time() - start_ts
            logging.info(f"PGW/SGW chunked import complete for {jsonl_file_path} in {duration:.1f}s. Rows: {rows_streamed}")
            return True, rows_streamed
        except Exception as stream_err:
            logging.error(f"Streaming failed: {stream_err}")
            return False, 0

    except Exception as e:
        logging.error(f"PGW/SGW import error: {str(e)}")
        return False, 0


def _normalize_csv_row(row: list[str], source_file: str, line_number: int) -> list[str]:
    """Normalize row width to the expected PGW/SGW CSV schema."""
    expected_len = len(CSV_FIELD_ORDER)
    current_len = len(row)

    if current_len < expected_len:
        return row + [''] * (expected_len - current_len)

    if current_len > expected_len:
        extras = row[expected_len:]
        if any(value != '' for value in extras):
            raise ValueError(
                f"Unexpected extra CSV columns in {source_file} at line {line_number}: "
                f"expected {expected_len}, got {current_len}"
            )
        return row[:expected_len]

    return row


def _serialize_csv_batch(rows: list[list[str]]) -> bytes:
    """Serialize rows for ClickHouse CSV ingestion using semicolon delimiter."""
    buffer = io.StringIO()
    writer = csv.writer(
        buffer,
        delimiter=';',
        quoting=csv.QUOTE_MINIMAL,
        lineterminator='\n',
    )
    writer.writerows(rows)
    return buffer.getvalue().encode('utf-8')


def insert_pgw_csv_data(csv_file_path, table_name: str, database_name: str, task_id: int) -> tuple[bool, int]:
    """Bulk import PGW/SGW CSV data into ClickHouse with task and source file injection."""
    CLICKHOUSE_HOST = os.environ["CLICKHOUSE_HOST"]
    CLICKHOUSE_PORT = int(os.environ["CLICKHOUSE_NATIVE_PORT"])
    CLICKHOUSE_USER = os.environ["CLICKHOUSE_USER"]
    CLICKHOUSE_PASSWORD = os.environ["CLICKHOUSE_PASSWORD"]

    query_columns = ["`task_id`"] + [f"`{name}`" for name in CSV_FIELD_ORDER] + ["`source_file`"]
    query = f"INSERT INTO {database_name}.{table_name} ({', '.join(query_columns)}) FORMAT CSV"

    try:
        start_ts = time.time()
        logging.info(f"Starting PGW CSV import for {csv_file_path}")

        if isinstance(csv_file_path, str):
            csv_file_path = Path(csv_file_path)
        if not csv_file_path.exists() or not csv_file_path.is_file():
            logging.error(f"CSV path invalid: {csv_file_path}")
            return False, 0

        is_gzipped = str(csv_file_path).lower().endswith('.gz')

        cmd = [
            "clickhouse-client",
            "--host", CLICKHOUSE_HOST,
            "--port", str(CLICKHOUSE_PORT),
            "--user", CLICKHOUSE_USER,
            "--password", CLICKHOUSE_PASSWORD,
            "--database", database_name,
            "--query", query,
            "--input_format_parallel_parsing", "0",
            "--format_csv_delimiter=;"
        ]

        rows_streamed = 0
        source_file = csv_file_path.name
        batch_size = 1000
        batch_rows: list[list[str]] = []

        try:
            csv.field_size_limit(10_000_000)
            src_f = gzip.open(csv_file_path, 'rt', encoding='utf-8', newline='') if is_gzipped else open(csv_file_path, 'r', encoding='utf-8', newline='')
            with src_f as src:
                reader = csv.reader(src, delimiter=';')
                for line_number, row in enumerate(reader, start=1):
                    if not row:
                        continue
                    if len(row) == 1 and row[0] == '':
                        continue

                    normalized_row = _normalize_csv_row(row, source_file, line_number)
                    batch_rows.append([str(task_id)] + normalized_row + [source_file])

                    if len(batch_rows) >= batch_size:
                        payload = _serialize_csv_batch(batch_rows)
                        result = subprocess.run(cmd, input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
                        if result.returncode != 0:
                            logging.error(f"CSV batch insert failed (rc={result.returncode}). stderr: {result.stderr.decode('utf-8', errors='ignore')[:2000]}")
                            return False, 0
                        rows_streamed += len(batch_rows)
                        batch_rows.clear()

                if batch_rows:
                    payload = _serialize_csv_batch(batch_rows)
                    result = subprocess.run(cmd, input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
                    if result.returncode != 0:
                        logging.error(f"Final CSV batch insert failed (rc={result.returncode}). stderr: {result.stderr.decode('utf-8', errors='ignore')[:2000]}")
                        return False, 0
                    rows_streamed += len(batch_rows)
                    batch_rows.clear()

            duration = time.time() - start_ts
            logging.info(f"PGW/SGW CSV chunked import complete for {csv_file_path} in {duration:.1f}s. Rows: {rows_streamed}")
            return True, rows_streamed
        except Exception as stream_err:
            logging.error(f"CSV streaming failed: {stream_err}")
            return False, 0

    except Exception as e:
        logging.error(f"PGW/SGW CSV import error: {str(e)}")
        return False, 0
