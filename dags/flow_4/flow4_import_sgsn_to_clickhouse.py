import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.import_logic.import_files_task import sgsn_import_task


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow4_sgsn_retry_delay_minutes', default='5'))),
}

try:
    schedule_minutes = int(Variable.get("flow4_sgsn_schedule_minutes", default="5"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

try:
    end_date_str = Variable.get("flow4_sgsn_end_date", default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

dag = DAG(
    'flow4_import_sgsn_to_clickhouse',
    default_args=default_args,
    description='Import Nokia SGSN JSONL files to ClickHouse database',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    end_date=end_date,
    catchup=False,
    tags=['sgsn'],
    max_active_runs=1,
    max_active_tasks=1,
    dagrun_timeout=pendulum.duration(hours=2),
    doc_md="""# Flow4 Import Nokia SGSN to ClickHouse DAG

This DAG imports processed Nokia SGSN PDP Record JSONL files (converted from BER format) to ClickHouse database.

## Data Source
- **Vendor:** Nokia
- **Record Types:** SGSN PDP Records (Serving GPRS Support Node)
- **Format:** JSONL (JSON Lines) - one JSON object per line
- **Compression:** Supports both `.jsonl` and `.jsonl.gz` files

## Configuration Variables
- `flow4_sgsn_file_types` - File extensions to process (default: `.jsonl,.jsonl.gz`)
- `flow4_sgsn_schedule_minutes` - Schedule interval in minutes (default: 5)
- `flow4_sgsn_retry_delay_minutes` - Retry delay in minutes (default: 5)
- `flow4_sgsn_end_date` - Optional end date for DAG execution
- `sgsn_processed_data_dir` - Directory containing processed JSONL files

## Environment Variables
- `SGSN_PROCESSED_DIR` - Override for processed data directory (default: `/Data/airflow/dev/sgsn/processed_data`)
- `CLICKHOUSE_HOST` - ClickHouse server host
- `CLICKHOUSE_NATIVE_PORT` - ClickHouse native protocol port
- `CLICKHOUSE_DATABASE` - Target ClickHouse database
- `POSTGRES_SCHEMA` - PostgreSQL schema for task tracking

## Target Table
- **ClickHouse Table:** `sgsn_pdp_records`
- **Partition By:** `toStartOfDay(record_opening_time)`
- **Order By:** `(record_opening_time, served_imsi, charging_id)`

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
- **Chunked Streaming:** Batched inserts (1000 rows/batch) for stability
- **Task Tracking:** Full audit trail in PostgreSQL _tasks table
- **UUID Tracking:** Each record tagged with task_id for traceability
- **Error Handling:** Failed files moved to error directory
- **Field Mapping:** Automatic normalization of field names (camelCase → snake_case)
- **Data Quality:** QoS, traffic volume, and location tracking

## SGSN Record Fields
- **Identity:** served_imsi, served_imei, served_msisdn
- **Network:** sgsn_address, ggsn_address_used, routing_area, cell_identifier
- **QoS:** qos_requested, qos_negotiated
- **Traffic:** data_volume_gprs_uplink, data_volume_gprs_downlink
- **Timing:** record_opening_time, duration, change_time
- **Location:** location_area_code, routing_area, cell_identifier
""",
)

with dag:
    import_sgsn_files = PythonOperator(
        task_id='import_sgsn_files',
        python_callable=sgsn_import_task,
        execution_timeout=pendulum.duration(hours=1, minutes=30),
        op_kwargs={
            'flow_name_var': 'flow4_sgsn',
            'file_types_var': 'flow4_sgsn_file_types',
        }
    )
