#!/usr/bin/env python3
"""
PCMD JSON import operations for ClickHouse (MME table)
Handles JSON file imports with streaming and task/site stamping
"""

import subprocess
import logging
import time
import gzip
from pathlib import Path
import os
import json


def insert_pcmd_json_data(json_file_path, table_name: str, database_name: str, task_id: str, site: str = None) -> tuple[bool, int]:
    """Bulk import JSON data into ClickHouse MME table.

    Streams the JSON file directly to ClickHouse with gzip compression,
    injects task_id and site into each JSON object on-the-fly.

    Args:
        json_file_path: Path to JSON file to import
        table_name: Target ClickHouse table name
        database_name: Target ClickHouse database name
        task_id: Task ID to inject into records
        site: Site identifier (e.g., 'kts', 'tbls') to inject into records

    Returns:
        tuple: (success: bool, row_count: int) - success status and number of rows inserted
    """
    CLICKHOUSE_HOST = os.environ["CLICKHOUSE_HOST"]
    CLICKHOUSE_PORT = int(os.environ["CLICKHOUSE_NATIVE_PORT"])
    CLICKHOUSE_USER = os.environ["CLICKHOUSE_USER"]
    CLICKHOUSE_PASSWORD = os.environ["CLICKHOUSE_PASSWORD"]

    query = f"INSERT INTO {database_name}.{table_name} FORMAT JSONEachRow"

    try:
        start_ts = time.time()
        logging.info(f"[DEBUG] Starting direct streaming import for {json_file_path}")

        # Convert to Path object if it's a string
        if isinstance(json_file_path, str):
            json_file_path = Path(json_file_path)
        
        # Verify file exists and is readable
        if not json_file_path.exists():
            logging.error(f"[ERROR] JSON file does not exist: {json_file_path}")
            return False, 0
                
        if not json_file_path.is_file():
            logging.error(f"[ERROR] Path is not a file: {json_file_path}")
            return False, 0
        
        # Check if input file is gzipped
        is_gzipped = str(json_file_path).lower().endswith('.gz')
        
        # Start ClickHouse process - it can handle gzipped input directly
        cmd = [
            "clickhouse-client",
            "--host", CLICKHOUSE_HOST,
            "--port", str(CLICKHOUSE_PORT),
            "--user", CLICKHOUSE_USER,
            "--password", CLICKHOUSE_PASSWORD,
            "--database", database_name,
            "--query", query,
            "--format_custom_escaping_rule", "Raw",
            "--input_format_parallel_parsing", "0",  # Disable parallel parsing for streaming
            "--receive_timeout", "900",              # Allow up to 15 minutes waiting for client data
            "--send_timeout", "900",                 # Allow up to 15 minutes to send data
        ]
        
        if is_gzipped:
            logging.info(f"[DEBUG] Input file is gzipped, ClickHouse will decompress automatically")
        
        logging.info(f"[DEBUG] Starting ClickHouse process for direct streaming")
        
        # Start the ClickHouse process
        process = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=False  # Use binary mode for gzip
        )
        
        rows_streamed = 0
        
        try:
            if is_gzipped:
                # For gzipped files, we can stream directly without additional compression
                # ClickHouse will handle decompression automatically
                logging.info(f"[DEBUG] Streaming gzipped file directly to ClickHouse")
                
                with gzip.open(json_file_path, 'rt', encoding='utf-8') as src:
                    # Direct access to process.stdin
                    for line_number, raw_line in enumerate(src, start=1):
                        line = raw_line.strip()
                        if not line:
                            continue
                        
                        try:
                            record = json.loads(line)
                        except json.JSONDecodeError as decode_err:
                            logging.error(f"[ERROR] Invalid JSON at line {line_number}: {decode_err}")
                            if not process.stdin.closed:
                                process.stdin.close()
                            process.terminate()
                            return False, 0

                        # Insert task_id as integer and site identifier
                        clean_record = {"task_id": int(task_id)}
                        if site:
                            clean_record["site"] = site
                        clean_record.update(record)
                        
                        try:
                            json_line = json.dumps(clean_record, ensure_ascii=False, separators=(",", ":"))
                            # Stream directly to ClickHouse (no additional compression needed)
                            try:
                                process.stdin.write((json_line + "\n").encode('utf-8'))
                                rows_streamed += 1
                            except Exception as write_err:
                                logging.error(f"[DEBUG] Write failed at row {rows_streamed}: {write_err}")
                                raise
                            
                            # Log progress for large files
                            if rows_streamed % 50000 == 0:
                                logging.info(f"[PROGRESS] Streamed {rows_streamed} rows")
                                
                        except (TypeError, ValueError, IOError) as err:
                            logging.error(f"[ERROR] Failed to stream record {line_number}: {err}")
                            if not process.stdin.closed:
                                process.stdin.close()
                            process.terminate()
                            return False, 0
                        
                        # Log first record for debugging
                        if rows_streamed == 1:
                            logging.info(f"[DEBUG] First record streamed: {json_line[:200]}...")
            else:
                # For uncompressed files, use gzip compression during streaming
                with gzip.open(process.stdin, 'wt', encoding='utf-8', compresslevel=6) as gzip_stdin:
                    logging.info(f"[DEBUG] Opening uncompressed file for streaming with compression: {json_file_path}")
                    
                    with open(json_file_path, "r", encoding="utf-8") as src:
                        logging.info(f"[DEBUG] File opened, streaming with gzip compression")
                        
                        # Process each line as a separate JSON object (JSONEachRow format)
                        for line_number, raw_line in enumerate(src, start=1):
                            line = raw_line.strip()
                            if not line:
                                continue
                            
                            try:
                                record = json.loads(line)
                            except json.JSONDecodeError as decode_err:
                                logging.error(f"[ERROR] Invalid JSON at line {line_number}: {decode_err}")
                                if not process.stdin.closed:
                                    process.stdin.close()
                                process.terminate()
                                return False, 0

                            # Insert task_id as integer and site identifier
                            clean_record = {"task_id": int(task_id)}
                            if site:
                                clean_record["site"] = site
                            clean_record.update(record)
                            
                            try:
                                json_line = json.dumps(clean_record, ensure_ascii=False, separators=(",", ":"))
                                # Stream directly to ClickHouse via gzip
                                gzip_stdin.write(json_line + "\n")
                                rows_streamed += 1
                                
                                # Log progress for large files
                                if rows_streamed % 50000 == 0:
                                    logging.info(f"[PROGRESS] Streamed {rows_streamed} rows")
                                    
                            except (TypeError, ValueError, IOError) as err:
                                logging.error(f"[ERROR] Failed to stream record {line_number}: {err}")
                                if not process.stdin.closed:
                                    process.stdin.close()
                                process.terminate()
                                return False, 0
                            
                            # Log first record for debugging
                            if rows_streamed == 1:
                                logging.info(f"[DEBUG] First record streamed: {json_line[:200]}...")
                                logging.info(f"[DEBUG] First record keys: {list(clean_record.keys())[:10]}")
                                logging.info(f"[DEBUG] Sample values: pcmd_version={clean_record.get('pcmd_version')}, pcmd_id={clean_record.get('pcmd_id')}")
                            
                            # Debug: Check stdin state periodically
                            if rows_streamed % 100000 == 0:
                                logging.info(f"[DEBUG] At {rows_streamed} rows - stdin closed: {process.stdin.closed}")
                                logging.info(f"[DEBUG] Sample record at {rows_streamed}: {json_line[:100]}...")
            
            # Close stdin to signal end of data and wait for ClickHouse process to complete
            compression_type = "pre-compressed" if is_gzipped else "streaming gzip"
            logging.info(f"[DEBUG] Finished streaming {rows_streamed} rows with {compression_type}")
            
            # Debug: Check process and stdin state before communicate
            logging.info(f"[DEBUG] Process poll result: {process.poll()}")
            logging.info(f"[DEBUG] Process stdin closed: {process.stdin.closed}")
            logging.info(f"[DEBUG] About to call process.communicate()")
                
            # Let process.communicate() handle stdin closure and wait for completion
            try:
                stdout, stderr = process.communicate(timeout=900)  # 15 minute timeout for large imports
                logging.info(f"[DEBUG] process.communicate() completed successfully")
                logging.info(f"[DEBUG] ClickHouse stdout: {stdout.decode('utf-8', errors='ignore')[:500]}")
                if stderr:
                    logging.info(f"[DEBUG] ClickHouse stderr: {stderr.decode('utf-8', errors='ignore')[:500]}")
            except subprocess.TimeoutExpired as timeout_err:
                logging.error(f"[DEBUG] process.communicate() timed out after 900s: {timeout_err}")
                process.kill()
                raise
            except Exception as comm_err:
                logging.error(f"[DEBUG] process.communicate() failed: {comm_err}")
                logging.error(f"[DEBUG] Process return code: {process.returncode}")
                try:
                    stdout, stderr = process.communicate(timeout=10)
                    logging.error(f"[DEBUG] Late stdout: {stdout.decode('utf-8', errors='ignore')[:500]}")
                    logging.error(f"[DEBUG] Late stderr: {stderr.decode('utf-8', errors='ignore')[:500]}")
                except:
                    pass
                raise
            
            # Process results
            duration = time.time() - start_ts
            
            if process.returncode != 0:
                logging.error(
                    f"[ERROR] Direct streaming import failed for {json_file_path} (rc={process.returncode}, {duration:.1f}s).\n"
                    f"clickhouse-client stderr: {stderr.decode('utf-8', errors='ignore')[:2000]}"
                )
                return False, 0
            
            logging.info(f"[OK] Direct streaming import complete for {json_file_path} in {duration:.1f}s. Rows streamed: {rows_streamed}")
                            
        except subprocess.TimeoutExpired:
            logging.error(f"[ERROR] ClickHouse process timed out after 15 minutes")
            process.kill()
            return False, 0
        except Exception as stream_err:
            logging.error(f"[ERROR] Streaming failed: {stream_err}")
            try:
                process.terminate()
            except:
                pass
            return False, 0

        # Verify rows inserted for this task_id
        row_count = rows_streamed
        try:
            # Use integer task_id for verification query (pcmd_mme uses UInt64)
            verify_cmd = [
                "clickhouse-client",
                "--host", CLICKHOUSE_HOST,
                "--port", str(CLICKHOUSE_PORT),
                "--user", CLICKHOUSE_USER,
                "--password", CLICKHOUSE_PASSWORD,
                "--database", database_name,
                "--query", f"SELECT count() FROM {table_name} WHERE task_id = {task_id}"
            ]
            verify = subprocess.run(
                verify_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
                text=True,
                encoding="utf-8",
            )
            if verify.returncode == 0:
                count_str = verify.stdout.strip()
                row_count = int(count_str)
                logging.info(f"[STATS] Rows inserted for task_id={task_id}: {row_count}")
            else:
                logging.warning(f"[WARN] Could not verify inserted rows for task_id={task_id}. stderr: {verify.stderr[:2000]}")
        except Exception as ve:
            logging.warning(f"[WARN] Verification step failed: {ve}")

        return True, row_count

    except Exception as e:
        logging.error(f"[ERROR] Bulk import failed for {json_file_path}: {e}")
        return False, 0
