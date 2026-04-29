from __future__ import annotations
from typing import Dict, Any, List, Tuple


class TLVStream:
    def __init__(self, data: bytes):
        self.data = data
        self.i = 0
        self.n = len(data)

    def tell(self) -> int:
        return self.i

    def remaining(self) -> int:
        return self.n - self.i

    def read(self, n: int) -> bytes:
        if self.i + n > self.n:
            raise EOFError('read past end')
        out = self.data[self.i:self.i+n]
        self.i += n
        return out

    def peek(self, n: int) -> bytes:
        return self.data[self.i:self.i+n]


def parse_tag(s: TLVStream) -> Tuple[str, bool, int]:
    if s.remaining() <= 0:
        raise EOFError('no data for tag')
    b0 = s.read(1)[0]
    cls_bits = (b0 & 0xC0) >> 6
    cls = {0: 'universal', 1: 'application', 2: 'context', 3: 'private'}[cls_bits]
    constructed = bool(b0 & 0x20)
    tagnum = b0 & 0x1F
    if tagnum == 0x1F:
        tagnum = 0
        while True:
            if s.remaining() <= 0:
                raise EOFError('unterminated long tag')
            b = s.read(1)[0]
            tagnum = (tagnum << 7) | (b & 0x7F)
            if not (b & 0x80):
                break
    return cls, constructed, tagnum


def parse_length(s: TLVStream) -> Tuple[int, bool]:
    if s.remaining() <= 0:
        raise EOFError('no data for length')
    b0 = s.read(1)[0]
    if b0 == 0x80:
        return -1, True
    if b0 & 0x80:
        nbytes = b0 & 0x7F
        if nbytes == 0:
            raise ValueError('invalid length 0x80 form with zero bytes')
        if nbytes > 4:
            raise ValueError('unsupported length size')
        if s.remaining() < nbytes:
            raise EOFError('not enough bytes for long length')
        val = 0
        for _ in range(nbytes):
            val = (val << 8) | s.read(1)[0]
        return val, False
    else:
        return b0, False


def parse_tlv(s: TLVStream, depth: int = 0, max_depth: int = 32) -> Dict[str, Any]:
    start = s.tell()
    cls, constructed, tagnum = parse_tag(s)
    length, indefinite = parse_length(s)
    node: Dict[str, Any] = {
        'offset': start,
        'class': cls,
        'constructed': constructed,
        'tag': tagnum,
        'length': length,
        'indefinite': indefinite,
    }
    if constructed:
        children: List[Dict[str, Any]] = []
        if indefinite:
            while True:
                if s.remaining() <= 0:
                    break
                if s.remaining() >= 2 and s.peek(2) == b"\x00\x00":
                    s.read(2)
                    break
                child = parse_tlv(s, depth + 1, max_depth)
                children.append(child)
        else:
            if s.remaining() < length:
                raise EOFError('constructed length exceeds remaining bytes')
            sub = TLVStream(s.read(length))
            while sub.remaining() > 0:
                child = parse_tlv(sub, depth + 1, max_depth)
                children.append(child)
        node['children'] = children
    else:
        if indefinite:
            val = bytearray()
            while True:
                if s.remaining() <= 0:
                    break
                if s.remaining() >= 2 and s.peek(2) == b"\x00\x00":
                    s.read(2)
                    break
                val.extend(s.read(1))
            node['value_hex'] = val.hex()
        else:
            if s.remaining() < length:
                raise EOFError('primitive length exceeds remaining bytes')
            val = s.read(length)
            node['value_hex'] = val.hex()
    return node
