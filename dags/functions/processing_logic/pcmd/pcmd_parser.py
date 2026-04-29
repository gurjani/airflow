"""
PCMD Parser - Adapted for Airflow DAGs
Parses PCMD format with primary, secondary, and tertiary records
"""
import logging
from typing import List, Tuple, TextIO


class PCMDParser:
    """Parser for PCMD format with primary, secondary, and tertiary records"""
    
    # Constants for record lengths and positions
    PRIMARY_RECORD_LENGTH = 449
    SECONDARY_RECORD_LENGTH = 76  
    TERTIARY_RECORD_LENGTH = 52
    POSITION_NUMBER_OF_SECONDARY_RECORDS = 173
    POSITION_NUMBER_OF_TERTIARY_RECORDS = 32
    DELIMITER = ";"
    
    def get_number_of_secondary_records(self, values: List[str]) -> int:
        """Get number of secondary records"""
        try:
            if len(values) >= self.POSITION_NUMBER_OF_SECONDARY_RECORDS:
                value = values[self.POSITION_NUMBER_OF_SECONDARY_RECORDS-1]
                return int(value) if value.isdigit() else 0
            return 0
        except (IndexError, ValueError):
            return 0
    
    def get_number_of_tertiary_records(self, values: List[str], start_secondary: int) -> int:
        """Get number of tertiary records for a secondary record"""
        try:
            position = start_secondary + self.POSITION_NUMBER_OF_TERTIARY_RECORDS - 1
            if len(values) > position:
                value = values[position]
                return int(value) if value.isdigit() else 0
            return 0
        except (IndexError, ValueError):
            return 0
    
    def parse_stream(self, stream: TextIO) -> List[Tuple[List[str], List[Tuple[List[str], List[List[str]]]]]]:
        """Parse PCMD data from stream
        
        Returns:
            List of tuples containing:
            - List[str]: values for primary record
            - List[tuple]: list of secondary records, each containing:
                - List[str]: values for secondary record
                - List[List[str]]: list of values for tertiary records
        """
        records = []
        
        buffer = []
        for line in stream:
            if line.strip():  # Skip empty lines
                buffer.append(line.strip())
        
        logging.info(f"Processing {len(buffer)} PCMD records")
        
        for line_num, line in enumerate(buffer, 1):
            try:
                values = line.split(self.DELIMITER)
                
                # Process primary record
                primary_values = values[:self.PRIMARY_RECORD_LENGTH]
                
                # Process secondary records
                num_secondary = self.get_number_of_secondary_records(values)
                start_secondary = self.PRIMARY_RECORD_LENGTH
                secondary_records = []
                
                for _ in range(num_secondary):
                    # Get tertiary record count for this secondary record
                    num_tertiary = self.get_number_of_tertiary_records(values, start_secondary)
                    end_secondary = start_secondary + self.SECONDARY_RECORD_LENGTH
                    
                    # Process secondary record
                    secondary_values = values[start_secondary:end_secondary]
                    
                    # Process tertiary records
                    tertiary_records = []
                    if num_tertiary > 0:
                        start_tertiary = end_secondary
                        for _ in range(num_tertiary):
                            end_tertiary = start_tertiary + self.TERTIARY_RECORD_LENGTH
                            tertiary_values = values[start_tertiary:end_tertiary]
                            tertiary_records.append(tertiary_values)
                            start_tertiary = end_tertiary
                    
                    secondary_records.append((secondary_values, tertiary_records))
                    start_secondary = end_secondary + (num_tertiary * self.TERTIARY_RECORD_LENGTH)
                
                records.append((primary_values, secondary_records))
                
            except Exception as e:
                logging.error(f"Error parsing PCMD line {line_num}: {e}")
                continue
        
        logging.info(f"Successfully parsed {len(records)} PCMD records")
        return records
    
    def parse_stream_batched(self, stream: TextIO, batch_size: int = 1000):
        """Parse PCMD data from stream with batching to avoid memory issues
        
        Args:
            stream: Input stream to read from
            batch_size: Number of records to process in each batch (default 1000)
        
        Yields:
            Batches of parsed records to avoid loading entire file into memory
        """
        records = []
        line_num = 0
        batch_count = 0
        
        # Process stream line by line without loading entire file into memory
        for line in stream:
            if not line.strip():  # Skip empty lines
                continue
                
            line_num += 1
            try:
                values = line.strip().split(self.DELIMITER)
                
                # Process primary record
                primary_values = values[:self.PRIMARY_RECORD_LENGTH]
                
                # Process secondary records
                num_secondary = self.get_number_of_secondary_records(values)
                start_secondary = self.PRIMARY_RECORD_LENGTH
                secondary_records = []
                
                for _ in range(num_secondary):
                    # Get tertiary record count for this secondary record
                    num_tertiary = self.get_number_of_tertiary_records(values, start_secondary)
                    end_secondary = start_secondary + self.SECONDARY_RECORD_LENGTH
                    
                    # Process secondary record
                    secondary_values = values[start_secondary:end_secondary]
                    
                    # Process tertiary records
                    tertiary_records = []
                    if num_tertiary > 0:
                        start_tertiary = end_secondary
                        for _ in range(num_tertiary):
                            end_tertiary = start_tertiary + self.TERTIARY_RECORD_LENGTH
                            tertiary_values = values[start_tertiary:end_tertiary]
                            tertiary_records.append(tertiary_values)
                            start_tertiary = end_tertiary
                    
                    secondary_records.append((secondary_values, tertiary_records))
                    start_secondary = end_secondary + (num_tertiary * self.TERTIARY_RECORD_LENGTH)
                
                records.append((primary_values, secondary_records))
                
                # Check if we've reached batch size limit
                if len(records) >= batch_size:
                    batch_count += 1
                    # Only log every 50 batches to reduce spam
                    if batch_count % 50 == 0:
                        logging.info(f"📦 Processed batch {batch_count} with {len(records)} records (line {line_num})")
                    yield records  # Yield batch instead of accumulating
                    records = []  # Clear batch
                
            except Exception as e:
                logging.error(f"Error parsing PCMD line {line_num}: {e}")
                continue
        
        # Yield remaining records if any
        if records:
            batch_count += 1
            # Always log the final batch
            logging.info(f"📦 Processed final batch {batch_count} with {len(records)} records (line {line_num})")
            yield records
        
        logging.info(f"✅ Successfully parsed {line_num} PCMD records in {batch_count} batches")
