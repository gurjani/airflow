#!/usr/bin/env python3
"""
PCAP CSV import operations for ClickHouse (ipfix_raw)
Handles CSV imports using clickhouse-client subprocess with constant taskId stamping
"""

import subprocess
import logging
import time
from pathlib import Path
import os


def insert_pcap_csv_data(csv_file_path: Path, table_name: str, database_name: str, task_id: int) -> tuple[bool, int]:
    """Bulk import CSV data into ClickHouse using clickhouse-client subprocess.

    Appends a constant task_id and fileDate to every imported row without modifying the source CSV,
    by selecting from ClickHouse input() and adding the constant columns.

    Args:
        csv_file_path: Path to the CSV file to import
        table_name: Target ClickHouse table name (e.g., ipfix_raw)
        database_name: Target ClickHouse database name
        task_id: Task ID to stamp into each row

    Returns:
        tuple: (success: bool, row_count: int)
    """
    CLICKHOUSE_HOST = os.environ["CLICKHOUSE_HOST"]
    CLICKHOUSE_PORT = int(os.environ["CLICKHOUSE_NATIVE_PORT"])
    CLICKHOUSE_USER = os.environ["CLICKHOUSE_USER"]
    CLICKHOUSE_PASSWORD = os.environ["CLICKHOUSE_PASSWORD"]

    # Extract fileDate from filename: format is like "2025-11-17_16-57-56_09589_20251208095707.csv"
    # Extract the 8-digit date (YYYYMMDD) from the filename
    filename = Path(csv_file_path).name
    file_date_str = None
    try:
        # Look for 8 consecutive digits in the filename (YYYYMMDD format)
        import re
        match = re.search(r'(\d{8})\d{6}', filename)
        if match:
            date_str = match.group(1)  # YYYYMMDD
            file_date_str = f"{date_str[0:4]}-{date_str[4:6]}-{date_str[6:8]}"  # YYYY-MM-DD
            logging.info(f"Extracted fileDate from filename: {file_date_str}")
        else:
            logging.warning(f"Could not extract date from filename: {filename}, using current date")
            file_date_str = None
    except Exception as e:
        logging.warning(f"Error extracting date from filename: {e}, using current date")
        file_date_str = None

    # Build fileDate clause
    if file_date_str:
        file_date_clause = f"toDateTime('{file_date_str} 00:00:00') AS fileDate"
    else:
        file_date_clause = "now() AS fileDate"

    # Map CSV header order (input) to table column order (target) explicitly.
    # Target table column order (from table_creations.create_ipfix_raw_table):
    # exportTime, sequenceId, observationDomainId, flowId, IP_SRC_ADDR, IP_DST_ADDR, L4_SRC_PORT, L4_DST_PORT,
    # flowStartMilliseconds, flowEndMilliseconds, PROTOCOL, PADDING, flowEndReason, nokInsideServiceID,
    # nokOutsideServiceID, nokNatSubString, templateId, taskId, fileDate
    # Note: eventTimeMilliseconds, flowHash (FixedString(16)), flowHashString (ALIAS), insertTimeMilliseconds are MATERIALIZED/ALIAS (auto-computed)
    query = f"""
    INSERT INTO {table_name} (
        exportTime,
        sequenceId,
        observationDomainId,
        flowId,
        IP_SRC_ADDR,
        IP_DST_ADDR,
        L4_SRC_PORT,
        L4_DST_PORT,
        flowStartMilliseconds,
        flowEndMilliseconds,
        PROTOCOL,
        PADDING,
        flowEndReason,
        nokInsideServiceID,
        nokOutsideServiceID,
        nokNatSubString,
        templateId,
        taskId,
        fileDate
    )
    SELECT
        exportTime,
        sequenceId,
        observationDomainId,
        flowId,
        IP_SRC_ADDR,
        IP_DST_ADDR,
        L4_SRC_PORT,
        L4_DST_PORT,
        coalesce(flowStartMilliseconds, toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi')) AS flowStartMilliseconds,
        coalesce(flowEndMilliseconds, toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi')) AS flowEndMilliseconds,
        PROTOCOL,
        coalesce(PADDING, '_N') AS PADDING,
        coalesce(flowEndReason, toUInt8(127)) AS flowEndReason,
        toUInt16(coalesce(nokInsideServiceID, toUInt64(0))) AS nokInsideServiceID,
        toUInt16(coalesce(nokOutsideServiceID, toUInt64(0))) AS nokOutsideServiceID,
        coalesce(nokNatSubString, '_N') AS nokNatSubString,
        templateId,
        toUInt64({task_id}) AS taskId,
        {file_date_clause}
    FROM input('
        exportTime DateTime64(3, ''Asia/Tbilisi''),
        sequenceId UInt64,
        observationDomainId UInt64,
        flowId UInt64,
        IP_SRC_ADDR String,
        IP_DST_ADDR String,
        L4_SRC_PORT UInt16,
        L4_DST_PORT UInt16,
        flowStartMilliseconds Nullable(DateTime64(3, ''Asia/Tbilisi'')),
        flowEndMilliseconds Nullable(DateTime64(3, ''Asia/Tbilisi'')),
        PROTOCOL UInt8,
        PADDING Nullable(String),
        flowEndReason Nullable(UInt8),
        nokInsideServiceID Nullable(UInt64),
        nokOutsideServiceID Nullable(UInt64),
        nokNatSubString Nullable(String),
        templateId UInt16
    ')
    FORMAT CSVWithNames
    """

    cmd = [
        "clickhouse-client",
        "--host", CLICKHOUSE_HOST,
        "--port", str(CLICKHOUSE_PORT),
        "--user", CLICKHOUSE_USER,
        "--password", CLICKHOUSE_PASSWORD,
        "--database", database_name,
        "--query", query,
        "--format_csv_delimiter", ";"
    ]
    try:
        start_ts = time.time()
        with open(csv_file_path, "rb") as f:
            result = subprocess.run(
                cmd,
                stdin=f,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )
        duration = time.time() - start_ts
        if result.returncode != 0:
            err = result.stderr.decode('utf-8', errors='replace')
            logging.error(
                f"[ERROR] Bulk import failed for {csv_file_path} (rc={result.returncode}, {duration:.1f}s).\n"
                f"clickhouse-client stderr: {err[:4000]}"
            )
            return False, 0
        logging.info(f"[OK] Bulk import complete for {csv_file_path} using clickhouse-client in {duration:.1f}s.")

        # Verify rows inserted for this task_id
        try:
            verify_cmd = [
                "clickhouse-client",
                "--host", CLICKHOUSE_HOST,
                "--port", str(CLICKHOUSE_PORT),
                "--user", CLICKHOUSE_USER,
                "--password", CLICKHOUSE_PASSWORD,
                "--database", database_name,
                "--query", f"SELECT count() FROM {table_name} WHERE taskId = toUInt64({task_id})"
            ]
            verify = subprocess.run(
                verify_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )
            if verify.returncode == 0:
                count_str = verify.stdout.decode('utf-8', errors='replace').strip()
                try:
                    row_count = int(count_str)
                    logging.info(f"[STATS] Rows inserted for task_id={task_id}: {row_count}")
                    return True, row_count
                except ValueError:
                    logging.warning(f"[WARN] Could not parse row count '{count_str}' as integer")
                    return True, 0
            else:
                verr = verify.stderr.decode('utf-8', errors='replace')
                logging.warning(f"[WARN] Could not verify inserted rows for task_id={task_id}. stderr: {verr[:2000]}")
                return True, 0
        except Exception as ve:
            logging.warning(f"[WARN] Verification step failed: {ve}")
            return True, 0
    except Exception as e:
        logging.error(f"[ERROR] Bulk import failed for {csv_file_path}: {e}")
        return False, 0
