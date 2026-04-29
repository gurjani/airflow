"""
PGW/SGW JSONL to CSV Decoder
Converts JSONL records to CSV format with proper field mapping
"""
import csv
import json
import logging
from typing import List, Dict, Any, Optional

# Field order as per original schema (57 fields)
CSV_FIELD_ORDER = [
    'recordType', 'serviceType', 'basicServiceCode', 'direction',
    'chargeablePartyConsumer', 'chargeablePartyProvider', 'subscriberType',
    'imsi', 'imei', 'callingParty', 'calledParty', 'thirdPartyNumber', 'rn',
    'eventTimeStampAnswer', 'eventTimeStampInitial', 'lac', 'cellId', 'cgi',
    'mcc', 'mnc', 'roamingPosition', 'psNodeAddress', 'csNodeAddress',
    'ratType', 'pdpAddress', 'apn', 'ratingGroup', 'duration',
    'chargedDuration', 'dataVolumeTotal', 'dataVolumeUp', 'dataVolumeDown',
    'dataVolumeCharged', 'chargedUnitType', 'callSource', 'dialledDigits',
    'ssCode', 'originalFileName', 'recordID', 'balanceListConsumer',
    'balanceListProvider', 'tariffPlanId', 'cugId', 'peakHourIndicator',
    'serviceCategory', 'specialNumberIndicator', 'offerId', 'fafIndicator',
    'disconnectReason', 'taxIndicator', 'camelScfAddress', 'camelServiceKey',
    'camelServiceLevel', 'camelDestAddress', 'camelDch', 'incTrunkgroup',
    'outTrunkgroup', 'dataVolumeUplinkSecondary', 'dataVolumeDownlinkSecondary', 'dataVolumeTotalSecondary'
]


def convert_value_to_csv_format(value: Any) -> str:
    """
    Convert a value to CSV-safe string format
    
    Args:
        value: Value to convert
        
    Returns:
        String representation suitable for CSV
    """
    if value is None or value == '' or (isinstance(value, float) and str(value).lower() == 'nan'):
        return ''
    
    # Handle boolean
    if isinstance(value, bool):
        return '1' if value else '0'
    
    # Handle numbers
    if isinstance(value, (int, float)):
        # Check for NaN
        if isinstance(value, float) and str(value).lower() == 'nan':
            return ''
        return str(value)
    
    # Handle strings
    if isinstance(value, str):
        # Remove any null bytes
        value = value.replace('\x00', '')
        # Strip whitespace
        value = value.strip()
        return value
    
    # Handle lists/dicts (shouldn't happen based on schema, but just in case)
    if isinstance(value, (list, dict)):
        return json.dumps(value)
    
    return str(value)


def decode_tbcd(hex_string):
    """Decode TBCD (Telephony Binary Coded Decimal) encoded string
    
    Args:
        hex_string: Hex string like '82020410997508f7' (IMSI) or '5348901880331240' (IMEI)
    
    Returns:
        Decoded numeric string
    """
    if not hex_string or not isinstance(hex_string, str):
        return ''
    
    try:
        result = []
        for i in range(0, len(hex_string), 2):
            if i + 1 < len(hex_string):
                # Swap nibbles: '82' becomes '28'
                byte = hex_string[i:i+2]
                low_nibble = byte[1]
                high_nibble = byte[0]
                
                # Add low nibble if it's a valid digit
                if low_nibble in '0123456789':
                    result.append(low_nibble)
                
                # Add high nibble if it's a valid digit (skip 'f' padding)
                if high_nibble in '0123456789':
                    result.append(high_nibble)
        
        return ''.join(result)
    except:
        return hex_string  # Return original if decoding fails


def decode_imsi(imsi_hex):
    """Decode IMSI from hex format
    
    Args:
        imsi_hex: Hex string like '82020410997508f7'
    
    Returns:
        Decoded IMSI string like '282040019975087'
    """
    return decode_tbcd(imsi_hex)


def decode_imei(imei_hex):
    """Decode IMEI from hex format
    
    Args:
        imei_hex: Hex string like '5348901880331240'
    
    Returns:
        Decoded IMEI string like '3548091883310402'
    """
    return decode_tbcd(imei_hex)


def normalize_imei(imei: str) -> str:
    if not imei or not isinstance(imei, str):
        return ''
    s = ''.join(ch for ch in imei if ch.isdigit())
    if len(s) in (15, 16):
        return s
    return ''


def decode_msisdn(msisdn_hex):
    """Decode MSISDN from hex format, removing international prefix if present
    
    Args:
        msisdn_hex: Hex string like '91995597432445'
    
    Returns:
        Decoded MSISDN string
    """
    # Strip Type-of-Address (TOA) octet if present (0x91 international, 0x81 national, 0xA1)
    if isinstance(msisdn_hex, str) and len(msisdn_hex) >= 2 and msisdn_hex[:2].lower() in {'91', '81', 'a1'}:
        msisdn_hex = msisdn_hex[2:]
    decoded = decode_tbcd(msisdn_hex)
    return decoded


def decode_plmn(plmn_hex):
    """Decode PLMN identifier to extract MCC and MNC
    
    Args:
        plmn_hex: Hex string like '82f240' (MCC=282, MNC=04)
    
    Returns:
        Tuple of (mcc, mnc) as strings
    """
    if not plmn_hex or not isinstance(plmn_hex, str) or len(plmn_hex) < 6:
        return '', ''
    
    try:
        # PLMN format: MCC digit 2, MCC digit 1, MNC digit 3, MCC digit 3, MNC digit 2, MNC digit 1
        # Example: '82f240' -> MCC=282, MNC=04
        mcc_digit2 = plmn_hex[0]
        mcc_digit1 = plmn_hex[1]
        mnc_digit3 = plmn_hex[2]  # Can be 'f' for 2-digit MNC
        mcc_digit3 = plmn_hex[3]
        mnc_digit2 = plmn_hex[4]
        mnc_digit1 = plmn_hex[5]
        
        # Build MCC
        mcc = mcc_digit1 + mcc_digit2 + mcc_digit3
        
        # Build MNC (2 or 3 digits)
        if mnc_digit3 == 'f':
            mnc = mnc_digit1 + mnc_digit2
        else:
            mnc = mnc_digit1 + mnc_digit2 + mnc_digit3
        
        return mcc, mnc
    except:
        return '', ''


def extract_ip_address(ip_structure, ip_type=''):
    """Extract IP address from nested structure like ["iPBinaryAddress", ["iPBinV4Address", "5bb86e80"]]
    
    Args:
        ip_structure: Nested list containing IP address data
        ip_type: Type prefix for the IP (e.g., '7' for p-GW, '5' for serving node, '1' for PDP)
    
    Returns:
        Formatted IP address with type prefix if provided (e.g., '7:91.184.110.128')
    """
    if not ip_structure or not isinstance(ip_structure, list):
        return ''
    try:
        if len(ip_structure) >= 2 and isinstance(ip_structure[1], list) and len(ip_structure[1]) >= 2:
            hex_ip = ip_structure[1][1]
            # Convert hex to IP (e.g., "5bb86e80" -> "91.184.110.128")
            if len(hex_ip) == 8:
                ip = f"{int(hex_ip[0:2], 16)}.{int(hex_ip[2:4], 16)}.{int(hex_ip[4:6], 16)}.{int(hex_ip[6:8], 16)}"
                if ip_type:
                    return f"{ip_type}:{ip}"
                return ip
    except:
        pass
    return ''


def decode_cgi(user_location_info, rat_type: Any = None):
    """Decode userLocationInformation to extract TAC/LAC and Cell ID
    
    For LTE (rATType==6), parse as TAI + ECGI and return (TAC, eCI_28bit).
    For other RATs, return classic (LAC, 16-bit CI).
    
    Args:
        user_location_info: Hex string like '1882f24051a582f24001670f15'
        rat_type: RAT type (e.g., 6 for LTE)
    
    Returns:
        Tuple of (lac_or_tac, cell_id) as strings
    """
    if not user_location_info or not isinstance(user_location_info, str):
        return '', ''
    
    try:
        # LTE: presence(1B)=0x18 typically indicates TAI+ECGI present
        # Structure when TAI+ECGI present:
        #   [presence:1B][TAI: PLMN 3B][TAC:2B][ECGI: PLMN 3B][ECI:4B]
        # Hex positions: 0..1 | 2..7 | 8..11 | 12..17 | 18..25
        if str(rat_type) == '6' and len(user_location_info) >= 26:
            tac_hex = user_location_info[8:12]
            eci_hex = user_location_info[18:26]
            tac = str(int(tac_hex, 16))
            # ECI is 28 bits; mask upper 4 bits in the 4th byte just in case
            eci_val = int(eci_hex, 16) & 0x0FFFFFFF
            return tac, str(eci_val)
        
        # Fallback: classic CGI with 16-bit CI
        # CGI format: Type(1) + MCC/MNC(3) + LAC(2) + CI(2) bytes
        if len(user_location_info) >= 16:
            lac_hex = user_location_info[8:12]
            ci_hex = user_location_info[12:16]
            return str(int(lac_hex, 16)), str(int(ci_hex, 16))
    except:
        pass
    
    return '', ''


def extract_service_data_totals(list_of_service_data):
    """Extract aggregated values from listOfServiceData
    
    Args:
        list_of_service_data: List of service data records
    
    Returns:
        Tuple of (rating_group, total_uplink, total_downlink)
    """
    if not list_of_service_data or not isinstance(list_of_service_data, list):
        return '', 0, 0
    
    rating_group = ''
    total_uplink = 0
    total_downlink = 0
    
    try:
        # Collect all unique ratingGroup values in encounter order
        seen = set()
        groups = []
        
        for service_data in list_of_service_data:
            if isinstance(service_data, dict):
                rg = service_data.get('ratingGroup')
                if rg is not None:
                    srg = str(rg)
                    if srg not in seen:
                        seen.add(srg)
                        groups.append(srg)
                total_uplink += service_data.get('datavolumeFBCUplink', 0) or 0
                total_downlink += service_data.get('datavolumeFBCDownlink', 0) or 0
        
        if groups:
            rating_group = '|'.join(groups)
    except:
        pass
    
    return rating_group, total_uplink, total_downlink


def jsonl_record_to_csv_row(record: Dict[str, Any]) -> List[str]:
    """
    Convert a single JSONL record to CSV row, extracting and flattening nested values
    
    Args:
        record: Dictionary containing JSONL record
        
    Returns:
        List of values in correct CSV field order
    """
    # Extract LAC/TAC and Cell ID (use LTE eCI when rATType == 6)
    lac, cell_id = decode_cgi(record.get('userLocationInformation', ''), record.get('rATType'))
    
    # Extract MCC and MNC from servingNodePLMNIdentifier
    mcc, mnc = decode_plmn(record.get('servingNodePLMNIdentifier', ''))
    
    # Extract service data totals
    rating_group, total_uplink, total_downlink = extract_service_data_totals(record.get('listOfServiceData', []))
    
    # Extract IP addresses with type prefixes and combine for psNodeAddress
    pgw_ip = extract_ip_address(record.get('p-GWAddress'), '7')
    serving_node_ips = record.get('servingNodeAddress', [])
    serving_ip = extract_ip_address(serving_node_ips[0], '5') if serving_node_ips and len(serving_node_ips) > 0 else ''
    
    # Combine p-GW and serving node IPs with pipe separator
    ps_node_address = '|'.join(filter(None, [pgw_ip, serving_ip]))
    
    # Extract PDP address with type prefix
    # servedPDPPDNAddress structure: ["iPAddress", ["iPBinaryAddress", ["iPBinV4Address", "0af1561e"]]]
    pdp_addr_structure = record.get('servedPDPPDNAddress')
    if pdp_addr_structure and isinstance(pdp_addr_structure, list) and len(pdp_addr_structure) >= 2:
        # Navigate through nested structure to get the actual IP data
        inner_structure = pdp_addr_structure[1]  # Get ["iPBinaryAddress", [...]]
        pdp_address = extract_ip_address(inner_structure, '1')
    else:
        pdp_address = ''
    
    # Compute CGI value: use composite decimal MCC+MNC+LAC/TAC+CI/ECI when components are available
    # For LTE, (lac, cell_id) are (TAC, eCI); for non-LTE, they are (LAC, CI)
    if mcc and mnc and lac and cell_id:
        cgi_value = f"{mcc}{mnc}{lac}{cell_id}"
    else:
        cgi_value = record.get('userLocationInformation', '')

    sec_reports = record.get('listOfRANSecondaryRATUsageReports', [])
    secondary_uplink = 0
    secondary_downlink = 0
    try:
        if isinstance(sec_reports, list):
            for rep in sec_reports:
                if isinstance(rep, dict):
                    secondary_uplink += rep.get('dataVolumeUplink', 0) or 0
                    secondary_downlink += rep.get('dataVolumeDownlink', 0) or 0
    except:
        pass

    # Extract values with proper field mapping and nested value extraction
    row_dict = {
        'recordType': '1',
        'serviceType': '4',
        'basicServiceCode': '01',
        'direction': '0',
        'chargeablePartyConsumer': '',
        'chargeablePartyProvider': '',
        'subscriberType': '',
        'imsi': decode_imsi(record.get('servedIMSI', '')),
        'imei': normalize_imei(decode_imei(record.get('servedIMEISV', ''))),
        'callingParty': decode_msisdn(record.get('servedMSISDN', '')),
        'calledParty': '',
        'thirdPartyNumber': '',
        'rn': '',
        'eventTimeStampAnswer': record.get('recordOpeningTime', ''),
        'eventTimeStampInitial': record.get('recordOpeningTime', ''),
        'lac': lac,
        'cellId': cell_id,
        'cgi': cgi_value,
        'mcc': mcc,
        'mnc': mnc,
        'roamingPosition': '0',
        'psNodeAddress': ps_node_address,
        'csNodeAddress': '',
        'ratType': record.get('rATType', ''),
        'pdpAddress': pdp_address,
        'apn': record.get('accessPointNameNI', ''),
        'ratingGroup': rating_group,
        'duration': record.get('duration', ''),
        'chargedDuration': '',
        'dataVolumeTotal': str(total_uplink + total_downlink) if (total_uplink or total_downlink) else '',
        'dataVolumeUp': str(total_uplink) if total_uplink else '',
        'dataVolumeDown': str(total_downlink) if total_downlink else '',
        'dataVolumeCharged': '',
        'chargedUnitType': '1',
        'callSource': '',
        'dialledDigits': '',
        'ssCode': '',
        'originalFileName': record.get('nodeID', ''),
        'recordID': record.get('chargingID', ''),
        'balanceListConsumer': '',
        'balanceListProvider': '',
        'tariffPlanId': '',
        'cugId': '',
        'peakHourIndicator': '',
        'serviceCategory': '',
        'specialNumberIndicator': '',
        'offerId': '',
        'fafIndicator': '',
        'disconnectReason': record.get('causeForRecClosing', ''),
        'taxIndicator': '',
        'camelScfAddress': '',
        'camelServiceKey': '',
        'camelServiceLevel': '',
        'camelDestAddress': '',
        'camelDch': '',
        'incTrunkgroup': '',
        'outTrunkgroup': '',
        'dataVolumeUplinkSecondary': str(secondary_uplink) if secondary_uplink else '',
        'dataVolumeDownlinkSecondary': str(secondary_downlink) if secondary_downlink else '',
        'dataVolumeTotalSecondary': str(secondary_uplink + secondary_downlink) if (secondary_uplink or secondary_downlink) else ''
    }
    
    # Build row in correct order
    row = []
    for field_name in CSV_FIELD_ORDER:
        value = row_dict.get(field_name, '')
        csv_value = convert_value_to_csv_format(value)
        row.append(csv_value)
    
    return row


def convert_jsonl_to_csv(input_jsonl_path: str, output_csv_path: str) -> int:
    """
    Convert JSONL file to CSV format
    
    Args:
        input_jsonl_path: Path to input JSONL file (.jsonl or .jsonl.gz)
        output_csv_path: Path to output CSV file
        
    Returns:
        Number of records converted
        
    Raises:
        Exception: If conversion fails
    """
    import gzip
    
    record_count = 0
    
    try:
        # Determine if input is gzipped
        is_gzipped = input_jsonl_path.endswith('.gz')
        
        # Open input file
        if is_gzipped:
            input_file = gzip.open(input_jsonl_path, 'rt', encoding='utf-8')
        else:
            input_file = open(input_jsonl_path, 'r', encoding='utf-8')
        
        # Open output CSV file
        with input_file, open(output_csv_path, 'w', newline='', encoding='utf-8') as csv_file:
            writer = csv.writer(csv_file, delimiter=';', quoting=csv.QUOTE_MINIMAL)
            
            # Write header
            
            # Process each line
            for line_num, line in enumerate(input_file, 1):
                line = line.strip()
                if not line:
                    continue
                
                try:
                    # Parse JSON
                    record = json.loads(line)
                    
                    # Handle nested array format: ["recordType", {actual_data}]
                    if isinstance(record, list) and len(record) >= 2 and isinstance(record[1], dict):
                        record = record[1]  # Extract the data object
                    
                    # Convert to CSV row
                    csv_row = jsonl_record_to_csv_row(record)
                    
                    # Write row
                    writer.writerow(csv_row)
                    record_count += 1
                    
                    # Progress logging
                    if record_count % 10000 == 0:
                        logging.info(f"📊 Processed {record_count} records...")
                    
                except json.JSONDecodeError as e:
                    logging.warning(f"⚠️ Skipping invalid JSON at line {line_num}: {e}")
                    continue
                except Exception as e:
                    logging.error(f"❌ Error processing line {line_num}: {e}")
                    raise
        
        logging.info(f"✅ Successfully converted {record_count} records to CSV")
        return record_count
        
    except Exception as e:
        logging.error(f"❌ Failed to convert JSONL to CSV: {e}")
        raise