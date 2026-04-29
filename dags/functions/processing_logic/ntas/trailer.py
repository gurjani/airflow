from __future__ import annotations
from typing import Dict, Any
from functions.processing_logic.ntas.common_utils import (
    ascii_strip,
    time_try_decode7,
    to_hex,
    u16,
    u8,
)


def parse_trailer_record(frame: bytes, end: str) -> Dict[str, Any]:
    n = len(frame)
    g = lambda off, ln: frame[off:off+ln] if off + ln <= n else b''
    obj: Dict[str, Any] = {}
    obj['record_length'] = u16(g(0, 2), end)
    obj['record_type'] = u8(g(2, 1))
    obj['exchange_id'] = ascii_strip(g(3, 10))
    t = g(13, 7)
    obj['end_time'] = time_try_decode7(t)
    obj['end_time_hex'] = to_hex(t)
    obj['last_record_number'] = int.from_bytes(g(20, 4), 'big')
    return obj
