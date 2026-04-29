from __future__ import annotations
from typing import Dict, Any
from functions.processing_logic.ntas.common_utils import (
    ascii_strip,
    time_try_decode7,
    to_hex,
    u16,
    u8,
)


def parse_header_record(frame: bytes, end: str) -> Dict[str, Any]:
    n = len(frame)
    g = lambda off, ln: frame[off:off+ln] if off + ln <= n else b''
    obj: Dict[str, Any] = {}
    obj['record_length'] = u16(g(0, 2), end)
    obj['record_type'] = u8(g(2, 1))
    obj['charging_block_size'] = u8(g(3, 1))
    obj['tape_block_type'] = u16(g(4, 2), end)
    obj['data_length_in_block'] = u16(g(6, 2), end)
    obj['exchange_id'] = ascii_strip(g(8, 10))
    obj['first_record_number'] = int.from_bytes(g(18, 4), 'big')
    obj['batch_seq_number'] = int.from_bytes(g(22, 4), 'big')
    obj['block_seq_number'] = u16(g(26, 2), end)
    t = g(28, 7)
    obj['start_time'] = time_try_decode7(t)
    obj['start_time_hex'] = to_hex(t)
    obj['format_version'] = ascii_strip(g(35, 6))
    return obj
