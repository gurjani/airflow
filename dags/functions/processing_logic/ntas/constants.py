from __future__ import annotations
from typing import Dict

# Mapping of NTAS CDR record_type (byte at offset 2) to human-readable names
NTAS_RECORD_TYPE_MAP: Dict[int, str] = {
    0x00: 'Header record',
    0x05: 'Supplementary service',
    0x10: 'Trailer record',
    0x29: 'Unstructured supplementary service data',
    0x30: 'SIP-originated call',
    0x31: 'SIP-terminated call',
    0x32: 'SIP-originating message',
}
