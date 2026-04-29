from datetime import datetime
import ipaddress

# Nokia Enterprise Number
NOKIA_PEN = 637

# Unified field registry keyed by (PEN, field_type). Use PEN=None for standard IANA fields.
FIELD_REGISTRY = {
    # Standard fields (PEN=None)
    (None, 148): {'name': 'flowId', 'decoder': lambda x: int.from_bytes(x, byteorder='big')},
    (None, 8): {'name': 'IP_SRC_ADDR', 'decoder': lambda x: str(ipaddress.ip_address(int.from_bytes(x, byteorder='big')))},
    (None, 12): {'name': 'IP_DST_ADDR', 'decoder': lambda x: str(ipaddress.ip_address(int.from_bytes(x, byteorder='big')))},
    (None, 7): {'name': 'L4_SRC_PORT', 'decoder': lambda x: int.from_bytes(x, byteorder='big')},
    (None, 11): {'name': 'L4_DST_PORT', 'decoder': lambda x: int.from_bytes(x, byteorder='big')},
    (None, 152): {'name': 'flowStartMilliseconds', 'decoder': lambda x: datetime.fromtimestamp(int.from_bytes(x, byteorder='big')/1000).strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]},
    (None, 153): {'name': 'flowEndMilliseconds', 'decoder': lambda x: datetime.fromtimestamp(int.from_bytes(x, byteorder='big')/1000).strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]},
    (None, 4): {'name': 'PROTOCOL', 'decoder': lambda x: x[0]},
    (None, 210): {'name': 'PADDING', 'decoder': lambda x: int.from_bytes(x, byteorder='big')},
    (None, 136): {'name': 'flowEndReason', 'decoder': lambda x: x[0]},

    # Nokia enterprise fields
    (NOKIA_PEN, 91): {'name': 'nokInsideServiceID', 'decoder': lambda x: int.from_bytes(x, byteorder='big')},
    (NOKIA_PEN, 92): {'name': 'nokOutsideServiceID', 'decoder': lambda x: int.from_bytes(x, byteorder='big')},
    (NOKIA_PEN, 93): {'name': 'nokNatSubString', 'decoder': lambda x: x.decode('utf-8', errors='replace').rstrip('\x00').replace('\x00', '')},
}