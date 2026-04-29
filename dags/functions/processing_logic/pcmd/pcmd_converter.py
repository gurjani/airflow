"""
PCMD Converter - Adapted for Airflow DAGs
Converts PCMD data to JSONEachRow format with metadata
"""
import json
import logging
from typing import List, Tuple, Dict, Any
from functions.processing_logic.pcmd.pcmd_models import convert_pcmd_to_json


class PCMDConverter:
    """Converter for PCMD data to JSONEachRow format"""
    
    def __init__(self, ensure_ascii: bool = False):
        self.ensure_ascii = ensure_ascii
        self.current_file = ""
        self.raw_data_hash = None
    
    def set_file_info(self, filename: str, raw_data_hash: str = None) -> None:
        """Set current file info and raw data hash"""
        # Remove .gz extension if present
        if filename.lower().endswith('.gz'):
            filename = filename[:-3]
        self.current_file = filename
        self.raw_data_hash = raw_data_hash
    
    def convert_to_jsoneachrow(self, records: List[Tuple[List[str], List[Tuple[List[str], List[List[str]]]]]]) -> str:
        """Convert PCMD records to JSONEachRow format
        
        Args:
            records: Parsed PCMD records
            
        Returns:
            String containing JSONEachRow formatted data
        """
        if not self.current_file:
            raise ValueError("File info not set. Call set_file_info before converting.")
        
        json_lines = []
        
        for i, record in enumerate(convert_pcmd_to_json(records)):
            try:
                # Use record as-is (no metadata fields since table doesn't expect them)
                json_line = json.dumps(record, ensure_ascii=self.ensure_ascii, separators=(',', ':'))
                json_lines.append(json_line)
                if i == 0:  # Log first record structure
                    logging.info(f"First record has {len(record)} fields, arrays: secondary={len(record.get('secondary_records', []))}, tertiary={len(record.get('tertiary_records', []))}")
            except Exception as e:
                logging.error(f"Error serializing record {i}: {e}")
                logging.error(f"Record keys: {list(record.keys()) if isinstance(record, dict) else 'Not a dict'}")
                raise
        
        return '\n'.join(json_lines) + '\n'
    
    def convert_records_to_dicts(self, records: List[Tuple[List[str], List[Tuple[List[str], List[List[str]]]]]]) -> List[Dict[str, Any]]:
        """Convert PCMD records to list of dictionaries (for database insertion)
        
        Args:
            records: Parsed PCMD records
            
        Returns:
            List of dictionaries containing PCMD data with metadata
        """
        if not self.current_file:
            raise ValueError("File info not set. Call set_file_info before converting.")
        
        result = []
        
        for record in convert_pcmd_to_json(records):
            # Use record as-is (no metadata fields since table doesn't expect them)
            result.append(record)
        
        return result
    
    def convert_batch_to_jsoneachrow(self, records_batch: List[Tuple[List[str], List[Tuple[List[str], List[List[str]]]]]]) -> str:
        """Convert a batch of PCMD records to JSONEachRow format
        
        Args:
            records_batch: Batch of parsed PCMD records
            
        Returns:
            String containing JSONEachRow formatted data for this batch
        """
        if not self.current_file:
            raise ValueError("File info not set. Call set_file_info before converting.")
        
        json_lines = []
        
        for i, record in enumerate(convert_pcmd_to_json(records_batch)):
            try:
                # Use record as-is (no metadata fields since table doesn't expect them)
                json_line = json.dumps(record, ensure_ascii=self.ensure_ascii, separators=(',', ':'))
                json_lines.append(json_line)
            except Exception as e:
                logging.error(f"Error serializing record {i} in batch: {e}")
                logging.error(f"Record keys: {list(record.keys()) if isinstance(record, dict) else 'Not a dict'}")
                raise
        
        return '\n'.join(json_lines) + '\n'