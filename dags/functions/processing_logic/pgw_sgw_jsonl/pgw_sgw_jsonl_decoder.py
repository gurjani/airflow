"""
PGW_SGW ASN.1 Decoder
Decodes Nokia PGW/SGW BER-encoded CDR files to JSON format
Based on the standalone decoder from asn1decoding/nokia/pgw_sgw/main.py
"""
import os
import gzip
import json
import logging
from typing import Optional, Any


def _ber_read_tag(data, i):
    """Read BER tag"""
    if i >= len(data):
        raise ValueError('Truncated tag at end of data')
    first = data[i]
    i += 1
    constructed = (first & 0x20) != 0
    tagnum = first & 0x1F
    if tagnum == 0x1F:
        # High-tag-number form
        while True:
            if i >= len(data):
                raise ValueError('Truncated high-tag-number')
            b = data[i]
            i += 1
            if (b & 0x80) == 0:
                break
    return constructed, i


def _ber_read_len(data, i):
    """Read BER length"""
    if i >= len(data):
        raise ValueError('Truncated length')
    first = data[i]
    i += 1
    if first == 0x80:
        # indefinite length
        return None, i
    if first < 0x80:
        return first, i
    n = first & 0x7F
    if n == 0 or i + n > len(data):
        raise ValueError('Invalid long-form length')
    length = int.from_bytes(data[i:i + n], 'big')
    i += n
    return length, i


def ber_tlv_length(data, offset=0):
    """Calculate total length of a BER TLV structure"""
    i = offset
    constructed, i = _ber_read_tag(data, i)
    length, i = _ber_read_len(data, i)
    if length is not None:
        total = (i - offset) + length
        if offset + total > len(data):
            raise ValueError('Value extends beyond end of data')
        return total
    # indefinite constructed: scan until matching EOC (00 00)
    if not constructed:
        raise ValueError('Indefinite length used on primitive')
    depth = 0
    j = i
    while True:
        if j + 2 <= len(data) and data[j] == 0x00 and data[j + 1] == 0x00:
            if depth == 0:
                return (j + 2) - offset
            else:
                depth -= 1
                j += 2
                continue
        # parse next child TLV
        c, j2 = _ber_read_tag(data, j)
        l, j3 = _ber_read_len(data, j2)
        if l is None:
            if not c:
                raise ValueError('Indefinite primitive encountered')
            depth += 1
            j = j3
        else:
            if j3 + l > len(data):
                raise ValueError('Child value extends beyond end of data')
            j = j3 + l


def _is_printable_ascii(b: bytes) -> bool:
    """Check if bytes are printable ASCII"""
    return all(32 <= c <= 126 for c in b)


def _decode_ts9(b: bytes) -> Optional[str]:
    """
    Decode 9-byte TimeStamp (OCTET STRING (SIZE(9))) to 'YYYYMMDDhhmmss+/-ZZZZ'.
    
    Heuristics used:
    - First 6 bytes are BCD digits for YY MM DD hh mm ss
    - Next 2 bytes encode timezone
    - 9th byte ignored
    """
    if not isinstance(b, (bytes, bytearray)) or len(b) != 9:
        return None

    tb = bytes(b)

    def _is_bcd_byte(x: int) -> bool:
        return ((x >> 4) & 0xF) <= 9 and (x & 0xF) <= 9

    def _bcd_str(x: int) -> str:
        return f"{(x >> 4) & 0xF}{x & 0xF}"

    def _decode_time(order_swapped: bool):
        digits = []
        for by in tb[:6]:
            if not _is_bcd_byte(by):
                return None
            hi, lo = (by >> 4) & 0xF, by & 0xF
            if order_swapped:
                digits.extend([lo, hi])
            else:
                digits.extend([hi, lo])
        yy = int(f"{digits[0]}{digits[1]}")
        mo = int(f"{digits[2]}{digits[3]}")
        dd = int(f"{digits[4]}{digits[5]}")
        HH = int(f"{digits[6]}{digits[7]}")
        MM = int(f"{digits[8]}{digits[9]}")
        SS = int(f"{digits[10]}{digits[11]}")
        if not (1 <= mo <= 12 and 1 <= dd <= 31 and 0 <= HH <= 23 and 0 <= MM <= 59 and 0 <= SS <= 59):
            return None
        return yy, mo, dd, HH, MM, SS

    # Try normal BCD order first, then swapped per byte
    comps = _decode_time(False) or _decode_time(True)
    if comps is None:
        return None
    yy, mo, dd, HH, MM, SS = comps

    # Timezone decoding
    tz1, tz2 = tb[6], tb[7]
    sign = '+'
    tz = '0000'
    if tz1 in (0x2B, 0x2D):  # '+' or '-'
        sign = '+' if tz1 == 0x2B else '-'
        if _is_bcd_byte(tz2):
            tz = f"{_bcd_str(tz2)}00"  # hours only
        else:
            tz = '0000'
    elif _is_bcd_byte(tz1) and _is_bcd_byte(tz2):
        tz = _bcd_str(tz1) + _bcd_str(tz2)
    elif _is_bcd_byte(tz2):
        tz = _bcd_str(tz2) + '00'

    return f"20{yy:02d}{mo:02d}{dd:02d}{HH:02d}{MM:02d}{SS:02d}{sign}{tz}"


def _bytes_smart(
    obj: Any,
    decode_ts9: bool = True,
    _context_key: Optional[str] = None,
) -> Any:
    """
    Smart conversion of bytes to strings:
    - Printable ASCII -> ASCII string
    - 9-byte timestamps -> decoded timestamp string (if decode_ts9=True)
    - Otherwise -> hex string
    """
    if isinstance(obj, (bytes, bytearray)):
        b = bytes(obj)
        if _is_printable_ascii(b):
            try:
                return b.decode('ascii')
            except Exception:
                return b.hex()
        if decode_ts9 and len(b) == 9:
            ts = _decode_ts9(b)
            if ts is not None:
                # For specific fields like timeOfFirstUsage/LastUsage, return a human-friendly
                # 'YYYY-MM-DD HH:MM:SS+ZZZZ' format while keeping the compact format for others
                if _context_key in ("timeOfFirstUsage", "timeOfLastUsage"):
                    # ts is 'YYYYMMDDhhmmss+ZZZZ' or 'YYYYMMDDhhmmss-ZZZZ'
                    dt_part, tz_part = ts[:14], ts[14:]
                    year = dt_part[0:4]
                    month = dt_part[4:6]
                    day = dt_part[6:8]
                    hour = dt_part[8:10]
                    minute = dt_part[10:12]
                    second = dt_part[12:14]
                    return f"{year}-{month}-{day} {hour}:{minute}:{second}{tz_part}"
                return ts
        return b.hex()
    if isinstance(obj, dict):
        return {k: _bytes_smart(v, decode_ts9=decode_ts9, _context_key=k) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_bytes_smart(x, decode_ts9=decode_ts9, _context_key=_context_key) for x in obj]
    return obj


def decode_pgw_sgw_file(
    input_path: str,
    asn_path: str,
    output_path: Optional[str] = None,
    decode_ts9: bool = True
) -> int:
    """
    Decode a PGW_SGW BER file to JSONL format.
    
    Args:
        input_path: Path to input BER file (can be .gz)
        asn_path: Path to ASN.1 specification file
        output_path: Optional path to output JSONL file (if None, returns record count only)
        decode_ts9: Whether to decode 9-byte timestamps
        
    Returns:
        Number of records decoded
        
    Raises:
        ImportError: If asn1tools is not installed
        Exception: If decoding fails
    """
    try:
        import asn1tools
    except ImportError:
        raise ImportError('asn1tools is not installed. Install with: pip install asn1tools')
    
    # Read input file with gzip magic detection (handles files without .gz extension)
    with open(input_path, 'rb') as f:
        raw = f.read()
    if len(raw) >= 2 and raw[0] == 0x1F and raw[1] == 0x8B:
        try:
            inp = gzip.decompress(raw)
            logging.info("Detected gzip-compressed input; decompressed in memory")
        except Exception as e:
            logging.error(f"Failed to decompress gzip input: {e}")
            raise
    else:
        inp = raw
    
    # Compile ASN.1 spec (compile all .asn files in the same directory for cross-module IMPORTS)
    asn_dir = os.path.dirname(os.path.abspath(asn_path))
    asn_files = [os.path.join(asn_dir, f) for f in os.listdir(asn_dir) if f.lower().endswith('.asn')]
    if not asn_files:
        asn_files = [asn_path]
    
    logging.info(f"Compiling ASN.1 spec files: {', '.join(os.path.basename(p) for p in asn_files)}")
    spec = asn1tools.compile_files(asn_files, 'ber')
    
    # Determine type to decode (use first type in spec)
    asn_type = next(iter(spec.types), None) if hasattr(spec, 'types') else None
    if asn_type is None:
        raise ValueError('Could not determine ASN.1 type from spec')
    
    logging.info(f"Decoding as type: {asn_type}")
    
    # Decode records
    writer = None
    record_count = 0
    try:
        if output_path:
            writer = open(output_path, 'w', encoding='utf-8')
        
        pos = 0
        total = len(inp)
        while pos < total:
            try:
                tlv_len = ber_tlv_length(inp, pos)
            except Exception as e:
                logging.error(f"Invalid BER at offset {pos}: {e}")
                raise
            
            chunk = inp[pos:pos + tlv_len]
            try:
                decoded = spec.decode(asn_type, chunk)
            except Exception as e:
                logging.error(f"Decode failed at offset {pos}: {e}")
                raise
            
            # Convert bytes to smart strings
            obj = _bytes_smart(decoded, decode_ts9=decode_ts9)
            line = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
            
            if writer:
                writer.write(line + '\n')
            
            record_count += 1
            pos += tlv_len
            
            # Log progress every 10000 records
            if record_count % 10000 == 0:
                logging.info(f"Decoded {record_count} records...")
    
    finally:
        if writer:
            writer.close()
    
    logging.info(f"Decoded {record_count} records total")
    return record_count
