import io
import struct
import gzip
import ipaddress
from datetime import datetime, timezone
from typing import Iterator, Tuple, Optional

import json
import dns.message
import dns.flags as dns_flags
import dns.rcode as dns_rcode
import dns.opcode as dns_opcode
import dns.rdataclass as dns_rdataclass
import dns.rdatatype as dns_rdatatype
from google.protobuf import descriptor_pb2, descriptor_pool, message_factory


def _build_dnstap_classes():
    pool = descriptor_pool.DescriptorPool()
    file_proto = descriptor_pb2.FileDescriptorProto()
    file_proto.name = "dnstap.proto"
    file_proto.package = "dnstap"
    file_proto.syntax = "proto2"

    enum_type = file_proto.enum_type.add()
    enum_type.name = "Type"
    enum_type.value.add(name="MESSAGE", number=1)

    enum_sf = file_proto.enum_type.add()
    enum_sf.name = "SocketFamily"
    enum_sf.value.add(name="INET", number=1)
    enum_sf.value.add(name="INET6", number=2)

    enum_sp = file_proto.enum_type.add()
    enum_sp.name = "SocketProtocol"
    enum_sp.value.add(name="UDP", number=1)
    enum_sp.value.add(name="TCP", number=2)

    enum_mt = file_proto.enum_type.add()
    enum_mt.name = "MessageType"
    enum_mt.value.add(name="AUTH_QUERY", number=1)
    enum_mt.value.add(name="AUTH_RESPONSE", number=2)
    enum_mt.value.add(name="RESOLVER_QUERY", number=3)
    enum_mt.value.add(name="RESOLVER_RESPONSE", number=4)
    enum_mt.value.add(name="CLIENT_QUERY", number=5)
    enum_mt.value.add(name="CLIENT_RESPONSE", number=6)
    enum_mt.value.add(name="FORWARDER_QUERY", number=7)
    enum_mt.value.add(name="FORWARDER_RESPONSE", number=8)
    enum_mt.value.add(name="STUB_QUERY", number=9)
    enum_mt.value.add(name="STUB_RESPONSE", number=10)
    enum_mt.value.add(name="TOOL_QUERY", number=11)
    enum_mt.value.add(name="TOOL_RESPONSE", number=12)

    m = file_proto.message_type.add()
    m.name = "Message"
    f = m.field.add(); f.name = "type"; f.number = 1; f.label = f.LABEL_REQUIRED; f.type = f.TYPE_ENUM; f.type_name = ".dnstap.MessageType"
    f = m.field.add(); f.name = "query_time_sec"; f.number = 2; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_UINT64
    f = m.field.add(); f.name = "query_time_nsec"; f.number = 3; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_FIXED32
    f = m.field.add(); f.name = "response_time_sec"; f.number = 4; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_UINT64
    f = m.field.add(); f.name = "response_time_nsec"; f.number = 5; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_FIXED32
    f = m.field.add(); f.name = "socket_family"; f.number = 6; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_ENUM; f.type_name = ".dnstap.SocketFamily"
    f = m.field.add(); f.name = "socket_protocol"; f.number = 7; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_ENUM; f.type_name = ".dnstap.SocketProtocol"
    f = m.field.add(); f.name = "query_address"; f.number = 8; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_BYTES
    f = m.field.add(); f.name = "response_address"; f.number = 9; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_BYTES
    f = m.field.add(); f.name = "query_port"; f.number = 10; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_UINT32
    f = m.field.add(); f.name = "response_port"; f.number = 11; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_UINT32
    f = m.field.add(); f.name = "query_message"; f.number = 12; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_BYTES
    f = m.field.add(); f.name = "response_message"; f.number = 13; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_BYTES

    dt = file_proto.message_type.add()
    dt.name = "Dnstap"
    f = dt.field.add(); f.name = "type"; f.number = 1; f.label = f.LABEL_REQUIRED; f.type = f.TYPE_ENUM; f.type_name = ".dnstap.Type"
    f = dt.field.add(); f.name = "identity"; f.number = 2; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_BYTES
    f = dt.field.add(); f.name = "version"; f.number = 3; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_BYTES
    f = dt.field.add(); f.name = "message"; f.number = 4; f.label = f.LABEL_OPTIONAL; f.type = f.TYPE_MESSAGE; f.type_name = ".dnstap.Message"

    pool.Add(file_proto)
    factory = message_factory.MessageFactory(pool)
    Dnstap = factory.GetPrototype(pool.FindMessageTypeByName("dnstap.Dnstap"))
    Message = factory.GetPrototype(pool.FindMessageTypeByName("dnstap.Message"))
    enums = {
        "Type": pool.FindEnumTypeByName("dnstap.Type"),
        "MessageType": pool.FindEnumTypeByName("dnstap.MessageType"),
        "SocketFamily": pool.FindEnumTypeByName("dnstap.SocketFamily"),
        "SocketProtocol": pool.FindEnumTypeByName("dnstap.SocketProtocol"),
    }
    return Dnstap, Message, enums

_DNSTAP_CLASSES = None


def _get_dnstap_classes():
    global _DNSTAP_CLASSES
    if _DNSTAP_CLASSES is None:
        _DNSTAP_CLASSES = _build_dnstap_classes()
    return _DNSTAP_CLASSES


def _iter_fstrm_frames(stream: io.BufferedReader) -> Iterator[bytes]:
    while True:
        hdr = stream.read(4)
        if not hdr or len(hdr) < 4:
            break
        length = int.from_bytes(hdr, "big")
        if length == 0:
            continue
        payload = stream.read(length)
        if not payload or len(payload) < length:
            break
        yield payload


def _addr_to_text(family: int, addr: bytes) -> Optional[str]:
    if not addr:
        return None
    try:
        if family == 1:
            return str(ipaddress.IPv4Address(addr))
        if family == 2:
            return str(ipaddress.IPv6Address(addr))
    except Exception:
        return None
    return None


def _ns_to_str(sec: int, nsec: int) -> Optional[str]:
    if not sec:
        return None
    sec = int(sec)
    nsec = int(nsec or 0)
    dt = datetime.fromtimestamp(sec, tz=timezone.utc)
    micros = nsec // 1000
    frac_rem = nsec % 1000
    base = dt.strftime("%Y-%m-%d %H:%M:%S")
    return f"{base}.{micros:06d}{frac_rem:03d}"


def _rdtype_text(rt: int) -> str:
    try:
        return dns_rdatatype.to_text(rt)
    except Exception:
        return f"TYPE{int(rt)}"


def _flags_to_list(flags: int) -> list[str]:
    mapping = [
        (dns_flags.QR, 'qr'),
        (dns_flags.AA, 'aa'),
        (dns_flags.TC, 'tc'),
        (dns_flags.RD, 'rd'),
        (dns_flags.RA, 'ra'),
        (dns_flags.AD, 'ad'),
        (dns_flags.CD, 'cd'),
    ]
    out = []
    for bit, name in mapping:
        if flags & bit:
            out.append(name)
    return out


def _dns_wire_to_text(wire: bytes) -> Optional[str]:
    if not wire:
        return None
    try:
        msg = dns.message.from_wire(wire, ignore_trailing=True)
        # Header
        op = dns_opcode.to_text(msg.opcode()) if hasattr(msg, 'opcode') else 'QUERY'
        rc = dns_rcode.to_text(msg.rcode()) if hasattr(msg, 'rcode') else 'NOERROR'
        header1 = f";; opcode: {op}, status: {rc}, id: {msg.id}"
        fl = _flags_to_list(getattr(msg, 'flags', 0))
        qn = len(msg.question) if hasattr(msg, 'question') else 0
        an = len(msg.answer) if hasattr(msg, 'answer') else 0
        au = len(msg.authority) if hasattr(msg, 'authority') else 0
        ad = len(msg.additional) if hasattr(msg, 'additional') else 0
        flags_line = f";; flags: {' '.join(fl)}; QUERY: {qn}, ANSWER: {an}, AUTHORITY: {au}, ADDITIONAL: {ad}"

        lines = [header1, flags_line, ""]

        # Question section
        if qn:
            lines.append(";; QUESTION SECTION:")
            for q in msg.question:
                name = str(q.name)
                rdclass = dns_rdataclass.to_text(q.rdclass)
                rdtype = _rdtype_text(q.rdtype)
                lines.append(f";{name}\t{rdclass}\t{rdtype}")
            lines.append("")

        # Answer section
        if an:
            lines.append(";; ANSWER SECTION:")
            for rrset in msg.answer:
                name = str(rrset.name)
                ttl = rrset.ttl
                rdclass = dns_rdataclass.to_text(rrset.rdclass)
                rdtype = _rdtype_text(rrset.rdtype)
                for rdata in rrset.items:
                    lines.append(f"{name}\t{ttl}\t{rdclass}\t{rdtype}\t{rdata.to_text()}")
            lines.append("")

        # Authority section
        if au:
            lines.append(";; AUTHORITY SECTION:")
            for rrset in msg.authority:
                name = str(rrset.name)
                ttl = rrset.ttl
                rdclass = dns_rdataclass.to_text(rrset.rdclass)
                rdtype = _rdtype_text(rrset.rdtype)
                for rdata in rrset.items:
                    lines.append(f"{name}\t{ttl}\t{rdclass}\t{rdtype}\t{rdata.to_text()}")
            lines.append("")

        # Additional section
        if ad:
            lines.append(";; ADDITIONAL SECTION:")
            for rrset in msg.additional:
                name = str(rrset.name)
                ttl = rrset.ttl
                rdclass = dns_rdataclass.to_text(rrset.rdclass)
                rdtype = _rdtype_text(rrset.rdtype)
                for rdata in rrset.items:
                    lines.append(f"{name}\t{ttl}\t{rdclass}\t{rdtype}\t{rdata.to_text()}")
            lines.append("")

        return "\n".join(lines).rstrip()
    except Exception:
        return None




def decode_dnsdist_text_to_jsonl(input_path: str, output_temp_path) -> bool:
    open_in = gzip.open if input_path.endswith(".gz") else open
    def open_out(path):
        return gzip.open(path, "wt", encoding="utf-8") if str(path).endswith('.gz') else open(path, "wt", encoding="utf-8")
    count = 0
    with open_in(input_path, "rt", encoding="utf-8", errors="replace") as f, open_out(output_temp_path) as out:
        rec = None
        msg = None
        q_lines = []
        r_lines = []
        collecting_q = False
        collecting_r = False
        for raw in f:
            line = raw.rstrip("\n")
            if line.strip() == "---":
                if rec is not None and msg is not None:
                    if q_lines:
                        msg["query_message"] = "\n".join(q_lines).rstrip()
                    if r_lines:
                        msg["response_message"] = "\n".join(r_lines).rstrip()
                    rec["message"] = msg
                    out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    count += 1
                rec = None
                msg = None
                q_lines = []
                r_lines = []
                collecting_q = False
                collecting_r = False
                continue
            if collecting_q:
                if line.startswith("    "):
                    q_lines.append(line[4:])
                    continue
                else:
                    collecting_q = False
            if collecting_r:
                if line.startswith("    "):
                    r_lines.append(line[4:])
                    continue
                else:
                    collecting_r = False
            s = line.strip()
            if not s:
                continue
            if rec is None and s.startswith("type:") and "MESSAGE" in s:
                rec = {"type": "MESSAGE"}
                continue
            if rec is None:
                continue
            if s.startswith("identity:"):
                v = s.split(":", 1)[1].strip()
                if v.startswith('"') and v.endswith('"') and len(v) >= 2:
                    v = v[1:-1]
                rec["identity"] = v
                continue
            if s.startswith("version:"):
                v = s.split(":", 1)[1].strip()
                if v.startswith('"') and v.endswith('"') and len(v) >= 2:
                    v = v[1:-1]
                rec["version"] = v
                continue
            if s == "message:":
                msg = {}
                continue
            if msg is None:
                continue
            if s.startswith("type:"):
                v = s.split(":", 1)[1].strip()
                msg["type"] = v
                continue
            if s.startswith("query_time:"):
                v = s.split(":", 1)[1].strip()
                if v.startswith("!!timestamp"):
                    v = v.replace("!!timestamp", "").strip()
                msg["query_time"] = v
                continue
            if s.startswith("response_time:"):
                v = s.split(":", 1)[1].strip()
                if v.startswith("!!timestamp"):
                    v = v.replace("!!timestamp", "").strip()
                msg["response_time"] = v
                continue
            if s.startswith("socket_family:"):
                v = s.split(":", 1)[1].strip()
                msg["socket_family"] = v
                continue
            if s.startswith("socket_protocol:"):
                v = s.split(":", 1)[1].strip()
                msg["socket_protocol"] = v
                continue
            if s.startswith("query_address:"):
                v = s.split(":", 1)[1].strip()
                msg["query_address"] = v
                continue
            if s.startswith("response_address:"):
                v = s.split(":", 1)[1].strip()
                msg["response_address"] = v
                continue
            if s.startswith("query_port:"):
                v = s.split(":", 1)[1].strip()
                try:
                    msg["query_port"] = int(v)
                except Exception:
                    pass
                continue
            if s.startswith("response_port:"):
                v = s.split(":", 1)[1].strip()
                try:
                    msg["response_port"] = int(v)
                except Exception:
                    pass
                continue
            if s.startswith("query_message:"):
                collecting_q = True
                q_lines = []
                continue
            if s.startswith("response_message:"):
                collecting_r = True
                r_lines = []
                continue
        if rec is not None and msg is not None:
            if q_lines:
                msg["query_message"] = "\n".join(q_lines).rstrip()
            if r_lines:
                msg["response_message"] = "\n".join(r_lines).rstrip()
            rec["message"] = msg
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            count += 1
    return count > 0

def decode_dnstap_to_jsonl(input_path: str, output_temp_path, context=None) -> bool:
    """Decode DNSTAP frames to JSON Lines. Writes one JSON object per line.

    If output_temp_path ends with .gz, writes gzipped JSONL.
    """
    if "dnstap.log" in input_path:
        return decode_dnsdist_text_to_jsonl(input_path, output_temp_path)
    Dnstap, Message, enums = _get_dnstap_classes()
    open_in = gzip.open if input_path.endswith(".gz") else open
    # Output opener supports optional gzip based on filename
    def open_out(path):
        return gzip.open(path, "wt", encoding="utf-8") if str(path).endswith('.gz') else open(path, "wt", encoding="utf-8")
    count = 0
    with open_in(input_path, "rb") as f, open_out(output_temp_path) as out:
        for payload in _iter_fstrm_frames(f):
            dt = Dnstap()
            try:
                dt.ParseFromString(payload)
            except Exception:
                continue
            if not hasattr(dt, "message") or not dt.HasField("message"):
                continue
            m = dt.message
            rec = {
                "type": "MESSAGE",
            }
            if hasattr(dt, "identity") and dt.identity:
                try:
                    rec["identity"] = dt.identity.decode("utf-8", "replace")
                except Exception:
                    rec["identity"] = None
            if hasattr(dt, "version") and dt.version:
                try:
                    rec["version"] = dt.version.decode("utf-8", "replace")
                except Exception:
                    rec["version"] = None
            msg_map = {}
            # Message type name
            try:
                msg_type_num = int(m.type)
                mt_desc = enums["MessageType"]
                name = mt_desc.values_by_number.get(msg_type_num)
                msg_map["type"] = name.name if name else str(msg_type_num)
            except Exception:
                msg_map["type"] = str(getattr(m, "type", ""))
            qt = _ns_to_str(getattr(m, "query_time_sec", 0), getattr(m, "query_time_nsec", 0))
            if qt:
                msg_map["query_time"] = qt
            rt = _ns_to_str(getattr(m, "response_time_sec", 0), getattr(m, "response_time_nsec", 0))
            if rt:
                msg_map["response_time"] = rt
            sf = int(getattr(m, "socket_family", 0) or 0)
            sp = int(getattr(m, "socket_protocol", 0) or 0)
            msg_map["socket_family"] = "INET" if sf == 1 else ("INET6" if sf == 2 else None)
            msg_map["socket_protocol"] = "UDP" if sp == 1 else ("TCP" if sp == 2 else None)
            qaddr = _addr_to_text(sf, getattr(m, "query_address", b""))
            if qaddr:
                msg_map["query_address"] = qaddr
            raddr = _addr_to_text(sf, getattr(m, "response_address", b""))
            if raddr:
                msg_map["response_address"] = raddr
            qp = getattr(m, "query_port", 0)
            if qp:
                msg_map["query_port"] = int(qp)
            rp = getattr(m, "response_port", 0)
            if rp:
                msg_map["response_port"] = int(rp)
            qmsg = _dns_wire_to_text(getattr(m, "query_message", b""))
            if qmsg:
                msg_map["query_message"] = qmsg
            rmsg = _dns_wire_to_text(getattr(m, "response_message", b""))
            if rmsg:
                msg_map["response_message"] = rmsg
            rec["message"] = msg_map
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            count += 1
    return count > 0
