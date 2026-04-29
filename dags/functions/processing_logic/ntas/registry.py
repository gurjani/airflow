from __future__ import annotations
from typing import Callable, Optional, Tuple

from functions.processing_logic.ntas.header import parse_header_record
from functions.processing_logic.ntas.misc import (
    parse_supplementary_record,
    parse_ussd_record,
)
from functions.processing_logic.ntas.sip import parse_sip_record
from functions.processing_logic.ntas.trailer import parse_trailer_record

# Registry entries: (record_type, fixed_length or None, json_key, function)
_DECODER_RULES = [
    (0x00, 41, 'header', parse_header_record),
    (0x05, None, 'supplementary', parse_supplementary_record),
    (0x10, 24, 'trailer', parse_trailer_record),
    (0x29, None, 'ussd', parse_ussd_record),
    (0x30, None, 'sip', parse_sip_record),
    (0x31, None, 'sip', parse_sip_record),
    (0x32, None, 'sip', parse_sip_record),
]


def get_decoder(rec_type: Optional[int], length: int) -> Optional[Tuple[str, Callable[[bytes, str], dict]]]:
    if rec_type is None:
        return None
    for t, fixed_len, key, func in _DECODER_RULES:
        if rec_type == t and (fixed_len is None or fixed_len == length):
            return key, func
    return None
