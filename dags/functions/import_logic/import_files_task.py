import logging
from functions.import_logic.import_processor import process_pcap_import_files, setup_import_environment, process_pcmd_import_files, setup_pcmd_import_environment
from functions.import_logic.import_processor import process_dns_import_files, setup_dns_import_environment
from functions.directory_stuff.directory_management import ensure_pcap_processed_data_exists
from functions.directory_stuff.directory_management import ensure_dns_processed_data_exists_for
from airflow.sdk import Variable
import os

def pcap_import_task(**context):
    """Task to import files"""
    try:
        # Setup environment
        conn, clickhouse_database = setup_import_environment()
        
        # Get task name from Airflow context
        task_name = context.get('task', {}).task_id if hasattr(context.get('task', {}), 'task_id') else None
        
        try:
            file_types = Variable.get(context.get('file_types_var'), default=".csv,.csv.gz").split(',')
            file_types = [ft.strip() for ft in file_types if ft.strip()]
            logging.info(f"📄 Importing file types: {', '.join(file_types)}")
            processed_data_dir = ensure_pcap_processed_data_exists()
        except Exception as e:
            logging.error(f"❌ Error getting import configuration: {e}")
            raise 
        
        # Process files
        process_pcap_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name=task_name)
            
    except Exception as e:
        logging.error(f"❌ Error in import_task: {e}")
        raise

def pcmd_import_task(**context):
    """Task to import PCMD JSON files to MME table"""
    try:
        # Setup PCMD environment
        conn, clickhouse_database = setup_pcmd_import_environment()
        
        # Get task name from Airflow context
        task_name = context.get('task', {}).task_id if hasattr(context.get('task', {}), 'task_id') else None
        
        try:
            # Get flow name and optional explicit source_type
            flow_name_var = context.get('flow_name_var', 'flow4_pcmd_kts')
            flow_name = Variable.get(flow_name_var, default=flow_name_var)
            source_type = (context.get('source_type') or '').strip().lower()

            if not source_type:
                # Backward-compatible heuristic from flow name
                low = flow_name.lower()
                if 'kts' in low:
                    source_type = 'kts'
                elif 'tbls' in low:
                    source_type = 'tbls'
                else:
                    raise ValueError(f"Unknown PCMD source in flow name: {flow_name}")

            # Determine destination table with source suffix to separate KTS/TBLS in _tasks table
            # All PCMD sources still import into the same ClickHouse table (pcmd_mme)
            # but use different destination_table values for tracking in _tasks
            destination_table = f'pcmd_mme_{source_type}'

            # Resolve processed data dir via ENV first, then Airflow Variable, then container-default
            processed_data_dir_var = os.environ.get(f'PCMD_{source_type.upper()}_PROCESSED_DIR')
            if not processed_data_dir_var:
                processed_data_dir_var = Variable.get(
                    f'pcmd_{source_type}_processed_data_dir',
                    default=None
                )
            # Final fallback aligns with docker-compose mounts
            if not processed_data_dir_var:
                processed_data_dir_var = f"/opt/airflow/processed_data_dev_pcmd_{source_type}"

            from pathlib import Path
            processed_data_dir = Path(processed_data_dir_var)

            # Get file types (default to JSON files)
            file_types_var = context.get('file_types_var', f'{flow_name}_file_types')
            file_types = Variable.get(file_types_var, default=".json,.json.gz").split(',')
            file_types = [ft.strip() for ft in file_types if ft.strip()]
            logging.info(f"📄 Importing PCMD file types: {', '.join(file_types)} to table: {destination_table} (source={source_type})")
            
        except Exception as e:
            logging.error(f"❌ Error getting PCMD import configuration: {e}")
            raise 
        
        # Process PCMD files
        process_pcmd_import_files(conn, file_types, processed_data_dir, clickhouse_database, destination_table, task_name=task_name)
            
    except Exception as e:
        logging.error(f"❌ Error in pcmd_import_task: {e}")
        raise


def dns_import_task(**context):
    try:
        conn, clickhouse_database = setup_dns_import_environment()

        # Get task name from Airflow context
        task_name = context.get('task', {}).task_id if hasattr(context.get('task', {}), 'task_id') else None

        try:
            flow_name_var = context.get('flow_name_var', 'flow4_dns_kts')
            flow_name = Variable.get(flow_name_var, default=flow_name_var)
            source_type = (context.get('source_type') or '').strip().lower()

            if not source_type:
                low = flow_name.lower()
                if 'kts' in low:
                    source_type = 'kts'
                elif 'tbls' in low:
                    source_type = 'tbls'
                else:
                    raise ValueError(f"Unknown DNS source in flow name: {flow_name}")

            processed_data_dir = ensure_dns_processed_data_exists_for(source_type)

            file_types_var = context.get('file_types_var', f'{flow_name}_file_types')
            default_file_types = ".jsonl,.jsonl.gz" if source_type == 'kts' else ".json,.json.gz"
            file_types = Variable.get(file_types_var, default=default_file_types).split(',')
            file_types = [ft.strip() for ft in file_types if ft.strip()]

            logging.info(
                f"📄 Importing DNS file types: {', '.join(file_types)} to table: dns (source={source_type})"
            )
        except Exception as e:
            logging.error(f"❌ Error getting DNS import configuration: {e}")
            raise

        process_dns_import_files(conn, file_types, processed_data_dir, clickhouse_database, site=source_type, task_name=task_name)

    except Exception as e:
        logging.error(f"❌ Error in dns_import_task: {e}")
        raise


def pgw_import_task(**context):
    """Task to import Nokia PGW/SGW JSONL files to pgw_sgw table"""
    try:
        # Import here to avoid circular dependencies
        from functions.import_logic.import_processor import setup_pgw_import_environment, process_pgw_import_files
        
        # Setup PGW environment
        conn, clickhouse_database = setup_pgw_import_environment()
        
        # Get task name from Airflow context
        task_name = context.get('task', {}).task_id if hasattr(context.get('task', {}), 'task_id') else None
        
        try:
            # Get configuration from context
            flow_name_var = context.get('flow_name_var', 'flow4_pgw_sgw')
            flow_name = Variable.get(flow_name_var, default=flow_name_var)
            
            # Resolve processed data directory
            # Priority: ENV variable > Airflow Variable > default
            processed_data_dir_var = os.environ.get('PGW_SGW_JSONL_PROCESSED_DIR')
            if not processed_data_dir_var:
                processed_data_dir_var = Variable.get(
                    'pgw_sgw_jsonl_processed_data_dir',
                    default=None
                )
            # Final fallback
            if not processed_data_dir_var:
                processed_data_dir_var = "/Data/airflow/dev/pgw_sgw_jsonl/processed_data"
            
            from pathlib import Path
            processed_data_dir = Path(processed_data_dir_var)
            
            # Get file types (default to JSONL files)
            file_types_var = context.get('file_types_var', f'{flow_name}_file_types')
            file_types = Variable.get(file_types_var, default=".jsonl,.jsonl.gz").split(',')
            file_types = [ft.strip() for ft in file_types if ft.strip()]
            
            logging.info(f"📄 Importing PGW/SGW file types: {', '.join(file_types)} from {processed_data_dir}")
            
        except Exception as e:
            logging.error(f"❌ Error getting PGW import configuration: {e}")
            raise 
        
        # Process PGW files
        process_pgw_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name=task_name)
            
    except Exception as e:
        logging.error(f"❌ Error in pgw_import_task: {e}")
        raise


def pgw_sgw_csv_import_task(**context):
    """Task to import Nokia PGW/SGW CSV files to pgw_sgw_csv table"""
    try:
        # Import here to avoid circular dependencies
        from functions.import_logic.import_processor import setup_pgw_sgw_csv_import_environment, process_pgw_sgw_csv_import_files

        # Setup PGW/SGW CSV environment
        conn, clickhouse_database = setup_pgw_sgw_csv_import_environment()

        # Get task name from Airflow context
        task_name = context.get('task', {}).task_id if hasattr(context.get('task', {}), 'task_id') else None

        try:
            # Get configuration from context
            flow_name_var = context.get('flow_name_var', 'flow4_pgw_sgw_csv')
            flow_name = Variable.get(flow_name_var, default=flow_name_var)

            # Resolve processed data directory
            # Priority: ENV variable > Airflow Variable > default
            processed_data_dir_var = os.environ.get('PGW_SGW_CSV_PROCESSED_DIR')
            if not processed_data_dir_var:
                processed_data_dir_var = Variable.get(
                    'pgw_sgw_csv_processed_dir',
                    default=None
                )
            # Final fallback
            if not processed_data_dir_var:
                processed_data_dir_var = "/opt/airflow/processed_data_dev_pgw_sgw_csv"

            from pathlib import Path
            processed_data_dir = Path(processed_data_dir_var)

            # Get file types (default to CSV files)
            file_types_var = context.get('file_types_var', f'{flow_name}_file_types')
            file_types = Variable.get(file_types_var, default=".csv,.csv.gz").split(',')
            file_types = [ft.strip() for ft in file_types if ft.strip()]

            logging.info(f"рџ“„ Importing PGW/SGW CSV file types: {', '.join(file_types)} from {processed_data_dir}")

        except Exception as e:
            logging.error(f"вќЊ Error getting PGW/SGW CSV import configuration: {e}")
            raise

        # Process PGW/SGW CSV files
        process_pgw_sgw_csv_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name=task_name)

    except Exception as e:
        logging.error(f"вќЊ Error in pgw_sgw_csv_import_task: {e}")
        raise


def sgsn_import_task(**context):
    """Task to import Nokia SGSN JSONL files to sgsn_pdp_records table"""
    try:
        # Import here to avoid circular dependencies
        from functions.import_logic.import_processor import setup_sgsn_import_environment, process_sgsn_import_files
        
        # Setup SGSN environment
        conn, clickhouse_database = setup_sgsn_import_environment()
        
        # Get task name from Airflow context
        task_name = context.get('task', {}).task_id if hasattr(context.get('task', {}), 'task_id') else None
        
        try:
            # Get configuration from context
            flow_name_var = context.get('flow_name_var', 'flow4_sgsn')
            flow_name = Variable.get(flow_name_var, default=flow_name_var)
            
            # Resolve processed data directory
            # Priority: ENV variable > Airflow Variable > default
            processed_data_dir_var = os.environ.get('SGSN_PROCESSED_DIR')
            if not processed_data_dir_var:
                processed_data_dir_var = Variable.get(
                    'sgsn_processed_data_dir',
                    default=None
                )
            # Final fallback
            if not processed_data_dir_var:
                processed_data_dir_var = "/Data/airflow/dev/sgsn/processed_data"
            
            from pathlib import Path
            processed_data_dir = Path(processed_data_dir_var)
            
            # Get file types (default to JSONL files)
            file_types_var = context.get('file_types_var', f'{flow_name}_file_types')
            file_types = Variable.get(file_types_var, default=".jsonl,.jsonl.gz").split(',')
            file_types = [ft.strip() for ft in file_types if ft.strip()]
            
            logging.info(f"📄 Importing SGSN file types: {', '.join(file_types)} from {processed_data_dir}")
            
        except Exception as e:
            logging.error(f"❌ Error getting SGSN import configuration: {e}")
            raise 
        
        # Process SGSN files
        process_sgsn_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name=task_name)
            
    except Exception as e:
        logging.error(f"❌ Error in sgsn_import_task: {e}")
        raise


def sdp_import_task(**context):
    """Task to import Ericsson SDP JSONL files to sdp_records table"""
    try:
        # Import here to avoid circular dependencies
        from functions.import_logic.import_processor import setup_sdp_import_environment, process_sdp_import_files
        
        # Setup SDP environment
        conn, clickhouse_database = setup_sdp_import_environment()
        
        # Get task name from Airflow context
        task_name = context.get('task', {}).task_id if hasattr(context.get('task', {}), 'task_id') else None
        
        try:
            # Get configuration from context
            flow_name_var = context.get('flow_name_var', 'flow4_sdp')
            flow_name = Variable.get(flow_name_var, default=flow_name_var)
            
            # Resolve processed data directory
            # Priority: ENV variable > Airflow Variable > default
            processed_data_dir_var = os.environ.get('SDP_PROCESSED_DIR')
            if not processed_data_dir_var:
                processed_data_dir_var = Variable.get(
                    'sdp_processed_data_dir',
                    default=None
                )
            # Final fallback
            if not processed_data_dir_var:
                processed_data_dir_var = "/opt/airflow/processed_data_dev_sdp"
            
            from pathlib import Path
            processed_data_dir = Path(processed_data_dir_var)
            
            # Get file types (default to JSONL files)
            file_types_var = context.get('file_types_var', f'{flow_name}_file_types')
            file_types = Variable.get(file_types_var, default=".jsonl,.jsonl.gz").split(',')
            file_types = [ft.strip() for ft in file_types if ft.strip()]
            
            logging.info(f"📄 Importing SDP file types: {', '.join(file_types)} from {processed_data_dir}")
            
        except Exception as e:
            logging.error(f"❌ Error getting SDP import configuration: {e}")
            raise 
        
        # Process SDP files
        process_sdp_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name=task_name)
            
    except Exception as e:
        logging.error(f"❌ Error in sdp_import_task: {e}")
        raise


def ccn_occ_import_task(**context):
    """Task to import Ericsson CCN/OCC JSONL files to ccn_occ_records table"""
    try:
        # Import here to avoid circular dependencies
        from functions.import_logic.import_processor import setup_ccn_occ_import_environment, process_ccn_occ_import_files
        
        # Setup CCN/OCC environment
        conn, clickhouse_database = setup_ccn_occ_import_environment()
        
        # Get task name from Airflow context
        task_name = context.get('task', {}).task_id if hasattr(context.get('task', {}), 'task_id') else None
        
        try:
            # Get configuration from context
            flow_name_var = context.get('flow_name_var', 'flow4_ccn_occ')
            flow_name = Variable.get(flow_name_var, default=flow_name_var)
            
            # Resolve processed data directory
            # Priority: ENV variable > Airflow Variable > default
            processed_data_dir_var = os.environ.get('CCN_OCC_PROCESSED_DIR')
            if not processed_data_dir_var:
                processed_data_dir_var = Variable.get(
                    'ccn_occ_processed_data_dir',
                    default=None
                )
            # Final fallback
            if not processed_data_dir_var:
                processed_data_dir_var = "/opt/airflow/processed_data_dev_ccn_occ"
            
            from pathlib import Path
            processed_data_dir = Path(processed_data_dir_var)
            
            # Get file types (default to JSONL files)
            file_types_var = context.get('file_types_var', f'{flow_name}_file_types')
            file_types = Variable.get(file_types_var, default=".jsonl,.jsonl.gz").split(',')
            file_types = [ft.strip() for ft in file_types if ft.strip()]
            
            logging.info(f"📄 Importing CCN/OCC file types: {', '.join(file_types)} from {processed_data_dir}")
            
        except Exception as e:
            logging.error(f"❌ Error getting CCN/OCC import configuration: {e}")
            raise 
        
        # Process CCN/OCC files
        process_ccn_occ_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name=task_name)
            
    except Exception as e:
        logging.error(f"❌ Error in ccn_occ_import_task: {e}")
        raise


def air_import_task(**context):
    """Task to import Ericsson AIR JSONL files to air_records table"""
    try:
        # Import here to avoid circular dependencies
        from functions.import_logic.import_processor import setup_air_import_environment, process_air_import_files
        
        # Setup AIR environment
        conn, clickhouse_database = setup_air_import_environment()
        
        # Get task name from Airflow context
        task_name = context.get('task', {}).task_id if hasattr(context.get('task', {}), 'task_id') else None
        
        try:
            # Get configuration from context
            flow_name_var = context.get('flow_name_var', 'flow4_air')
            flow_name = Variable.get(flow_name_var, default=flow_name_var)
            
            # Resolve processed data directory
            # Priority: ENV variable > Airflow Variable > default
            processed_data_dir_var = os.environ.get('AIR_PROCESSED_DIR')
            if not processed_data_dir_var:
                processed_data_dir_var = Variable.get(
                    'air_processed_data_dir',
                    default=None
                )
            # Final fallback
            if not processed_data_dir_var:
                processed_data_dir_var = "/opt/airflow/processed_data_dev_air"
            
            from pathlib import Path
            processed_data_dir = Path(processed_data_dir_var)
            
            # Get file types (default to JSONL files)
            file_types_var = context.get('file_types_var', f'{flow_name}_file_types')
            file_types = Variable.get(file_types_var, default=".jsonl,.jsonl.gz").split(',')
            file_types = [ft.strip() for ft in file_types if ft.strip()]
            
            logging.info(f"📄 Importing AIR file types: {', '.join(file_types)} from {processed_data_dir}")
            
        except Exception as e:
            logging.error(f"❌ Error getting AIR import configuration: {e}")
            raise 
        
        # Process AIR files
        process_air_import_files(conn, file_types, processed_data_dir, clickhouse_database, task_name=task_name)
            
    except Exception as e:
        logging.error(f"❌ Error in air_import_task: {e}")
        raise
