import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.processing_logic.ccn_occ.ccn_occ_processor import process_ccn_occ_file

# Default arguments for the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow3_ccn_occ_retry_delay_minutes', default='5'))),
}

# Get schedule interval from variable, default to 5 minutes if not set
try:
    schedule_minutes = int(Variable.get("flow3_ccn_occ_schedule_minutes", default="5"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

# Get end date from variable, default to None if not set
try:
    end_date_str = Variable.get("flow3_ccn_occ_end_date", default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

# Get number of parallel tasks from variable, default to 10
try:
    parallel_tasks = int(Variable.get("flow3_ccn_occ_parallel_tasks", default="10"))
except (ValueError, TypeError):
    parallel_tasks = 10

with DAG(
    'flow3_convert_ccn_occ_to_json',
    default_args=default_args,
    description='Process Ericsson CCN_OCC BER-encoded CDR files to JSON format (parallel tasks)',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    end_date=end_date,
    catchup=False,
    max_active_runs=1,
    max_active_tasks=parallel_tasks,
    dagrun_timeout=pendulum.duration(hours=4),
    tags=['ccn_occ'],
    doc_md="""# Flow3 Convert CCN_OCC to JSON DAG

This DAG processes Ericsson CCN_OCC BER-encoded CDR files and converts them to JSON format (parallel tasks).

## File Format
- **Input**: BER-encoded files (*.ber, *.ber.gz)
- **Output**: Compressed JSONL files (*.json.gz)
- **ASN.1 Spec**: CCN_OCC (Ericsson Credit Control)

## Record Types
- SDPCreditControlRecord
- CreditControlRecord with UsedServiceUnits
- And other CCN/OCC credit control records

## Configuration Variables
- `flow3_ccn_occ_schedule_minutes`: Schedule interval in minutes (default: 5)
- `flow3_ccn_occ_parallel_tasks`: Number of parallel tasks (default: 10)
- `flow3_ccn_occ_max_errors_per_run`: Max errors before stopping (default: 5)
- `flow3_ccn_occ_file_patterns`: File patterns to process (default: *.ber,*.ber.gz)
- `flow3_ccn_occ_retry_delay_minutes`: Retry delay in minutes (default: 5)
- `flow3_ccn_occ_end_date`: Optional end date for DAG runs

## Directory Variables
- `ccn_occ_downloads_dir`: Input directory (default: /opt/airflow/ccn_occ_downloads)
- `ccn_occ_processed_data_dir`: Output directory (default: /opt/airflow/ccn_occ_processed_data)
- `ccn_occ_backup_dir`: Backup directory (default: /opt/airflow/ccn_occ_backup)
- `ccn_occ_mistake_dir`: Error directory (default: /opt/airflow/ccn_occ_mistake)

## Processing Features
- **Smart byte decoding**: ASCII strings, hex, and 9-byte timestamps
- **Timestamp decoding**: Converts BCD-encoded timestamps to YYYYMMDDhhmmss±ZZZZ format
- **Compression**: Outputs gzipped JSONL for efficient storage
- **Atomic locking**: Prevents duplicate processing across parallel tasks
- **Error handling**: Failed files moved to error directory
- **Backup**: Processed files backed up before source deletion
""",
) as dag:
    
    processing_tasks = []
    for i in range(1, parallel_tasks + 1):
        convert_ccn_occ_to_json = PythonOperator(
            task_id=f'convert_ccn_occ_to_json_{i}',
            python_callable=process_ccn_occ_file,
            execution_timeout=pendulum.duration(hours=3),
            op_kwargs={
                'flow_name_var': 'flow3_ccn_occ',
                'max_errors_per_run_var': 'flow3_ccn_occ_max_errors_per_run',
                'file_patterns_var': 'flow3_ccn_occ_file_patterns',
            }
        )
        processing_tasks.append(convert_ccn_occ_to_json)
