from __future__ import annotations
from typing import Dict, Any
import os
import xml.etree.ElementTree as ET
from functions.processing_logic.ntas.common_utils import (
    ascii_strip,
    tbcd_to_str,
    time_try_decode7,
    u16,
    u8,
)
from functions.processing_logic.ntas.inspect_utils import extract_ascii_spans

_COMPACT: bool = True

def set_compact(v: bool) -> None:
    global _COMPACT
    _COMPACT = bool(v)


def _common_header(frame: bytes, end: str) -> Dict[str, Any]:
    n = len(frame)
    g = lambda off, ln: frame[off:off+ln] if off + ln <= n else b''
    obj: Dict[str, Any] = {}
    obj['record_length'] = u16(g(0, 2), end)
    obj['record_type'] = u8(g(2, 1))
    obj['record_number_hex'] = g(3, 4).hex()
    try:
        obj['record_number'] = int.from_bytes(g(3, 4), 'big' if end == 'be' else 'little')
    except Exception:
        pass
    obj['record_status'] = u8(g(7, 1))
    obj['check_sum_hex'] = g(8, 2).hex()
    obj['call_reference_hex'] = g(10, 5).hex()
    obj['check_sum'] = obj['check_sum_hex']
    obj['call_reference'] = obj['call_reference_hex']
    obj['exchange_id'] = ascii_strip(g(15, 10))
    return obj


def _payload(frame: bytes, end: str) -> bytes:
    n = len(frame)
    # After 25-byte CDR header: static/dynamic payload
    plen = u16(frame[0:2], end) if n >= 2 else 0
    start = 25
    stop = min(n, plen)
    return frame[start:stop] if stop > start else b''


def parse_supplementary_record(frame: bytes, end: str) -> Dict[str, Any]:
    obj = _common_header(frame, end)
    payload = _payload(frame, end)
    n = len(payload)
    g = lambda off, ln: payload[off:off+ln] if off + ln <= n else b''
    def _snake(name: str) -> str:
        return name.lower().replace('-', '_').strip()
    def _decode_bcd_digits(b: bytes) -> str:
        out = []
        for x in b:
            hi = (x >> 4) & 0x0F
            lo = x & 0x0F
            for n2 in (hi, lo):
                if 0 <= n2 <= 9:
                    out.append(str(n2))
        return ''.join(out)
    def _project_root() -> str:
        return os.path.normpath(
            os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
        )
    _SUPS_SCHEMA: Dict[str, Any] = {}
    def _load_sups_schema() -> None:
        nonlocal _SUPS_SCHEMA
        if _SUPS_SCHEMA:
            return
        base = _project_root()
        candidates = [
            os.path.join(base, 'doc', 'Last', 'cdr-config-KUT.xml'),
            os.path.join(base, 'doc', 'Last', 'cdr-config-TBS.xml'),
        ]
        path = None
        for p in candidates:
            if os.path.isfile(p):
                path = p
                break
        if not path:
            _SUPS_SCHEMA = {}
            return
        try:
            ns = {'tas': 'http://nokia.com/nokia-tas', 'dd': 'http://nokia.com/nokia-tas/ddfi00'}
            tree = ET.parse(path)
            root = tree.getroot()
            cfiles = root.findall('.//dd:charging-format-file', ns)
            target = None
            for cf in cfiles:
                nm = cf.find('dd:name', ns)
                if nm is not None and (nm.text or '').strip() == 'cdr-content-static-default':
                    target = cf
                    break
            if target is None and cfiles:
                target = cfiles[0]
            if target is None:
                _SUPS_SCHEMA = {}
                return
            block = target.find('dd:supplementary-service-cdr', ns)
            if block is None:
                _SUPS_SCHEMA = {}
                return
            items = []
            for fld in block.findall('dd:cdr-field', ns):
                name_el = fld.find('dd:field-name', ns)
                len_el = fld.find('dd:length', ns)
                if name_el is None or len_el is None:
                    continue
                nm = (name_el.text or '').strip()
                try:
                    ln = int((len_el.text or '0').strip())
                except Exception:
                    ln = 0
                if ln <= 0:
                    continue
                items.append({'name': nm, 'length': ln})
            _SUPS_SCHEMA = {'fields': items}
        except Exception:
            _SUPS_SCHEMA = {}
    def _parse_static_sups(segment: bytes) -> tuple[Dict[str, Any], int]:
        out: Dict[str, Any] = {}
        _load_sups_schema()
        fields = (_SUPS_SCHEMA.get('fields') or [])
        if not fields:
            return out, 0
        off = 0
        def take(n2: int) -> bytes:
            nonlocal off
            if off + n2 > len(segment):
                return b''
            b2 = segment[off:off+n2]
            off += n2
            return b2
        for f in fields:
            ln = int(f.get('length', 0))
            if ln <= 0:
                continue
            if off + ln > len(segment):
                break
            name = str(f.get('name') or '')
            raw = take(ln)
            key = _snake(name)
            if name in ('call-reference-time','charging-time') and len(raw) == 7:
                ts = time_try_decode7(raw)
                if ts:
                    out[key] = ts
                else:
                    out[key + '_hex'] = raw.hex()
                continue
            if any(x in name.lower() for x in ['imsi','imei','imeisv']) and ln in (8, 16):
                out[key] = tbcd_to_str(raw)
                continue
            if name.endswith('-number') and ln in (16,):
                out[key] = tbcd_to_str(raw)
                continue
            if name == 'camel-exchange-id' and ln == 9:
                out[key] = _decode_bcd_digits(raw)
                continue
            if name in ('camel-call-reference','leg-call-reference') and ln in (8, 5):
                out[key] = raw.hex()
                continue
            if ln in (1, 2, 4):
                try:
                    out[key] = int.from_bytes(raw, 'big')
                except Exception:
                    out[key + '_hex'] = raw.hex()
            else:
                txt = ascii_strip(raw)
                out[key] = {'hex': raw.hex(), 'text': txt or None}
        return out, off
    static_len = 0
    try:
        static_decoded, static_len = _parse_static_sups(payload)
        for k, v in static_decoded.items():
            obj[k] = v
    except Exception:
        static_len = 0
    try:
        si = None
        for i in range(0, max(0, n - 8) + 1):
            b = g(i, 8)
            if not b or all(x == 0xFF for x in b):
                continue
            s = tbcd_to_str(b)
            if 14 <= len(s) <= 16 and s.startswith('282'):
                si = s
                break
        if si:
            obj['served_imsi'] = si
    except Exception:
        pass
    try:
        i = 0
        while i + 16 <= n:
            a = payload[i:i+8]
            b2 = payload[i+8:i+16]
            if a == b2:
                d = tbcd_to_str(a)
                if 14 <= len(d) <= 16:
                    obj['served_imei'] = d
                    obj['served_imeisv'] = d
                    break
            i += 1
    except Exception:
        pass
    try:
        for i in range(0, max(0, n - 18) + 1):
            npi = u8(g(i, 1)); ton = u8(g(i+1, 1))
            if npi <= 255 and ton <= 255:
                b = g(i+2, 16)
                if not b:
                    continue
                s = tbcd_to_str(b)
                if s and len(s) >= 7 and s[0].isdigit():
                    obj['served_number_npi'] = npi
                    obj['served_number_ton'] = ton
                    obj['served_number'] = s
                    break
    except Exception:
        pass
    try:
        sig = b"\x28\x2F"
        idx = payload.find(sig)
        if idx >= 9 and idx + 4 <= n:
            ci_b = payload[idx-9:idx-5]
            ci_ext_b = payload[idx-5:idx-3]
            lac_b = payload[idx-3:idx-1]
            lt_b = payload[idx-1:idx]
            mcc_b = payload[idx:idx+2]
            mnc_b = payload[idx+2:idx+4]
            if len(ci_b)==4 and len(ci_ext_b)==2 and len(lac_b)==2 and len(lt_b)==1 and len(mcc_b)==2 and len(mnc_b)==2:
                obj['served_subs_ci'] = int.from_bytes(ci_b, 'big' if end=='be' else 'little')
                obj['served_subs_ci_ext'] = int.from_bytes(ci_ext_b, 'big' if end=='be' else 'little')
                obj['served_subs_lac'] = int.from_bytes(lac_b, 'big' if end=='be' else 'little')
                obj['served_subs_location_type'] = lt_b[0]
                obj['served_subs_mcc'] = int.from_bytes(mcc_b, 'big' if end=='be' else 'little')
                obj['served_subs_mnc'] = int.from_bytes(mnc_b, 'big' if end=='be' else 'little')
    except Exception:
        pass
    try:
        times = []
        for i in range(0, max(0, n - 7) + 1):
            t = g(i, 7)
            ts = time_try_decode7(t)
            if ts:
                times.append((i, ts))
        if times:
            obj['call_reference_time'] = times[0][1]
        if len(times) >= 2:
            obj['charging_time'] = times[1][1]
            pre = times[1][0] - 1
            if pre >= 0:
                obj['charging_time_ten_ms'] = u8(g(pre, 1))
    except Exception:
        pass
    try:
        for i in range(0, max(0, n - 20) + 1):
            if all(x == 0xFF for x in payload[i:i+16]):
                obj['location_number'] = payload[i:i+16].hex()
                obj['location_number_npi'] = u8(g(i+16, 1))
                obj['location_number_ton'] = u8(g(i+17, 1))
                break
    except Exception:
        pass
    dyn = _try_parse_dynamic_ntas(payload[static_len:]) if static_len < n else {}
    if dyn:
        try:
            if 'offset' in dyn:
                dyn['offset'] = int(dyn.get('offset', 0)) + static_len
        except Exception:
            pass
        obj['dynamic_container'] = dyn
    if not _COMPACT:
        obj['ascii_spans'] = extract_ascii_spans(payload, min_len=6, max_items=40)
        obj['payload_hex'] = payload.hex()
    return obj


def _try_parse_dynamic_ntas(payload: bytes) -> Dict[str, Any]:
    n = len(payload)
    for start in range(0, max(0, n - 8) + 1):
        # Path A: with explicit nBrOfRecords byte
        nrec = payload[start]
        if nrec in (1, 2):
            pos = start + 1
            if pos + 5 > n:
                # fall through to try Path B
                pass
            else:
                h1 = payload[pos:pos+5]
                len1 = int.from_bytes(h1[0:2], 'little')
                pos += 5
                if pos + len1 <= n:
                    seg1 = payload[pos:pos+len1]
                    pos += len1
                    as_block: Dict[str, Any] = {'cdr_header': {'length_le': len1, 'octet3_hex': h1[2:3].hex(), 'octet4_hex': h1[3:4].hex(), 'octet5_hex': h1[4:5].hex()}}
                    if not _COMPACT:
                        as_block['asn1_hex'] = seg1.hex()
                    out: Dict[str, Any] = {'offset': start, 'nBrOfRecords': nrec, 'as': as_block}
                    if nrec == 2:
                        if pos + 5 > n:
                            # invalid second header
                            out = None  # type: ignore
                        else:
                            h2 = payload[pos:pos+5]
                            len2 = int.from_bytes(h2[0:2], 'little')
                            pos += 5
                            if pos + len2 <= n:
                                seg2 = payload[pos:pos+len2]
                                pos += len2
                                mmtel_block: Dict[str, Any] = {'cdr_header': {'length_le': len2, 'octet3_hex': h2[2:3].hex(), 'octet4_hex': h2[3:4].hex(), 'octet5_hex': h2[4:5].hex()}}
                                if not _COMPACT:
                                    mmtel_block['asn1_hex'] = seg2.hex()
                                out['mmtel'] = mmtel_block  # type: ignore
                            else:
                                out = None  # type: ignore
                    if out:
                        # Accept perfect fit or trailing fillers (0xFF/0x00)
                        if pos == n:
                            return out
                        rem = payload[pos:n]
                        if rem and all(x in (0xFF, 0x00) for x in rem):
                            out['trailing_filler_len'] = len(rem)
                            return out
                        # Relaxed acceptance for embedded dynamic (e.g., USSD)
                        if len1 >= 64:
                            out['loose_fit'] = True
                            out['remaining_len'] = len(rem)
                            return out
        # Path B: no explicit nBrOfRecords; parse 1-2 segments from start
        pos2 = start
        if pos2 + 5 > n:
            continue
        h1b = payload[pos2:pos2+5]
        len1b = int.from_bytes(h1b[0:2], 'little')
        pos2 += 5
        if pos2 + len1b > n:
            continue
        seg1b = payload[pos2:pos2+len1b]
        pos2 += len1b
        as_block2: Dict[str, Any] = {'cdr_header': {'length_le': len1b, 'octet3_hex': h1b[2:3].hex(), 'octet4_hex': h1b[3:4].hex(), 'octet5_hex': h1b[4:5].hex()}}
        if not _COMPACT:
            as_block2['asn1_hex'] = seg1b.hex()
        out2: Dict[str, Any] = {'offset': start, 'nBrOfRecords': 1, 'as': as_block2}
        # Try optional second
        if pos2 + 5 <= n:
            h2b = payload[pos2:pos2+5]
            len2b = int.from_bytes(h2b[0:2], 'little')
            if pos2 + 5 + len2b <= n:
                pos2 += 5
                seg2b = payload[pos2:pos2+len2b]
                pos2 += len2b
                out2['nBrOfRecords'] = 2
                mmtel_block2: Dict[str, Any] = {'cdr_header': {'length_le': len2b, 'octet3_hex': h2b[2:3].hex(), 'octet4_hex': h2b[3:4].hex(), 'octet5_hex': h2b[4:5].hex()}}
                if not _COMPACT:
                    mmtel_block2['asn1_hex'] = seg2b.hex()
                out2['mmtel'] = mmtel_block2
        if pos2 == n:
            return out2
        rem2 = payload[pos2:n]
        if rem2 and all(x in (0xFF, 0x00) for x in rem2):
            out2['trailing_filler_len'] = len(rem2)
            return out2
        # Relaxed acceptance for embedded dynamic
        if len1b >= 64:
            out2['loose_fit'] = True
            out2['remaining_len'] = len(rem2)
            return out2
    return {}


def parse_ussd_record(frame: bytes, end: str) -> Dict[str, Any]:
    obj = _common_header(frame, end)
    payload = _payload(frame, end)
    n = len(payload)
    g = lambda off, ln: payload[off:off+ln] if off + ln <= n else b''
    def _u32(b: bytes) -> int:
        return int.from_bytes(b, 'big' if end == 'be' else 'little')
    # Static schema-driven parsing (unstructured-supplementary-service-data-cdr)
    _USSD_SCHEMA: Dict[str, Any] = {}
    def _project_root() -> str:
        return os.path.normpath(
            os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
        )
    def _snake(name: str) -> str:
        return name.lower().replace('-', '_').strip()
    def _load_ussd_schema() -> None:
        nonlocal _USSD_SCHEMA
        if _USSD_SCHEMA:
            return
        base = _project_root()
        candidates = [
            os.path.join(base, 'doc', 'Last', 'cdr-config-KUT.xml'),
            os.path.join(base, 'doc', 'Last', 'cdr-config-TBS.xml'),
        ]
        path = None
        for p in candidates:
            if os.path.isfile(p):
                path = p
                break
        if not path:
            _USSD_SCHEMA = {}
            return
        try:
            ns = {'tas': 'http://nokia.com/nokia-tas', 'dd': 'http://nokia.com/nokia-tas/ddfi00'}
            tree = ET.parse(path)
            root = tree.getroot()
            cfiles = root.findall('.//dd:charging-format-file', ns)
            target = None
            for cf in cfiles:
                nm = cf.find('dd:name', ns)
                if nm is not None and (nm.text or '').strip() == 'cdr-content-static-default':
                    target = cf
                    break
            if target is None and cfiles:
                target = cfiles[0]
            if target is None:
                _USSD_SCHEMA = {}
                return
            block = target.find('dd:unstructured-supplementary-service-data-cdr', ns)
            if block is None:
                _USSD_SCHEMA = {}
                return
            items = []
            for fld in block.findall('dd:cdr-field', ns):
                name_el = fld.find('dd:field-name', ns)
                len_el = fld.find('dd:length', ns)
                if name_el is None or len_el is None:
                    continue
                nm = (name_el.text or '').strip()
                try:
                    ln = int((len_el.text or '0').strip())
                except Exception:
                    ln = 0
                if ln <= 0:
                    continue
                items.append({'name': nm, 'length': ln})
            _USSD_SCHEMA = {'fields': items}
        except Exception:
            _USSD_SCHEMA = {}
    def _parse_static_ussd(segment: bytes) -> tuple[Dict[str, Any], int]:
        out: Dict[str, Any] = {}
        _load_ussd_schema()
        fields = (_USSD_SCHEMA.get('fields') or [])
        if not fields:
            return out, 0
        off = 0
        def take(n2: int) -> bytes:
            nonlocal off
            if off + n2 > len(segment):
                return b''
            b2 = segment[off:off+n2]
            off += n2
            return b2
        for f in fields:
            ln = int(f.get('length', 0))
            if ln <= 0:
                continue
            if off + ln > len(segment):
                break
            name = str(f.get('name') or '')
            raw = take(ln)
            key = _snake(name)
            if name in ('start-time','end-time') and len(raw) == 7:
                ts = time_try_decode7(raw)
                if ts:
                    out[key] = ts
                else:
                    out[key + '_hex'] = raw.hex()
                continue
            if any(x in name.lower() for x in ['imsi','imei','imeisv']) and ln in (8, 16):
                out[key] = tbcd_to_str(raw)
                continue
            if name.endswith('number') and ln in (16,):
                out[key] = tbcd_to_str(raw)
                continue
            if name in ('virtual-msc-id',) and ln in (16,):
                out[key] = tbcd_to_str(raw)
                continue
            if name in ('served-subs-ci', 'virtual-spc') and ln in (4,):
                out[key] = int.from_bytes(raw, 'big' if end=='be' else 'little')
                continue
            if name in ('served-subs-lac','served-subs-mcc','served-subs-mnc') and ln in (2,):
                out[key] = int.from_bytes(raw, 'big' if end=='be' else 'little')
                continue
            if ln in (1, 2, 4):
                try:
                    out[key] = int.from_bytes(raw, 'big')
                except Exception:
                    out[key + '_hex'] = raw.hex()
            else:
                txt = ascii_strip(raw)
                out[key] = {'hex': raw.hex(), 'text': txt or None}
        return out, off
    static_len = 0
    try:
        static_decoded, static_len = _parse_static_ussd(payload)
        if static_decoded:
            for k, v in static_decoded.items():
                obj[k] = v
    except Exception:
        static_len = 0
    if n >= 1:
        obj['action'] = u8(g(0, 1))
    if n >= 5:
        obj['cause_for_termination'] = _u32(g(1, 4))
    if n >= 6:
        v = u8(g(5, 1))
        obj['start_time_ten_ms'] = v
        obj['start_time_ten_ms_seconds'] = round(v / 100.0, 3)
        obj['charging_start_time_ten_ms'] = v
    if n >= 13:
        t = g(6, 7)
        obj['start_time'] = time_try_decode7(t)
    if n >= 14:
        v = u8(g(13, 1))
        obj['end_time_ten_ms'] = v
        obj['end_time_ten_ms_seconds'] = round(v / 100.0, 3)
        obj['charging_end_time_ten_ms'] = v
    if n >= 21:
        t2 = g(14, 7)
        obj['end_time'] = time_try_decode7(t2)
    if n >= 23:
        obj['data_coding_scheme'] = u8(g(21, 1))
        obj['initiator'] = u8(g(22, 1))
    
    try:
        allowed = set(b"*#0123456789")
        best_txt = ''
        best_len = 0
        for i in range(n):
            b0 = payload[i:i+1]
            if not b0:
                break
            if b0[0] in allowed:
                j = i
                while j < n and payload[j] in allowed:
                    j += 1
                txt = payload[i:j].decode('ascii', errors='ignore')
                if '*' in txt and any(c.isdigit() for c in txt) and len(txt) <= 32:
                    if len(txt) > best_len:
                        best_len = len(txt)
                        best_txt = txt
        if best_txt:
            obj['ussd_string'] = best_txt
    except Exception:
        pass
    try:
        si = None
        for i in range(0, max(0, n - 8) + 1):
            b = g(i, 8)
            if not b or all(x == 0xFF for x in b):
                continue
            s = tbcd_to_str(b)
            if 14 <= len(s) <= 16 and s.startswith('282'):
                si = s
                break
        if si:
            obj['served_imsi'] = si
    except Exception:
        pass
    try:
        i = 0
        while i + 16 <= n:
            a = payload[i:i+8]
            b = payload[i+8:i+16]
            if a == b:
                d = tbcd_to_str(a)
                if 14 <= len(d) <= 16:
                    obj['served_imei'] = d
                    obj['served_imeisv'] = d
                    break
            i += 1
    except Exception:
        pass
    try:
        found = False
        for i in range(0, max(0, n - 18) + 1):
            npi = u8(g(i, 1)); ton = u8(g(i+1, 1))
            if npi <= 10 and ton <= 10:
                b = g(i+2, 16)
                if not b:
                    continue
                s = tbcd_to_str(b)
                if s and s[0].isdigit() and len(s) >= 7 and (s.startswith('995') or s.startswith('+995') or s.startswith('55') or s.startswith('57')):
                    obj['served_number_npi'] = npi
                    obj['served_number_ton'] = ton
                    obj['served_number'] = s
                    found = True
                    break
        if not found:
            pass
    except Exception:
        pass
    try:
        for i in range(0, max(0, n - 16) + 1):
            npi = u8(g(i, 1)); ton = u8(g(i+1, 1))
            if npi <= 10 and ton <= 10:
                b = g(i+2, 10)
                if not b:
                    continue
                s = tbcd_to_str(b)
                if s and len(s) >= 5:
                    obj['virtual_msc_id_npi'] = npi
                    obj['virtual_msc_id_ton'] = ton
                    obj['virtual_msc_id'] = s
                    j = i + 2 + 10
                    while j < n and payload[j] == 0xFF:
                        j += 1
                    spc = payload[j:j+4]
                    if len(spc) == 4:
                        obj['virtual_spc'] = int.from_bytes(spc, 'big' if end=='be' else 'little')
                    break
    except Exception:
        pass
    try:
        for i in range(0, max(0, n - 20) + 1):
            if all(x == 0xFF for x in payload[i:i+16]):
                npi = u8(g(i+16, 1)); ton = u8(g(i+17, 1))
                obj['location_number'] = payload[i:i+16].hex()
                obj['location_number_npi'] = npi
                obj['location_number_ton'] = ton
                obj['number_of_transactions'] = u8(g(i+18, 1))
                obj['radio_network_type'] = u8(g(i+19, 1))
                break
    except Exception:
        pass
    try:
        svc = None
        svc_end = -1
        for i in range(n):
            if payload[i] == 0x2A:
                j = i + 1
                ff = 0
                while j < n and payload[j] == 0xFF:
                    ff += 1
                    j += 1
                if ff >= 4:
                    svc = '*'
                    svc_end = j
                    break
        if svc:
            obj['service_code'] = svc
            if 0 <= svc_end < n:
                obj['t_ads_identifier'] = u8(payload[svc_end:svc_end+1])
    except Exception:
        pass
    try:
        sig = b"\x28\x2F"
        idx = payload.find(sig)
        if idx >= 9 and idx + 4 <= n:
            ci_b = payload[idx-9:idx-5]
            ci_ext_b = payload[idx-5:idx-3]
            lac_b = payload[idx-3:idx-1]
            lt_b = payload[idx-1:idx]
            mcc_b = payload[idx:idx+2]
            mnc_b = payload[idx+2:idx+4]
            if len(ci_b)==4 and len(ci_ext_b)==2 and len(lac_b)==2 and len(lt_b)==1 and len(mcc_b)==2 and len(mnc_b)==2:
                obj['served_subs_ci'] = int.from_bytes(ci_b, 'big' if end=='be' else 'little')
                obj['served_subs_ci_ext'] = int.from_bytes(ci_ext_b, 'big' if end=='be' else 'little')
                obj['served_subs_lac'] = int.from_bytes(lac_b, 'big' if end=='be' else 'little')
                obj['served_subs_location_type'] = lt_b[0]
                obj['served_subs_mcc'] = int.from_bytes(mcc_b, 'big' if end=='be' else 'little')
                obj['served_subs_mnc'] = int.from_bytes(mnc_b, 'big' if end=='be' else 'little')
    except Exception:
        pass
    dyn = _try_parse_dynamic_ntas(payload[static_len:]) if static_len < n else {}
    if dyn:
        try:
            if 'offset' in dyn:
                dyn['offset'] = int(dyn.get('offset', 0)) + static_len
        except Exception:
            pass
        obj['dynamic_container'] = dyn
    # USSD typically carries readable text; expose longer spans (debug only)
    if not _COMPACT:
        obj['ascii_spans'] = extract_ascii_spans(payload, min_len=5, max_items=60)
        obj['payload_hex'] = payload.hex()
    return obj
