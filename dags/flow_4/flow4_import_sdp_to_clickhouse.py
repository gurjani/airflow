import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.import_logic.import_files_task import sdp_import_task


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow4_sdp_retry_delay_minutes', default='5'))),
}

try:
    schedule_minutes = int(Variable.get("flow4_sdp_schedule_minutes", default="5"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

try:
    end_date_str = Variable.get("flow4_sdp_end_date", default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

dag = DAG(
    'flow4_import_sdp_to_clickhouse',
    default_args=default_args,
    description='Import Ericsson SDP JSONL files to ClickHouse database',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    end_date=end_date,
    catchup=False,
    tags=['sdp'],
    max_active_runs=1,
    max_active_tasks=1,
    dagrun_timeout=pendulum.duration(hours=2),
    doc_md="""# Flow4 Import Ericsson SDP to ClickHouse DAG

This DAG imports processed Ericsson SDP JSONL files (converted from ASN.1 format) to ClickHouse database.

## Data Source
- **Vendor:** Ericsson
- **System:** SDP (Service Data Point)
- **Record Types:** 
  - cdrFileControlBlock - File metadata
  - accountAdjustment - Account balance adjustments, refills, offers
  - timeBasedActions - Time-based offer activations
- **Format:** JSONL (JSON Lines) - one JSON array per line: ["recordType", {data}]
- **Compression:** Supports both `.jsonl` and `.jsonl.gz` files

## Configuration Variables
- `flow4_sdp_file_types` - File extensions to process (default: `.jsonl,.jsonl.gz`)
- `flow4_sdp_schedule_minutes` - Schedule interval in minutes (default: 5)
- `flow4_sdp_retry_delay_minutes` - Retry delay in minutes (default: 5)
- `flow4_sdp_end_date` - Optional end date for DAG execution
- `sdp_processed_data_dir` - Directory containing processed JSONL files

## Environment Variables
- `SDP_PROCESSED_DIR` - Override for processed data directory (default: `/opt/airflow/processed_data_dev_sdp`)
- `CLICKHOUSE_HOST` - ClickHouse server host
- `CLICKHOUSE_NATIVE_PORT` - ClickHouse native protocol port
- `CLICKHOUSE_DATABASE` - Target ClickHouse database
- `POSTGRES_SCHEMA` - PostgreSQL schema for task tracking

## Target Table
- **ClickHouse Table:** `sdp_records`
- **Partition By:** `toStartOfDay(import_timestamp)`
- **Order By:** `(import_timestamp, sdp_id, account_number)`

## Processing Flow
1. Scan processed_data directory for JSONL files
2. Check if file already imported (via PostgreSQL _tasks table)
3. Create task record in PostgreSQL
4. Stream JSONL data to ClickHouse with task_id injection
5. Update task status and row count
6. Delete successfully imported files
7. Move failed files to error directory

## Features
- **Gzip Support:** Handles both compressed and uncompressed files
- **Streaming Import:** Direct streaming to ClickHouse for efficiency
- **Task Tracking:** Full audit trail in PostgreSQL _tasks table
- **UUID Tracking:** Each record tagged with task_id for traceability
- **Error Handling:** Failed files moved to error directory
- **Progress Logging:** Real-time progress updates every 1,000 records
- **Flexible Schema:** Stores full record_data as JSON plus extracted common fields
""",
)

with dag:
    import_sdp_files = PythonOperator(
        task_id='import_sdp_files',
        python_callable=sdp_import_task,
        execution_timeout=pendulum.duration(hours=1, minutes=30),
        op_kwargs={
            'flow_name_var': 'flow4_sdp',
            'file_types_var': 'flow4_sdp_file_types',
        }
    )
