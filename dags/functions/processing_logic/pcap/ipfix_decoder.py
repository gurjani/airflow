import struct
import csv
import time
from datetime import timedelta
from datetime import datetime
import ipaddress
import logging

# ==========================
# IPFIX protocol registry
# (moved from ipfix_protocol.py)
# ==========================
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

# Template identifiers and vendor-specific constants
TEMPLATE_ID_CREATION = 256  # Flow creation template
TEMPLATE_ID_DELETION = 257  # Flow deletion template
NOK_NAT_PREFIX = 'LSN44@'   # Prefix to strip from Nokia NAT substring

class IPFIXDecoder:
    def __init__(self):
        self.templates = {
            # Template 256
            256: [
                {'type': 148, 'length': 8, 'pen': None},    # flowId
                {'type': 8, 'length': 4, 'pen': None},      # IP_SRC_ADDR
                {'type': 12, 'length': 4, 'pen': None},     # IP_DST_ADDR
                {'type': 7, 'length': 2, 'pen': None},      # L4_SRC_PORT
                {'type': 11, 'length': 2, 'pen': None},     # L4_DST_PORT
                {'type': 152, 'length': 8, 'pen': None},    # flowStartMilliseconds
                {'type': 4, 'length': 1, 'pen': None},      # PROTOCOL
                {'type': 210, 'length': 1, 'pen': None},    # paddingOctets
                {'type': 91, 'length': 2, 'pen': NOKIA_PEN},      # nokInsideServiceID
                {'type': 92, 'length': 2, 'pen': NOKIA_PEN},      # nokOutsideServiceID
                {'type': 210, 'length': 1, 'pen': None},    # paddingOctets
                {'type': 93, 'length': 65535, 'pen': NOKIA_PEN}   # nokNatSubString (Variable Length)
            ],
            # Template 257
            257: [
                {'type': 148, 'length': 8, 'pen': None},    # flowId
                {'type': 8, 'length': 4, 'pen': None},      # IP_SRC_ADDR
                {'type': 12, 'length': 4, 'pen': None},     # IP_DST_ADDR
                {'type': 7, 'length': 2, 'pen': None},      # L4_SRC_PORT
                {'type': 11, 'length': 2, 'pen': None},     # L4_DST_PORT
                {'type': 153, 'length': 8, 'pen': None},    # flowEndMilliseconds
                {'type': 4, 'length': 1, 'pen': None},      # PROTOCOL
                {'type': 136, 'length': 1, 'pen': None},    # flowEndReason
                {'type': 91, 'length': 2, 'pen': NOKIA_PEN},      # nokInsideServiceID
                {'type': 92, 'length': 2, 'pen': NOKIA_PEN},      # nokOutsideServiceID
                {'type': 210, 'length': 1, 'pen': None},    # paddingOctets
                {'type': 93, 'length': 65535, 'pen': NOKIA_PEN}   # nokNatSubString (Variable Length)
            ]
        }
        self.records = []
        self.template_count = 0
        self.processed_count = 0
        self.progress_interval = 500000  # Progress reporting every 500,000 records
        self.write_batch_size = 250000  # Save to CSV every 250,000 records (matches processing_config.py default)
        self.start_time = None  # Processing start time
        self.total_file_size = 0  # Added to store total file size
        self.total_packets = 0  # Added to store total packets

    def decode_template_set(self, data: bytes, offset: int) -> int:
        """Decodes the IPFIX template from the data starting at the specified offset."""
        # Old logic: always check for enough data before unpacking
        template_id = struct.unpack('!H', data[offset:offset+2])[0]
        field_count = struct.unpack('!H', data[offset+2:offset+4])[0]
        offset += 4

        fields = []
        for _ in range(field_count):
            field_type = struct.unpack('!H', data[offset:offset+2])[0]
            field_length = struct.unpack('!H', data[offset+2:offset+4])[0]

            pen = None
            if field_type & 0x8000:  # Enterprise bit set
                pen = struct.unpack('!L', data[offset+4:offset+8])[0]
                offset += 8
            else:
                offset += 4

            field_info = {
                'type': field_type & 0x7fff,
                'length': field_length,
                'pen': pen
            }
            fields.append(field_info)

        self.templates[template_id] = fields
        self.template_count += 1
        return offset

    def decode_field(self, field_type: int, field_data: bytes, pen: int = None) -> tuple:
        """Decodes the IPFIX field using unified registry."""
        # Try enterprise-specific first, then standard (pen=None)
        spec = FIELD_REGISTRY.get((pen, field_type)) or FIELD_REGISTRY.get((None, field_type))
        if spec:
            field_name = spec['name']
            field_value = spec['decoder'](field_data)
            # Special treatment for Nokia nokNatSubString
            if pen == NOKIA_PEN and field_type == 93 and isinstance(field_value, str) and field_value.startswith(NOK_NAT_PREFIX):
                field_value = field_value[len(NOK_NAT_PREFIX):]
            return field_name, field_value
        # Unknown
        prefix = 'nokia_field' if pen == NOKIA_PEN else 'unknown_field'
        return f"{prefix}_{field_type}", field_data.hex()

    def decode_data_set(self, template_id, data, offset, length, header_info):
        """Decodes IPFIX data set using the specified template."""
        if template_id not in self.templates:
            logging.warning(f" Template {template_id} not found, skipping data set")
            return offset + length
            
        if self.start_time is None:
            self.start_time = time.time()

        template = self.templates[template_id]
        record = {
            'exportTime': header_info['exportTime'],
            'sequenceId': header_info['sequenceId'],
            'observationDomainId': header_info['observationDomainId'],
            'templateId': template_id,
            'flowStartMilliseconds': None if template_id == TEMPLATE_ID_DELETION else None,
            'flowEndMilliseconds': None if template_id == TEMPLATE_ID_CREATION else None,
            'flowEndReason': None if template_id == TEMPLATE_ID_CREATION else None
        }
        
        try:
            for field in template:
                field_type = field['type']
                field_length = field['length']
                
                # Handle variable length fields
                if field_length == 65535:  # Variable length
                    if offset >= len(data):
                        logging.warning(f" Data truncated at offset {offset}")
                        return offset + length
                    var_length = struct.unpack('!B', data[offset:offset+1])[0]
                    offset += 1
                    field_length = var_length
                
                if offset + field_length > len(data):
                    logging.warning(f" Data truncated at offset {offset}")
                    return offset + length
                
                field_data = data[offset:offset+field_length]
                result = self.decode_field(field_type, field_data, field['pen'])
                
                # Handle both single field and multiple field results
                if isinstance(result, list):
                    for field_name, field_value in result:
                        record[field_name] = field_value
                else:
                    field_name, field_value = result
                    record[field_name] = field_value
                
                offset += field_length

            self.records.append(record)
            self.processed_count += 1
            if self.processed_count % self.progress_interval == 0:
                # Calculate time
                elapsed_time = time.time() - self.start_time
                elapsed_str = str(timedelta(seconds=int(elapsed_time)))
                logging.info(f" Processed {self.processed_count:,d} records - {elapsed_str} elapsed")
        except Exception as e:
            logging.error(f" Error decoding data set with template {template_id}: {e}")
            
        return offset

    def save_to_csv(self, processed_data: str, append: bool = False) -> None:
        """
        Saves decoded records to a CSV file.
        
        Args:
            processed_data (str): Output file path
            append (bool): Append to existing file
        """
        if not self.records:
            print(f"DEBUG: No records to save to {processed_data}")
            return

        # Normalize the path; extension is controlled by caller
        processed_data = str(processed_data).replace('\\', '/')
        print(f"DEBUG: Saving {len(self.records)} records to {processed_data}")
        
        # CSV column order aligned with spec but using internal key names
        fieldnames = [
            'exportTime',
            'sequenceId',
            'observationDomainId',
            'flowId',
            'IP_SRC_ADDR',
            'IP_DST_ADDR',
            'L4_SRC_PORT',
            'L4_DST_PORT',
            'flowStartMilliseconds',
            'flowEndMilliseconds',
            'PROTOCOL',
            'PADDING',
            'flowEndReason',
            'nokInsideServiceID',
            'nokOutsideServiceID',
            'nokNatSubString',
            'templateId'
        ]

        # Always write plain text CSV (uncompressed)
        mode = 'a' if append else 'w'
        open_func = lambda: open(processed_data, mode, newline='', encoding='ascii', errors='replace')

        try:
            with open_func() as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=';')
                if not append:
                    writer.writeheader()
                writer.writerows(self.records)
                print(f"DEBUG: Successfully wrote {len(self.records)} records to {processed_data}")
        except Exception as e:
            print(f"❌ DEBUG: Error saving to CSV: {str(e)}")
            raise
        
        self.records = [] 