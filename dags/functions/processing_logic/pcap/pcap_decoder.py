import struct
from datetime import datetime
import os
from .ipfix_decoder import IPFIXDecoder
import gzip
from airflow.sdk import Variable

def _process_packet_buffer(packet_buffer: list, decoder: IPFIXDecoder, filename: str, total_size: int, udp_layer) -> int:
    """
    Processes packet buffer for improved performance.
 
    Args:
        packet_buffer (list): List of packets to process
        decoder (IPFIXDecoder): IPFIX decoder instance
        filename (str): Name of the file being processed
        total_size (int): Total file size
        udp_layer: UDP layer class from scapy, injected to avoid top-level import
 
    Returns:
        int: Number of processed packets
    """
    processed_packets = 0
 
    for packet_data in packet_buffer:
        packet = packet_data['packet']
        current_pos = packet_data['current_pos']
 
        payload = bytes(packet[udp_layer].payload)
 
        # Parse IPFIX header
        try:
            version = struct.unpack('!H', payload[0:2])[0]
            if version != 10:  # IPFIX version must be 10
                continue
            length = struct.unpack('!H', payload[2:4])[0]
            export_time = struct.unpack('!L', payload[4:8])[0]
            sequence_number = struct.unpack('!L', payload[8:12])[0]
            observation_domain_id = struct.unpack('!L', payload[12:16])[0]
         
            header_info = {
                'exportTime': datetime.fromtimestamp(export_time).strftime('%Y-%m-%d %H:%M:%S'),
                'sequenceId': sequence_number,
                'observationDomainId': observation_domain_id,
                'current_pos': current_pos,
                'total_size': total_size,
                'filename': filename
            }

            offset = 16
            while offset < length:
                set_id = struct.unpack('!H', payload[offset:offset+2])[0]
                set_length = struct.unpack('!H', payload[offset+2:offset+4])[0]

                if set_id == 2:  # Template Set
                    offset = decoder.decode_template_set(payload, offset + 4)
                elif set_id >= 256:  # Data Set
                    offset = decoder.decode_data_set(set_id, payload, offset + 4, set_length - 4, header_info)
                else:
                    offset += set_length
                 
            processed_packets += 1
         
        except (struct.error, IndexError) as e:
            # Skip corrupted packets
            print(f"Warning: Skipping corrupted packet in {filename}: {e}")
            continue
 
    return processed_packets

def decode_pcap(pcap_file: str, output_csv: str, context: dict) -> bool:
    """
    Decodes PCAP file containing IPFIX data.
 
    Args:
        pcap_file (str): Path to input PCAP file
        output_csv (str): Path to output CSV file
        context (dict): Airflow context dictionary
        buffer_size (int, optional): Buffer size for file reading (in bytes)
        buffer_size (int, optional): Buffer size for file reading (in bytes)
    """
    # Lazy imports to avoid heavy deps at module import time
    from scapy.layers.inet import UDP as _UDP
    from scapy.utils import PcapReader as _PcapReader
    try:
        write_batch_size = int(Variable.get(context.get('write_batch_size_var'), default=250000))
    except Exception:
        write_batch_size = 250000
    try:
        progress_interval = int(Variable.get(context.get('progress_interval_var'), default=500000))
    except Exception:
        progress_interval = 500000

    buffer_size=8*1024*1024
    decoder = IPFIXDecoder()
    decoder.write_batch_size = write_batch_size
    decoder.progress_interval = progress_interval

    # Get total file size and filename
    total_size = os.path.getsize(pcap_file)
    filename = os.path.basename(pcap_file)
    processed_count = 0
    packet_buffer = []

    # Open file with buffering, handle .gz files
    if pcap_file.endswith('.gz'):
        open_func = lambda: gzip.open(pcap_file, 'rb')
    else:
        open_func = lambda: open(pcap_file, 'rb', buffering=buffer_size)

    with open_func() as f:
        with _PcapReader(f) as pcap:
            for packet in pcap:
                current_pos = f.tell() if hasattr(f, 'tell') else 0

                if _UDP in packet and packet[_UDP].dport == 4739:  # IPFIX port
                    # Add packet to buffer for batch processing
                    packet_buffer.append({
                        'packet': packet,
                        'current_pos': current_pos
                    })
                 
                    # Process buffer when it fills up
                    if len(packet_buffer) >= progress_interval:
                        processed_count += _process_packet_buffer(packet_buffer, decoder, filename, total_size, _UDP)
                        packet_buffer.clear()
                     
                        # Save data periodically
                        if processed_count % write_batch_size == 0:
                            decoder.save_to_csv(output_csv, append=os.path.exists(output_csv))
           
            # Process remaining packets in buffer
            if packet_buffer:
                processed_count += _process_packet_buffer(packet_buffer, decoder, filename, total_size, _UDP)
                 
    # Save any remaining records
    decoder.save_to_csv(output_csv, append=os.path.exists(output_csv))
 
    print(f"[{filename}] Complete: {decoder.template_count} templates, {processed_count:,d} packets, {decoder.processed_count:,d} records processed")
    return True