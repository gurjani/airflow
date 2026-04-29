"""
PCMD Data Models - Adapted for Airflow DAGs
Converts PCMD parsed data to structured dictionaries
"""
import os
import csv
import logging
from typing import List, Dict, Any, Tuple
from collections import namedtuple


# Base classes for PCMD records
PCMDTertiary = namedtuple('PCMDTertiary', ['values'])
PCMDSecondary = namedtuple('PCMDSecondary', ['values', 'tertiary_records'])
PCMDPrimary = namedtuple('PCMDPrimary', ['values', 'secondary_records'])


def load_field_types(csv_path: str) -> List[Tuple[str, type]]:
    """Load field types from CSV file"""
    field_types = []
    try:
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                field_name = row['field_name']
                field_type = str  # Default string type
                if row['field_type'] in ('int', 'int64', 'int32', 'int16', 'int8'):
                    field_type = int
                elif row['field_type'] in ('float', 'double', 'float64', 'float32', 'float16', 'float8'):
                    field_type = float
                elif row['field_type'] == 'bool':
                    field_type = bool
                field_types.append((field_name, field_type))
    except FileNotFoundError:
        logging.warning(f"Field type file not found: {csv_path}")
    except Exception as e:
        logging.error(f"Error loading field types from {csv_path}: {e}")
    
    return field_types


def get_field_definitions():
    """Load field definitions from config files"""
    config_path = '/opt/airflow/config'
    
    # Expect PCMD field definitions under the pcmd_fields subdirectory
    primary_path = os.path.join(config_path, 'pcmd_fields', 'primary_fields.csv')
    secondary_path = os.path.join(config_path, 'pcmd_fields', 'secondary_fields.csv')
    tertiary_path = os.path.join(config_path, 'pcmd_fields', 'tertiary_fields.csv')
    
    logging.info(f"🔍 Checking for PCMD field definition files:")
    logging.info(f"  Primary: {primary_path} - Exists: {os.path.exists(primary_path)}")
    logging.info(f"  Secondary: {secondary_path} - Exists: {os.path.exists(secondary_path)}")
    logging.info(f"  Tertiary: {tertiary_path} - Exists: {os.path.exists(tertiary_path)}")
    
    if all(os.path.exists(p) for p in [primary_path, secondary_path, tertiary_path]):
        logging.info(f"✅ All PCMD field definition files found, loading...")
        primary_fields = load_field_types(primary_path)
        secondary_fields = load_field_types(secondary_path)
        tertiary_fields = load_field_types(tertiary_path)
        logging.info(f"✅ Loaded {len(primary_fields)} primary, {len(secondary_fields)} secondary, {len(tertiary_fields)} tertiary fields")
        return (primary_fields, secondary_fields, tertiary_fields)
    
    logging.error(f"❌ PCMD field definition files not found! Using empty field definitions.")
    logging.error(f"   Config path: {config_path}")
    logging.error(f"   Directory exists: {os.path.exists(config_path)}")
    if os.path.exists(config_path):
        try:
            logging.error(f"   Contents: {os.listdir(config_path)}")
        except Exception as e:
            logging.error(f"   Cannot list directory: {e}")
    return [], [], []


# Load field definitions lazily (will be loaded on first use)
_primary_fields = None
_secondary_fields = None
_tertiary_fields = None

def _ensure_fields_loaded():
    """Ensure field definitions are loaded (lazy loading)"""
    global _primary_fields, _secondary_fields, _tertiary_fields
    if _primary_fields is None:
        logging.info("🔄 Loading PCMD field definitions (first time only)...")
        _primary_fields, _secondary_fields, _tertiary_fields = get_field_definitions()
        logging.info(f"✅ Field definitions loaded: {len(_primary_fields)} primary, {len(_secondary_fields)} secondary, {len(_tertiary_fields)} tertiary")




def _convert_values_to_dict(values: List[str], field_types: List[Tuple[str, type]]) -> Dict[str, Any]:
    """Convert a list of values to a dictionary with proper field names and data types"""
    result = {}
    
    # Use actual field names from CSV config files with proper data types
    for i, (field_name, field_type) in enumerate(field_types):
        if i < len(values):
            value = values[i].strip() if values[i] else ""
            
            # Convert based on type
            if field_type == int:
                try:
                    result[field_name] = int(value) if value else None
                except ValueError:
                    result[field_name] = None
            elif field_type == float:
                try:
                    result[field_name] = float(value) if value else None
                except ValueError:
                    result[field_name] = None
            elif field_type == bool:
                result[field_name] = value.lower() in ('true', '1', 'yes') if value else None
            else:
                result[field_name] = value if value else None
        else:
            result[field_name] = None  # Pad missing fields with None
    
    return result


def tertiary_to_dict(record: PCMDTertiary) -> Dict[str, Any]:
    """Convert tertiary record to dictionary"""
    return _convert_values_to_dict(record.values, _tertiary_fields)


def secondary_to_dict(record: PCMDSecondary) -> Dict[str, Any]:
    """Convert secondary record to dictionary"""
    result = _convert_values_to_dict(record.values, _secondary_fields)
    
    if record.tertiary_records:
        result['tertiary_records'] = [
            tertiary_to_dict(PCMDTertiary(values=t_values))
            for t_values in record.tertiary_records
        ]
    
    return result


def primary_to_dict(record: PCMDPrimary) -> Dict[str, Any]:
    """Convert primary record to dictionary format"""
    _ensure_fields_loaded()
    result = _convert_values_to_dict(record.values, _primary_fields)
    
    # Process secondary records as single JSON object (not array)
    secondary_records_object = {}
    
    if record.secondary_records:
        for i, (s_values, s_tertiary) in enumerate(record.secondary_records):
            # Convert secondary record to dictionary (object) for ClickHouse JSON type
            secondary_dict = _convert_values_to_dict(s_values, _secondary_fields)
            
            # Add tertiary records as nested data within secondary record
            if s_tertiary:
                secondary_dict['tertiary_data'] = {
                    str(j): _convert_values_to_dict(t_values, _tertiary_fields)
                    for j, t_values in enumerate(s_tertiary)
                }
            
            # Use string index as key for ClickHouse JSON compatibility
            secondary_records_object[str(i)] = secondary_dict
    
    # Add secondary records as single object (ClickHouse JSON type compatible)
    result['secondary_records'] = secondary_records_object
    
    return result


def convert_pcmd_to_json(records: List[Tuple[List[str], List[Tuple[List[str], List[List[str]]]]]]) -> List[Dict[str, Any]]:
    """Convert PCMD records to JSONEachRow format
    
    Args:
        records: List of tuples containing:
            - List[str]: values for primary record
            - List[tuple]: list of secondary records, each containing:
                - List[str]: values for secondary record
                - List[List[str]]: list of values for tertiary records
    
    Returns:
        List[Dict[str, Any]]: List of dictionaries in JSONEachRow format
    """
    return [
        primary_to_dict(PCMDPrimary(values=p_values, secondary_records=s_data))
        for p_values, s_data in records
    ]