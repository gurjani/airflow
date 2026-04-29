#!/usr/bin/env python3
"""
DNS (DNSTAP) JSONL import operations for ClickHouse
Handles JSONL file imports with chunked streaming for DNSTAP-decoded records
"""

import logging
import json
import subprocess
import gzip
import time
import os
import re
import ipaddress
from pathlib import Path
from typing import Tuple


_DNS_ANSWER_LINE_RE = re.compile(r"^\S+\s+\d+\s+IN\s+\S+\s+\S+")


def _normalize_dns_name(name: str | None) -> str | None:
    if not name:
        return None
    n = str(name).strip()
    if not n:
        return None
    if n.endswith('.'):
        n = n[:-1]
    return n.lower() or None


def _extract_question_name(message_text: str | None) -> str | None:
    if not message_text:
        return None
    lines = str(message_text).splitlines()
    in_question = False
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith(';; QUESTION SECTION:'):
            in_question = True
            continue
        if in_question and s.startswith(';;'):
            break
        if in_question and s.startswith(';'):
            first = s.split()[0]
            name = first[1:] if first.startswith(';') else first
            return _normalize_dns_name(name)
    return None


def _extract_answer_rrs(message_text: str | None) -> list[tuple[str, str, str]]:
    if not message_text:
        return []
    lines = str(message_text).splitlines()
    in_answer = False
    rrs: list[tuple[str, str, str]] = []
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith(';; ANSWER SECTION:'):
            in_answer = True
            continue
        if in_answer and s.startswith(';;'):
            break
        if not in_answer:
            continue
        if s.startswith(';'):
            continue
        if not _DNS_ANSWER_LINE_RE.match(s):
            continue
        parts = s.split()
        if len(parts) < 5:
            continue
        name = _normalize_dns_name(parts[0])
        rtype = parts[3].upper()
        rdata = _normalize_dns_name(parts[4]) if rtype == 'CNAME' else parts[4]
        if name and rdata:
            rrs.append((name, rtype, rdata))
    return rrs


def _is_ip(value: str | None) -> bool:
    if not value:
        return False
    try:
        ipaddress.ip_address(value)
        return True
    except Exception:
        return False


def _extract_resolution(query_message: str | None, response_message: str | None) -> dict:
    query_name = _extract_question_name(response_message) or _extract_question_name(query_message)
    answer_rrs = _extract_answer_rrs(response_message)
    if not query_name or not answer_rrs:
        out: dict[str, object] = {}
        if query_name:
            out['dns_query_name'] = query_name
        return out

    cname_map: dict[str, str] = {}
    a_map: dict[str, list[str]] = {}

    for name, rtype, rdata in answer_rrs:
        if rtype == 'CNAME':
            cname_map[name] = str(rdata)
        elif rtype in ('A', 'AAAA') and _is_ip(str(rdata)):
            a_map.setdefault(name, []).append(str(rdata))

    resolved_name = query_name
    seen: set[str] = set()
    while resolved_name in cname_map and resolved_name not in seen:
        seen.add(resolved_name)
        resolved_name = _normalize_dns_name(cname_map.get(resolved_name)) or resolved_name

    resolved_ips = a_map.get(resolved_name) or []
    resolved_ip = resolved_ips[0] if resolved_ips else None

    out: dict[str, object] = {
        'dns_query_name': query_name,
        'dns_resolved_name': resolved_name,
    }
    if resolved_ip:
        out['dns_resolved_ip'] = resolved_ip
    if resolved_ips:
        out['dns_resolved_ips'] = resolved_ips
    return out


def insert_dns_jsonl_data(jsonl_file_path: Path, table_name: str, database_name: str, task_id: int, site: str | None = None) -> tuple[bool, int]:
    """
    Import DNS JSONL data into ClickHouse using chunked streaming.

    Args:
        jsonl_file_path: Path to the JSONL file (can be .jsonl or .jsonl.gz)
        table_name: Target ClickHouse table name (e.g., dns)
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

        query = f"INSERT INTO {database_name}.{table_name} FORMAT JSONEachRow"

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

        batch_size = 1000
        batch_lines: list[str] = []
        rows_streamed = 0
        start_ts = time.time()
        source_file = jsonl_file_path.name
        site_value = (site or '').strip().lower()

        def _open_text():
            open_func = gzip.open if is_gzipped else open
            return open_func(jsonl_file_path, 'rt', encoding='utf-8')

        def _to_clickhouse_row(rec: object) -> dict:
            record_type = None
            identity = None
            version = None
            msg_map = None

            if isinstance(rec, dict):
                record_type = rec.get('type')
                identity = rec.get('identity')
                version = rec.get('version')
                msg_map = rec.get('message') if isinstance(rec.get('message'), dict) else None
                if msg_map is None:
                    msg_map = rec
            else:
                msg_map = {}

            message_type = msg_map.get('type') if isinstance(msg_map, dict) else None

            query_time = msg_map.get('query_time') if isinstance(msg_map, dict) else None
            response_time = msg_map.get('response_time') if isinstance(msg_map, dict) else None
            socket_family = msg_map.get('socket_family') if isinstance(msg_map, dict) else None
            socket_protocol = msg_map.get('socket_protocol') if isinstance(msg_map, dict) else None
            query_address = msg_map.get('query_address') if isinstance(msg_map, dict) else None
            response_address = msg_map.get('response_address') if isinstance(msg_map, dict) else None

            query_port = msg_map.get('query_port') if isinstance(msg_map, dict) else None
            response_port = msg_map.get('response_port') if isinstance(msg_map, dict) else None
            try:
                query_port = int(query_port) if query_port is not None else None
            except Exception:
                query_port = None
            try:
                response_port = int(response_port) if response_port is not None else None
            except Exception:
                response_port = None

            query_message = msg_map.get('query_message') if isinstance(msg_map, dict) else None
            response_message = msg_map.get('response_message') if isinstance(msg_map, dict) else None

            resolution = _extract_resolution(query_message, response_message)

            try:
                if isinstance(rec, dict):
                    enriched = {**rec, **resolution}
                    if site_value:
                        enriched['site'] = site_value
                    record_data = json.dumps(enriched, ensure_ascii=False, separators=(",", ":"))
                else:
                    record_data = json.dumps(rec, ensure_ascii=False, separators=(",", ":"))
            except Exception:
                record_data = ''

            return {
                'task_id': int(task_id),
                'record_type': record_type,
                'identity': identity,
                'version': version,
                'message_type': message_type,
                'query_time': query_time,
                'response_time': response_time,
                'socket_family': socket_family,
                'socket_protocol': socket_protocol,
                'query_address': query_address,
                'response_address': response_address,
                'query_port': query_port,
                'response_port': response_port,
                'query_message': str(query_message or ''),
                'response_message': str(response_message or ''),
                'record_data': record_data,
                'source_file': source_file,
            }

        try:
            first_non_empty = None
            with _open_text() as f:
                for raw in f:
                    s = raw.strip()
                    if s:
                        first_non_empty = s
                        break

            if first_non_empty is None:
                logging.warning(f"⚠️ File is empty: {jsonl_file_path}")
                return True, 0

            # Determine if JSONL (first non-empty line is a full JSON object) or a multi-line JSON document
            treat_as_jsonl = False
            try:
                first_parsed = json.loads(first_non_empty)
                treat_as_jsonl = isinstance(first_parsed, dict)
            except json.JSONDecodeError:
                treat_as_jsonl = False

            if treat_as_jsonl:
                with _open_text() as f:
                    line_number = 0
                    for line in f:
                        line = line.strip()
                        if not line:
                            continue

                        line_number += 1
                        try:
                            rec = json.loads(line)
                        except json.JSONDecodeError as decode_err:
                            logging.error(f"❌ Invalid JSON at line {line_number}: {decode_err}")
                            return False, 0

                        row = _to_clickhouse_row(rec)
                        json_line = json.dumps(row, ensure_ascii=False, separators=(",", ":"))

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
            else:
                with _open_text() as f:
                    doc = json.loads(f.read())
                records = doc if isinstance(doc, list) else [doc]
                for i, rec in enumerate(records, start=1):
                    row = _to_clickhouse_row(rec)
                    json_line = json.dumps(row, ensure_ascii=False, separators=(",", ":"))
                    if i == 1:
                        logging.info(f"🔍 First JSON row (first 500 chars): {json_line[:500]}")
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
            logging.info(f"✅ DNS chunked import complete for {jsonl_file_path} in {duration:.1f}s. Rows: {rows_streamed}")
            return True, rows_streamed
        except Exception as stream_err:
            logging.error(f"❌ Streaming failed: {stream_err}")
            return False, 0

    except Exception as e:
        logging.error(f"❌ DNS import error: {str(e)}")
        return False, 0
