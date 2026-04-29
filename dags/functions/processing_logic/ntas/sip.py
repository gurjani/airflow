from __future__ import annotations
from typing import Dict, Any, List
from functions.processing_logic.ntas.asn1_utils import (
    TLVStream as AsnStream,
    parse_tlv as asn1_parse_tlv,
)
from functions.processing_logic.ntas.common_utils import ascii_strip, u16, u8
from functions.processing_logic.ntas.inspect_utils import extract_ascii_spans
import os
import xml.etree.ElementTree as ET


def _decode_asn1_list(b: bytes) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    try:
        s = AsnStream(b)
        while s.remaining() > 0:
            node = asn1_parse_tlv(s)
            out.append(node)
    except Exception:
        # Best-effort: return empty if parsing fails
        return out
    return out


def _bytes_from_hex(h: str) -> bytes:
    try:
        return bytes.fromhex(h)
    except Exception:
        return b""


def _collect_text(node: Dict[str, Any]) -> str:
    # Gather text from primitive universal string-like nodes in subtree
    txt_parts: List[str] = []
    def walk(n: Dict[str, Any]):
        cls = n.get('class')
        cons = n.get('constructed')
        tag = int(n.get('tag', -1))
        if cls == 'universal' and not cons and isinstance(n.get('value_hex'), str):
            raw = _bytes_from_hex(n['value_hex'])
            try:
                txt_parts.append(raw.decode('utf-8', errors='ignore'))
            except Exception:
                txt_parts.append(raw.decode('latin-1', errors='ignore'))
        for c in n.get('children', []) or []:
            walk(c)
    walk(node)
    return ''.join([t for t in txt_parts if t])


def _as_text(node: Dict[str, Any]) -> str | None:
    # Prefer direct primitive payload if present; else traverse universals
    v = node.get('value_hex')
    if isinstance(v, str):
        try:
            return _bytes_from_hex(v).decode('utf-8', errors='ignore')
        except Exception:
            try:
                return _bytes_from_hex(v).decode('latin-1', errors='ignore')
            except Exception:
                return None
    txt = _collect_text(node)
    return txt or None


def _find_context_nodes(nodes: List[Dict[str, Any]], tag: int) -> List[Dict[str, Any]]:
    res: List[Dict[str, Any]] = []
    def walk(n: Dict[str, Any]):
        if n.get('class') == 'context' and int(n.get('tag', -1)) == tag:
            res.append(n)
        for c in n.get('children', []) or []:
            walk(c)
    for n in nodes:
        walk(n)
    return res


def _decode_mstimezone(b: bytes) -> Dict[str, Any]:
    if len(b) < 2:
        return {'tz': None, 'dst': None}
    tz_raw = b[0]
    # 2's complement signed quarters of an hour
    tz_q = tz_raw - 256 if tz_raw & 0x80 else tz_raw
    hours = tz_q // 4
    minutes = (abs(tz_q) % 4) * 15
    sign = '+' if tz_q >= 0 else '-'
    dst = b[1]  # 0..3 as per spec
    # guard against implausible values
    if abs(hours) > 14 or minutes not in (0, 15, 30, 45):
        return {'tz': None, 'dst': dst}
    return {'tz': f"UTC{sign}{abs(hours):02d}:{minutes:02d}", 'dst': dst}

def _snake(name: str) -> str:
    return name.lower().replace('-', '_').strip()

_IP_VERSION_MAP = {
    0x00: 'IPv4',
    0x01: 'IPv6',
    0x02: 'IPv4 or IPv6',
    0xFF: 'Not defined',
}

def _decode_bcd_digits(b: bytes) -> str:
    out = []
    for x in b:
        hi = (x >> 4) & 0x0F
        lo = x & 0x0F
        for n in (hi, lo):
            if n <= 9:
                out.append(str(n))
            else:
                out.append('')
    return ''.join(out)

def _decode_calling_terminal_ip(b: bytes) -> Dict[str, Any]:
    if len(b) != 17:
        return {'hex': b.hex()}
    ver = b[0]
    addr = b[1:17]
    res: Dict[str, Any] = {'version': ver, 'version_label': _IP_VERSION_MAP.get(ver), 'hex': b.hex()}
    if ver == 0x00:
        v4 = addr[:4]
        res['ipv4'] = '.'.join(str(x) for x in v4)
    elif ver == 0x01:
        parts = [addr[i:i+2].hex() for i in range(0, 16, 2)]
        res['ipv6'] = ':'.join(parts)
    else:
        res['addr_hex'] = addr.hex()
    return res

def _bit_flags(value: int, mapping: Dict[int, str]) -> Dict[str, Any]:
    flags = []
    for bit, name in mapping.items():
        if value & (1 << (bit - 1)):
            flags.append(name)
    return {'value': value, 'flags': flags}

_CAMEL_MOD_FLAGS = {
    1: 'Calling category',
    2: 'Original called number',
    3: 'Additional CLI',
    4: 'Redirecting number',
    5: 'Redirection counter',
    6: 'Carrier information',
    7: 'Originating line information',
    8: 'Charge number',
    9: 'Forward conference',
    10: 'Call diversion',
    11: 'Calling party restriction',
    12: 'Backward conference',
    13: 'Connected number',
    14: 'Hold',
    15: 'Call wait',
    16: 'Explicit call transfer',
    17: 'Call completion',
    18: 'CUG interlock code',
    19: 'CUG outgoing access',
    20: 'Non-CUG call',
    21: 'Destination routing number',
    22: 'Calling Party Number',
}

_CAMEL_SMS_MOD_FLAGS = {
    1: 'Calling party number is modified',
    2: 'Called party number is modified',
    3: 'SMSC address is modified',
}

def _first_value_hex_under(node: Dict[str, Any]) -> str:
    if isinstance(node.get('value_hex'), str):
        return node['value_hex']
    for c in node.get('children', []) or []:
        h = _first_value_hex_under(c)
        if h:
            return h
    return ''


_BNC_TYPE_MAP = {
    0x00: 'No connection',
    0x10: 'IPv4',
    0x20: 'IPv6',
    0x40: 'Not active',
    0x80: 'Not registered',
    0xFF: 'Not defined',
}


_CALL_MEDIA_MAP = {
    0x00: 'Does not exist',
    0x01: 'Speech',
    0x02: 'Multimedia',
}


_STATIC_SCHEMA: Dict[int, List[Dict[str, Any]]] = {}

def _project_root() -> str:
    return os.path.normpath(
        os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
    )

def _load_static_schema() -> None:
    global _STATIC_SCHEMA
    if _STATIC_SCHEMA:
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
        _STATIC_SCHEMA = {}
        return
    try:
        ns = {
            'tas': 'http://nokia.com/nokia-tas',
            'dd': 'http://nokia.com/nokia-tas/ddfi00',
        }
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
            _STATIC_SCHEMA = {}
            return
        tag_rt = {
            'sip-originated-call-cdr': 0x30,
            'sip-terminated-call-cdr': 0x31,
            'sip-originated-message-cdr': 0x32,
        }
        schema: Dict[int, List[Dict[str, Any]]] = {}
        for tag, rt in tag_rt.items():
            block = target.find(f'dd:{tag}', ns)
            if block is None:
                continue
            items: List[Dict[str, Any]] = []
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
                conv_bcd = fld.find('dd:convert-to-binary-coded-decimal', ns)
                byte_filler_f = fld.find('dd:byte-filler-f', ns)
                items.append({
                    'name': nm,
                    'length': ln,
                    'convert_bcd': (conv_bcd is not None and (conv_bcd.text or '').strip().lower() == 'true'),
                    'byte_filler_f': (byte_filler_f is not None and (byte_filler_f.text or '').strip().lower() == 'true'),
                })
            if items:
                schema[rt] = items
        _STATIC_SCHEMA = schema
    except Exception:
        _STATIC_SCHEMA = {}

def _ensure_static_schema_loaded() -> None:
    if not _STATIC_SCHEMA:
        _load_static_schema()

_CALL_TYPE_MAP = {
    0x00: 'Incoming',
    0x01: 'Forwarded',
    0x02: 'Re-routed',
    0x03: 'Outgoing',
    0x04: 'Reserved',
    0x05: 'Ported-out',
    0x06: 'Follow-on',
    0x07: 'CDR generated by CAMEL/IN',
    0x10: 'Announcement machine',
    0x11: 'ISUP tunneled in SIP',
    0x12: 'VMSS roaming record',
    0x13: 'Reserved',
    0x14: 'Voice Call Continuity',
    0x15: 'Conference call',
    0x20: 'International A-subscriber',
}


_TAG_HINTS = {
    'bnc_connection_type': None,
    'in_bnc_connection_type': None,
    'out_bnc_connection_type': None,
    'call_hold_counter': None,
    'call_media': None,
    'call_reference': None,
    'call_reference_time': None,
    'call_type': None,
    'call_type_status': None,
    'call_wait_counter': None,
    'calling_terminal_ip': None,
    'camel_call_reference': None,
    'camel_exchange_id': None,
    'camel_modify_parameters': None,
    'camel_modification': None,
    'camel_sms_modification': None,
}


_COMPACT: bool = True

def set_compact(v: bool) -> None:
    global _COMPACT
    _COMPACT = bool(v)


def _ctx_byte(asn_nodes: List[Dict[str, Any]], tag: int) -> int | None:
    n = _first_direct_context(asn_nodes, 69, tag)
    if not n:
        return None
    h = _first_value_hex_under(n)
    if not h:
        return None
    try:
        b = _bytes_from_hex(h)
        if len(b) >= 1:
            return b[0]
    except Exception:
        return None
    return None


def _ctx_bytes(asn_nodes: List[Dict[str, Any]], tag: int) -> bytes:
    n = _first_direct_context(asn_nodes, 69, tag)
    if not n:
        return b''
    h = _first_value_hex_under(n)
    try:
        return _bytes_from_hex(h)
    except Exception:
        return b''


def _first_direct_context(nodes: List[Dict[str, Any]], parent_ctx_tag: int, child_ctx_tag: int) -> Dict[str, Any] | None:
    for n in nodes:
        if n.get('class') == 'context' and int(n.get('tag', -1)) == parent_ctx_tag:
            for c in n.get('children', []) or []:
                if c.get('class') == 'context' and int(c.get('tag', -1)) == child_ctx_tag:
                    return c
    return None


def _bcd(byte: int) -> int:
    return ((byte >> 4) & 0x0F) * 10 + (byte & 0x0F)


def _decode_tas_ts9(b: bytes) -> str | None:
    # Expect: YY MM DD HH MM SS SIGN TZh TZm (9 bytes)
    if len(b) != 9:
        return None
    try:
        yy = _bcd(b[0])
        mm = _bcd(b[1])
        dd = _bcd(b[2])
        hh = _bcd(b[3])
        mi = _bcd(b[4])
        ss = _bcd(b[5])
        sign = '+' if b[6] == 0x2b else '-' if b[6] == 0x2d else '+'
        tzh = _bcd(b[7]) if b[7] < 0x60 else b[7]
        tzm = _bcd(b[8]) if b[8] < 0x60 else b[8]
        year = 2000 + yy if yy <= 79 else 1900 + yy
        return f"{year:04d}-{mm:02d}-{dd:02d}T{hh:02d}:{mi:02d}:{ss:02d}{sign}{int(tzh):02d}:{int(tzm):02d}"
    except Exception:
        return None


def _decode_ts7(b: bytes) -> str | None:
    if len(b) != 7:
        return None
    try:
        ss = _bcd(b[0]); mm = _bcd(b[1]); hh = _bcd(b[2]); dd = _bcd(b[3]); mo = _bcd(b[4])
        year = _bcd(b[6]) * 100 + _bcd(b[5])
        return f"{year:04d}-{mo:02d}-{dd:02d}T{hh:02d}:{mm:02d}:{ss:02d}"
    except Exception:
        return None


_BASIC_SERVICE_CODE_MAP = {
    # Teleservice subset (partial per spec) and common codes we observe
    0x00: 'All teleservices',
    0x10: 'Audio services',
    0x11: 'Audio only',
    0x20: 'Message services / MSRP only',
    0x21: 'Terminating SIP MESSAGE/SMS',
    0x22: 'Originating SIP MESSAGE/SMS',
    0x60: 'FAX services',
    0x61: 'T38 - FAX only',
    0x70: 'Message and FAX services',
    0x80: 'Audio and FAX services',
    0x30: 'Spare',
    0x31: 'Spare',
}


def _summarize_asrecord(asn_nodes: List[Dict[str, Any]]) -> Dict[str, Any]:
    # Try to extract key fields using context tag numbers per spec
    summary: Dict[str, Any] = {}
    # direct children under [69] container
    method_node = _first_direct_context(asn_nodes, 69, 2)
    if method_node:
        summary['sip_method'] = _as_text(method_node)
    sess_node = _first_direct_context(asn_nodes, 69, 5)
    if sess_node:
        summary['session_id'] = _as_text(sess_node)
    sess_alt = _first_direct_context(asn_nodes, 69, 104)
    if sess_alt:
        summary['session_id_alt'] = _as_text(sess_alt)
    # Involved parties from [6] container: [1]=calling, [0]=called (observed)
    parties_node = _first_direct_context(asn_nodes, 69, 6)
    if parties_node:
        for c in parties_node.get('children', []) or []:
            if c.get('class') == 'context' and int(c.get('tag', -1)) in (0, 1):
                txt = _as_text(c)
                if txt:
                    if int(c['tag']) == 1:
                        summary['orig_party'] = txt
                    elif int(c['tag']) == 0:
                        summary['dest_party'] = txt
    # InvolvedParty (called/calling) [7], [41], [102]
    inv_txts: List[str] = []
    for t in (7, 41, 102):
        for n in _find_context_nodes(asn_nodes, t):
            tval = _collect_text(n)
            if tval:
                inv_txts.append(tval)
    if inv_txts:
        summary['involved_parties'] = inv_txts[:6]
    # Basic Service Code [23]
    bsc = _first_direct_context(asn_nodes, 69, 23)
    if bsc and isinstance(bsc.get('value_hex'), str):
        try:
            v = int(bsc['value_hex'], 16)
            summary['basic_service_code'] = {'hex': bsc['value_hex'], 'value': v, 'label': _BASIC_SERVICE_CODE_MAP.get(v)}
        except Exception:
            summary['basic_service_code'] = {'hex': bsc['value_hex']}
    # Optional: BNC types and CALL_MEDIA/CALL_TYPE/HOLD/REFERENCE/TIME via tag hints
    th = _TAG_HINTS
    t = th.get('bnc_connection_type')
    if isinstance(t, int):
        v = _ctx_byte(asn_nodes, t)
        if v is not None:
            summary['bnc_connection_type'] = {'value': v, 'label': _BNC_TYPE_MAP.get(v)}
    t = th.get('in_bnc_connection_type')
    if isinstance(t, int):
        v = _ctx_byte(asn_nodes, t)
        if v is not None:
            summary['in_bnc_connection_type'] = {'value': v, 'label': _BNC_TYPE_MAP.get(v)}
    t = th.get('out_bnc_connection_type')
    if isinstance(t, int):
        v = _ctx_byte(asn_nodes, t)
        if v is not None:
            summary['out_bnc_connection_type'] = {'value': v, 'label': _BNC_TYPE_MAP.get(v)}
    t = th.get('call_media')
    if isinstance(t, int):
        v = _ctx_byte(asn_nodes, t)
        if v is not None:
            summary['call_media'] = {'value': v, 'label': _CALL_MEDIA_MAP.get(v)}
    t = th.get('call_type')
    if isinstance(t, int):
        v = _ctx_byte(asn_nodes, t)
        if v is not None:
            summary['call_type'] = {'raw': v, 'sip_indicator': (v >> 7) & 1, 'value': (v & 0x7F), 'label': _CALL_TYPE_MAP.get(v & 0x7F)}
    t = th.get('call_hold_counter')
    if isinstance(t, int):
        v = _ctx_byte(asn_nodes, t)
        if v is not None:
            summary['call_hold_counter'] = v
    t = th.get('call_reference')
    if isinstance(t, int):
        b = _ctx_bytes(asn_nodes, t)
        if b:
            summary['call_reference_dyn_hex'] = b.hex()
    t = th.get('call_reference_time')
    if isinstance(t, int):
        b = _ctx_bytes(asn_nodes, t)
        if len(b) == 7:
            try:
                ss = _bcd(b[0]); mm = _bcd(b[1]); hh = _bcd(b[2]); dd = _bcd(b[3]); mo = _bcd(b[4]);
                year = _bcd(b[6]) * 100 + _bcd(b[5])
                summary['call_reference_time'] = f"{year:04d}-{mo:02d}-{dd:02d}T{hh:02d}:{mm:02d}:{ss:02d}"
            except Exception:
                summary['call_reference_time_hex'] = b.hex()
    t = th.get('call_type_status')
    if isinstance(t, int):
        b = _ctx_bytes(asn_nodes, t)
        if len(b) == 2:
            val = int.from_bytes(b, 'big')
            summary['call_type_status'] = {'value': val, 'hex': b.hex()}
    t = th.get('call_wait_counter')
    if isinstance(t, int):
        v = _ctx_byte(asn_nodes, t)
        if v is not None:
            summary['call_wait_counter'] = v
    t = th.get('calling_terminal_ip')
    if isinstance(t, int):
        b = _ctx_bytes(asn_nodes, t)
        if b:
            summary['calling_terminal_ip'] = _decode_calling_terminal_ip(b)
    t = th.get('camel_call_reference')
    if isinstance(t, int):
        b = _ctx_bytes(asn_nodes, t)
        if len(b) == 8:
            summary['camel_call_reference_hex'] = b.hex()
    t = th.get('camel_exchange_id')
    if isinstance(t, int):
        b = _ctx_bytes(asn_nodes, t)
        if len(b) == 9:
            digits = _decode_bcd_digits(b)
            summary['camel_exchange_id'] = {'digits': digits, 'hex': b.hex()}
    t = th.get('camel_modify_parameters')
    if isinstance(t, int):
        b = _ctx_bytes(asn_nodes, t)
        if len(b) == 14:
            words = [int.from_bytes(b[i:i+2], 'big') for i in range(0, 14, 2)]
            summary['camel_modify_parameters'] = {'hex': b.hex(), **{f'e{i+1}': words[i] for i in range(7)}}
    t = th.get('camel_modification')
    if isinstance(t, int):
        b = _ctx_bytes(asn_nodes, t)
        if len(b) == 4:
            val = int.from_bytes(b, 'big')
            summary['camel_modification'] = {**_bit_flags(val, _CAMEL_MOD_FLAGS), 'hex': b.hex()}
    t = th.get('camel_sms_modification')
    if isinstance(t, int):
        b = _ctx_bytes(asn_nodes, t)
        if len(b) == 2:
            val = int.from_bytes(b, 'big')
            summary['camel_sms_modification'] = {**_bit_flags(val, _CAMEL_SMS_MOD_FLAGS), 'hex': b.hex()}
    # NodeAddress [22]
    na_nodes = _find_context_nodes(asn_nodes, 22)
    if na_nodes:
        hx = _first_value_hex_under(na_nodes[0])
        try:
            bb = _bytes_from_hex(hx)
            if len(bb) == 4:
                summary['node_address'] = {'ipv4': '.'.join(str(x) for x in bb)}
            elif len(bb) == 16:
                parts = [bb[i:i+2].hex() for i in range(0,16,2)]
                summary['node_address'] = {'ipv6': ':'.join(parts)}
            else:
                summary['node_address_hex'] = hx
        except Exception:
            summary['node_address_hex'] = hx
    # SessionPriority [36]
    sp = _ctx_byte(asn_nodes, 36)
    if sp is not None:
        summary['session_priority'] = sp
    # Media-Components-List [21]
    mcl = _find_context_nodes(asn_nodes, 21)
    if mcl:
        def first_ctx(n: Dict[str, Any], tag: int) -> Dict[str, Any] | None:
            if n.get('class') == 'context' and int(n.get('tag', -1)) == tag:
                return n
            for c in n.get('children', []) or []:
                r = first_ctx(c, tag)
                if r:
                    return r
            return None
        n0 = first_ctx(mcl[0], 0)
        n1 = first_ctx(mcl[0], 1)
        def ts_of(nn: Dict[str, Any] | None) -> str | None:
            if not nn:
                return None
            hx = _first_value_hex_under(nn)
            b = _bytes_from_hex(hx) if hx else b''
            return _decode_tas_ts9(b)
        req_ts = ts_of(n0)
        rsp_ts = ts_of(n1)
        txt = _collect_text(mcl[0])
        sdp = None
        if txt:
            t = txt
            if 'm=' in t:
                i = t.find('m=')
                sdp = t[i:i+160]
            elif 'c=' in t:
                i = t.find('c=')
                sdp = t[i:i+100]
        mc: Dict[str, Any] = {}
        if req_ts or rsp_ts:
            mc['sip_req_ts'] = req_ts
            mc['sip_rsp_ts'] = rsp_ts
        if sdp:
            mc['sdp_snippet'] = sdp
        if mc:
            summary['media_components'] = mc
    # TADIdentifier [109]
    tad = _ctx_byte(asn_nodes, 109)
    if tad is not None:
        summary['tad_identifier'] = {0: 'cS', 1: 'pS'}.get(tad, tad)
    # AccessTransferInformation [106] -> accessTransferType [0]
    ati_nodes = _find_context_nodes(asn_nodes, 106)
    if ati_nodes:
        def find_enum0(n: Dict[str, Any]) -> int | None:
            if n.get('class') == 'context' and int(n.get('tag', -1)) == 0:
                hx = _first_value_hex_under(n)
                try:
                    b = _bytes_from_hex(hx)
                    return b[0] if b else None
                except Exception:
                    return None
            for c in n.get('children', []) or []:
                r = find_enum0(c)
                if r is not None:
                    return r
            return None
        av = find_enum0(ati_nodes[0])
        if av is not None:
            amap = {0:'pSToCS',1:'cSToPS',2:'pSToPS',3:'cSToCS'}
            summary['access_transfer_type'] = {'value': av, 'label': amap.get(av)}
    # OCTET STRINGs
    for tg, key in [(57,'instance_id'), (64,'cellular_network_info'), (51,'from_address'), (54,'ims_visited_network_id')]:
        ns = _find_context_nodes(asn_nodes, tg)
        if ns:
            hx = _first_value_hex_under(ns[0])
            try:
                tx = _bytes_from_hex(hx).decode('ascii', errors='ignore')
            except Exception:
                tx = None
            summary[key] = {'hex': hx, 'text': tx}
    # IMS-Charging-Identifier [19] / [107]
    for t in (19, 107):
        nodes = _find_context_nodes(asn_nodes, t)
        if nodes:
            # prefer OCTET STRING hex and text
            hex_val = None
            txt = _collect_text(nodes[0])
            # search primitive value_hex down the node
            def first_hex(n: Dict[str, Any]) -> str:
                if isinstance(n.get('value_hex'), str):
                    return n['value_hex']
                for c in n.get('children', []) or []:
                    h = first_hex(c)
                    if h:
                        return h
                return ''
            hex_val = first_hex(nodes[0]) or None
            summary['ims_charging_id'] = {'hex': hex_val, 'text': txt or None}
            break
    # accessNetworkInformation [29] (OCTET STRING)
    ani = _find_context_nodes(asn_nodes, 29)
    if ani:
        h = None
        def first_hex(n: Dict[str, Any]) -> str:
            if isinstance(n.get('value_hex'), str):
                return n['value_hex']
            for c in n.get('children', []) or []:
                x = first_hex(c)
                if x:
                    return x
            return ''
        h = first_hex(ani[0]) or None
        try:
            text = _bytes_from_hex(h).decode('ascii', errors='ignore') if h else None
        except Exception:
            text = None
        summary['access_network_info'] = {'hex': h, 'text': text}
    # MSTimeZone [48] -> 2 bytes
    tz_nodes = _find_context_nodes(asn_nodes, 48)
    if tz_nodes:
        h = None
        def first_hex(n: Dict[str, Any]) -> str:
            if isinstance(n.get('value_hex'), str):
                return n['value_hex']
            for c in n.get('children', []) or []:
                x = first_hex(c)
                if x:
                    return x
            return ''
        h = first_hex(tz_nodes[0])
        b = _bytes_from_hex(h) if h else b''
        summary['ms_time_zone'] = {'hex': h, **_decode_mstimezone(b)}
    # Vendor timestamps under [25] OID container -> [2] -> SET -> [10],[11]
    oid_container = _first_direct_context(asn_nodes, 69, 25)
    if oid_container:
        # walk to find context 10 and 11 with 9-byte payloads
        t10 = None
        t11 = None
        def walk(n: Dict[str, Any]):
            nonlocal t10, t11
            if n.get('class') == 'context' and int(n.get('tag', -1)) in (10, 11):
                # find first primitive value under this node
                def first_hex(x: Dict[str, Any]) -> str:
                    if isinstance(x.get('value_hex'), str):
                        return x['value_hex']
                    for ch in x.get('children', []) or []:
                        h = first_hex(ch)
                        if h:
                            return h
                    return ''
                h = first_hex(n)
                if h:
                    b = _bytes_from_hex(h)
                    ts = _decode_tas_ts9(b)
                    if int(n['tag']) == 10:
                        t10 = ts
                    else:
                        t11 = ts
            for c in n.get('children', []) or []:
                walk(c)
        walk(oid_container)
        if t10 or t11:
            summary['vendor_times'] = {'t10': t10, 't11': t11}
    return summary


def _summarize_mmtel(asn_nodes: List[Dict[str, Any]]) -> Dict[str, Any]:
    # Minimal summary: count services and first serviceType if available
    out: Dict[str, Any] = {}
    # mMTelInformation [110] contains listOfSupplServices [0] SEQUENCE OF SupplService
    info_nodes = _find_context_nodes(asn_nodes, 110)
    if info_nodes:
        # find SupplService entries by context [0] under this subtree
        svc_nodes = _find_context_nodes(info_nodes, 0)
        out['services_count'] = len(svc_nodes)
    return out


def _try_parse_dynamic(payload: bytes) -> Dict[str, Any]:
    # Brute-force search for a plausible dynamic container that fits to the end of payload
    n = len(payload)
    best: Dict[str, Any] = {}
    for start in range(0, max(0, n - 8)):
        nrec = payload[start]
        if nrec not in (1, 2):
            continue
        pos = start + 1
        ok = True
        dyn: Dict[str, Any] = {'offset': start, 'nBrOfRecords': nrec}
        # First record (ASRecord by convention)
        if pos + 5 > n:
            continue
        h1 = payload[pos:pos+5]
        len1 = int.from_bytes(h1[0:2], 'little')
        pos += 5
        if pos + len1 > n:
            continue
        asn1_1 = payload[pos:pos+len1]
        pos += len1
        as_asn_list = _decode_asn1_list(asn1_1)
        as_block: Dict[str, Any] = {
            'cdr_header': {
                'length_le': len1,
                'octet3_hex': h1[2:3].hex(),
                'octet4_hex': h1[3:4].hex(),
                'octet5_hex': h1[4:5].hex(),
                'decoded': {
                    'release_identifier': (h1[2] >> 4) & 0x0F,
                    'version_identifier': h1[2] & 0x0F,
                    'data_record_format': (h1[3] >> 4) & 0x0F,
                    'ts_number': h1[3] & 0x0F,
                    'release_identifier_extension': h1[4],
                },
            },
            'parsed': _summarize_asrecord(as_asn_list),
        }
        if not _COMPACT:
            as_block['asn1'] = as_asn_list
        dyn['as'] = as_block
        if nrec == 2:
            if pos + 5 > n:
                ok = False
            else:
                h2 = payload[pos:pos+5]
                len2 = int.from_bytes(h2[0:2], 'little')
                pos += 5
                if pos + len2 > n:
                    ok = False
                else:
                    asn1_2 = payload[pos:pos+len2]
                    pos += len2
                    mmtel_asn_list = _decode_asn1_list(asn1_2)
                    mmtel_block: Dict[str, Any] = {
                        'cdr_header': {
                            'length_le': len2,
                            'octet3_hex': h2[2:3].hex(),
                            'octet4_hex': h2[3:4].hex(),
                            'octet5_hex': h2[4:5].hex(),
                            'decoded': {
                                'release_identifier': (h2[2] >> 4) & 0x0F,
                                'version_identifier': h2[2] & 0x0F,
                                'data_record_format': (h2[3] >> 4) & 0x0F,
                                'ts_number': h2[3] & 0x0F,
                                'release_identifier_extension': h2[4],
                            },
                        },
                        'parsed': _summarize_mmtel(mmtel_asn_list),
                    }
                    if not _COMPACT:
                        mmtel_block['asn1'] = mmtel_asn_list
                    dyn['mmtel'] = mmtel_block
        # Require perfect fit to payload end to avoid false positives
        if ok and pos == n:
            best = dyn
            break
    return best


def _parse_static_bi(segment: bytes, rt: int) -> tuple[Dict[str, Any], int]:
    out: Dict[str, Any] = {}
    if len(segment) <= 0:
        return out, 0
    try:
        _ensure_static_schema_loaded()
        fields = _STATIC_SCHEMA.get(rt) or []
        off = 0
        def take(n: int) -> bytes:
            nonlocal off
            if off + n > len(segment):
                return b''
            b = segment[off:off+n]
            off += n
            return b
        for f in fields:
            ln = int(f.get('length', 0))
            if ln <= 0:
                continue
            if off + ln > len(segment):
                break
            name = str(f.get('name') or '')
            raw = take(ln)
            key = _snake(name)
            # Special cases
            if name == 'call-type' and len(raw) == 1:
                v = raw[0]
                out['call_type'] = {'raw': v, 'sip_indicator': (v >> 7) & 1, 'value': (v & 0x7F), 'label': _CALL_TYPE_MAP.get(v & 0x7F)}
                continue
            if name == 'call-media' and len(raw) == 1:
                v = raw[0]
                out['call_media'] = {'value': v, 'label': _CALL_MEDIA_MAP.get(v)}
                continue
            if name == 'in-bnc-connection-type' and len(raw) == 1:
                v = raw[0]
                out['in_bnc_connection_type'] = {'value': v, 'label': _BNC_TYPE_MAP.get(v)}
                continue
            if name == 'out-bnc-connection-type' and len(raw) == 1:
                v = raw[0]
                out['out_bnc_connection_type'] = {'value': v, 'label': _BNC_TYPE_MAP.get(v)}
                continue
            if name == 'calling-terminal-ip' and len(raw) == 17:
                out['calling_terminal_ip'] = _decode_calling_terminal_ip(raw)
                continue
            if name == 'camel-call-reference' and len(raw) == 8:
                out['camel_call_reference_hex'] = raw.hex()
                out['camel_call_reference'] = raw.hex()
                continue
            if name == 'camel-exchange-id' and len(raw) == 9:
                out['camel_exchange_id'] = {'digits': _decode_bcd_digits(raw), 'hex': raw.hex()}
                continue
            if name == 'leg-call-reference' and len(raw) == 5:
                out['leg_call_reference_hex'] = raw.hex()
                out['leg_call_reference'] = raw.hex()
                continue
            if name in ('call-reference-time','answer-time','charging-start-time','charging-end-time','set-up-start-time') and len(raw) == 7:
                ts = _decode_ts7(raw)
                if ts:
                    out[_snake(name)] = ts
                else:
                    out[f"{_snake(name)}_hex"] = raw.hex()
                continue
            if name == 'icid' and ln >= 8:
                # Provide both hex and best-effort ASCII text
                out['icid'] = {'hex': raw.hex(), 'text': ascii_strip(raw) or None}
                continue
            # Generic handling
            if ln in (1, 2, 4):
                try:
                    val = int.from_bytes(raw, 'big')
                    out[key] = val
                except Exception:
                    out[key + '_hex'] = raw.hex()
            else:
                txt = ascii_strip(raw)
                out[key] = {'hex': raw.hex(), 'text': txt or None}
    except Exception:
        return out, off
    return out, off


def parse_sip_record(frame: bytes, end: str) -> Dict[str, Any]:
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
    obj['check_sum'] = u16(g(8, 2), end)
    obj['check_sum_hex'] = g(8, 2).hex()
    obj['call_reference_hex'] = g(10, 5).hex()
    obj['call_reference'] = obj['call_reference_hex']
    obj['exchange_id'] = ascii_strip(g(15, 10))
    # After 25-byte CDR header: static part and optional dynamic container
    payload = g(25, obj['record_length'] - 25)
    static_len = 0
    static_keys: list[str] = []
    try:
        rt = obj.get('record_type')
        if isinstance(rt, int):
            sres_all, static_len = _parse_static_bi(payload, rt)
            if sres_all:
                for k, v in sres_all.items():
                    obj[k] = v
                    static_keys.append(k)
    except Exception:
        static_len = 0
    # Parse dynamic strictly from the boundary after static
    dyn = _try_parse_dynamic(payload[static_len:]) if static_len < len(payload) else {}
    if dyn and isinstance(dyn.get('offset'), int):
        dyn['offset'] = int(dyn['offset']) + static_len
    # Build output preserving: header -> static (XML order) -> dynamic_container -> dynamic summary -> helpers
    if dyn:
        obj_dyn_first: Dict[str, Any] = {}
        # Header
        for k in ['record_length','record_type','record_number_hex','record_number','record_status','check_sum','check_sum_hex','call_reference_hex','call_reference','exchange_id']:
            if k in obj:
                obj_dyn_first[k] = obj[k]
        # Static
        for k in static_keys:
            obj_dyn_first[k] = obj[k]
        # Dynamic container
        obj_dyn_first['dynamic_container'] = dyn
        # Dynamic summary (after dynamic)
        try:
            p = dyn.get('as', {}).get('parsed')
            if isinstance(p, dict):
                # add helpful identifiers
                p = dict(p)  # shallow copy to avoid mutating original
                p['call_reference_hex'] = obj.get('call_reference_hex')
                if isinstance(rt, int):
                    bi_map = {0x30: 'SOC', 0x31: 'STC', 0x32: 'SOM'}
                    if rt in bi_map:
                        p['cdr_type_bi'] = bi_map[rt]
                for k, v in p.items():
                    obj_dyn_first[k] = v
        except Exception:
            pass
        # Helpers at the end
        if not _COMPACT:
            obj_dyn_first['ascii_spans'] = extract_ascii_spans(payload, min_len=6, max_items=40)
        return obj_dyn_first
    # No dynamic found: return header+static+helpers
    if not _COMPACT:
        obj['ascii_spans'] = extract_ascii_spans(payload, min_len=6, max_items=40)
    return obj
