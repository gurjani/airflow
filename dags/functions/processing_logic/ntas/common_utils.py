from __future__ import annotations
from typing import Optional, Dict, Any, List


def tbcd_to_str(b: bytes) -> str:
    out: List[str] = []
    for byte in b:
        lo = byte & 0x0F
        hi = (byte >> 4) & 0x0F
        for nib in (lo, hi):
            if nib == 0xF:
                continue
            if 0 <= nib <= 9:
                out.append(chr(ord('0') + nib))
            else:
                out.append({0xA: '*', 0xB: '#', 0xC: 'a', 0xD: 'b', 0xE: 'c'}.get(nib, '?'))
    return ''.join(out)


def ascii_strip(b: bytes) -> str:
    s = ''.join(chr(x) if 32 <= x <= 126 else ' ' for x in b)
    return s.strip()


def u8(b: bytes) -> int:
    return b[0] if b else 0


def u16(b: bytes, end: str) -> int:
    return int.from_bytes(b, 'big' if end == 'be' else 'little')


def u24(b: bytes, end: str) -> int:
    return int.from_bytes(b, 'big' if end == 'be' else 'little')


def u32(b: bytes, end: str) -> int:
    return int.from_bytes(b, 'big' if end == 'be' else 'little')


def to_hex(b: bytes) -> str:
    return b.hex()


def _bcd_to_int(byte: int) -> Optional[int]:
    hi = (byte >> 4) & 0x0F
    lo = byte & 0x0F
    if hi > 9 or lo > 9:
        return None
    return hi * 10 + lo


def _bcd_to_int_swapped(byte: int) -> Optional[int]:
    hi = (byte >> 4) & 0x0F
    lo = byte & 0x0F
    if hi > 9 or lo > 9:
        return None
    return lo * 10 + hi


def time_try_decode7(b: bytes) -> Optional[str]:
    if len(b) != 7:
        return None
    if all(x == 0xFF for x in b):
        return None
    candidates = []
    for decode in (_bcd_to_int, _bcd_to_int_swapped):
        ss = decode(b[0]); mm = decode(b[1]); hh = decode(b[2]); dd = decode(b[3]); mo = decode(b[4])
        if None in (ss, mm, hh, dd, mo):
            continue
        y_le_lo = decode(b[5]); y_le_hi = decode(b[6])
        if None not in (y_le_lo, y_le_hi):
            year = y_le_hi * 100 + y_le_lo
            candidates.append((year, mo, dd, hh, mm, ss))
        y_be_hi = decode(b[5]); y_be_lo = decode(b[6])
        if None not in (y_be_hi, y_be_lo):
            year = y_be_hi * 100 + y_be_lo
            candidates.append((year, mo, dd, hh, mm, ss))
    for year, mo, dd, hh, mm, ss in candidates:
        if 1900 <= year <= 2099 and 1 <= mo <= 12 and 1 <= dd <= 31 and 0 <= hh <= 23 and 0 <= mm <= 59 and 0 <= ss <= 59:
            return f"{year:04d}-{mo:02d}-{dd:02d}T{hh:02d}:{mm:02d}:{ss:02d}"
    return None
