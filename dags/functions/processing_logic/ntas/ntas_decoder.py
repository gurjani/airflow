"""
NTAS CDR decoder.
Decodes Nokia TAS/NTAS record-length framed files to JSONL.
"""
import gzip
import json
import logging
from typing import Any, Dict, List, Optional, Tuple

from functions.processing_logic.ntas.constants import NTAS_RECORD_TYPE_MAP
from functions.processing_logic.ntas.misc import set_compact as set_misc_compact
from functions.processing_logic.ntas.registry import get_decoder
from functions.processing_logic.ntas.sip import set_compact as set_sip_compact


def _read_input_bytes(input_path: str) -> bytes:
    with open(input_path, 'rb') as f:
        raw = f.read()

    if len(raw) >= 2 and raw[0] == 0x1F and raw[1] == 0x8B:
        logging.info("Detected gzip-compressed NTAS input; decompressing in memory")
        return gzip.decompress(raw)

    return raw


def _scan_by_reclen(
    data: bytes,
    endianness: str,
    type_off: int = 2,
    max_records: int = 0,
) -> List[Dict[str, Any]]:
    records: List[Dict[str, Any]] = []
    n = len(data)
    pos = 0
    to_int = (lambda b: int.from_bytes(b, 'big')) if endianness == 'be' else (lambda b: int.from_bytes(b, 'little'))
    limit = max_records if max_records > 0 else 1 << 30

    while pos + 2 <= n and len(records) < limit:
        rec_len = to_int(data[pos:pos + 2])
        if rec_len < 16 or rec_len > 65535 or pos + rec_len > n:
            break

        rec_type = data[pos + type_off] if pos + type_off < n else None
        records.append({
            'offset': pos,
            'length': rec_len,
            'type': rec_type,
            'type_name': NTAS_RECORD_TYPE_MAP.get(rec_type),
        })
        pos += rec_len

    return records


def _detect_endianness(data: bytes, max_records: int = 0) -> Tuple[str, List[Dict[str, Any]]]:
    be_records = _scan_by_reclen(data, 'be', max_records=max_records)
    le_records = _scan_by_reclen(data, 'le', max_records=max_records)

    if len(le_records) > len(be_records):
        return 'le', le_records

    return 'be', be_records


def decode_ntas_file(
    input_path: str,
    output_path: Optional[str] = None,
    max_records: int = 0,
    compact_output: bool = True,
) -> int:
    """
    Decode an NTAS CDR file to JSONL.

    Args:
        input_path: Source NTAS file path. Gzip is detected by magic bytes.
        output_path: Target JSONL path.
        max_records: Optional record cap.
        compact_output: Toggle compact parsed payloads.

    Returns:
        Number of records written.
    """
    set_sip_compact(compact_output)
    set_misc_compact(compact_output)

    data = _read_input_bytes(input_path)
    endianness, records = _detect_endianness(data, max_records=max_records)

    if not records:
        logging.warning("No NTAS records were detected in %s", input_path)
        if output_path:
            with open(output_path, 'w', encoding='utf-8'):
                pass
        return 0

    logging.info(
        "Detected NTAS record framing with endianness=%s and %s candidate records",
        endianness,
        len(records),
    )

    written = 0
    errors = 0
    out_io = open(output_path, 'w', encoding='utf-8') if output_path else None

    try:
        for record in records:
            line: Dict[str, Any] = {
                'offset': record['offset'],
                'length': record['length'],
                'type': record['type'],
                'type_name': record['type_name'],
                'endianness': endianness,
            }

            try:
                decoder = get_decoder(record['type'], record['length'])
                if decoder:
                    key, func = decoder
                    frame = data[record['offset']:record['offset'] + record['length']]
                    line[key] = func(frame, endianness)

                if out_io:
                    out_io.write(json.dumps(line, ensure_ascii=False) + "\n")
                written += 1
            except Exception as exc:
                errors += 1
                logging.warning(
                    "Failed to decode NTAS record at offset %s type=%s length=%s: %s",
                    record['offset'],
                    record['type'],
                    record['length'],
                    exc,
                )

        logging.info(
            "Decoded NTAS file %s: total=%s saved=%s errors=%s",
            input_path,
            len(records),
            written,
            errors,
        )
        return written
    finally:
        if out_io:
            out_io.close()
