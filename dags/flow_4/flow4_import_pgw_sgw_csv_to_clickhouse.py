import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.import_logic.import_files_task import pgw_sgw_csv_import_task


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow4_pgw_sgw_csv_retry_delay_minutes', default='5'))),
}

try:
    schedule_minutes = int(Variable.get("flow4_pgw_sgw_csv_schedule_minutes", default="5"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

try:
    end_date_str = Variable.get("flow4_pgw_sgw_csv_end_date", default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

dag = DAG(
    'flow4_import_pgw_sgw_csv_to_clickhouse',
    default_args=default_args,
    description='Import Nokia PGW/SGW CSV files to ClickHouse database',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    end_date=end_date,
    catchup=False,
    tags=['pgw_sgw_csv'],
    max_active_runs=1,
    max_active_tasks=1,
    dagrun_timeout=pendulum.duration(hours=2),
    doc_md="""# Flow4 Import Nokia PGW/SGW CSV to ClickHouse DAG

This DAG imports processed Nokia PGW/SGW CSV files to ClickHouse database.

## Data Source
- **Vendor:** Nokia
- **Record Types:** PGW (Packet Gateway) and SGW (Serving Gateway) CDRs
- **Format:** Flat semicolon-delimited CSV with no header
- **Compression:** Supports both `.csv` and `.csv.gz` files

## Configuration Variables
- `flow4_pgw_sgw_csv_file_types` - File extensions to process (default: `.csv,.csv.gz`)
- `flow4_pgw_sgw_csv_schedule_minutes` - Schedule interval in minutes (default: 5)
- `flow4_pgw_sgw_csv_retry_delay_minutes` - Retry delay in minutes (default: 5)
- `flow4_pgw_sgw_csv_end_date` - Optional end date for DAG execution
- `pgw_sgw_csv_processed_dir` - Directory containing processed CSV files

## Environment Variables
- `PGW_SGW_CSV_PROCESSED_DIR` - Override for processed data directory
- `CLICKHOUSE_HOST` - ClickHouse server host
- `CLICKHOUSE_NATIVE_PORT` - ClickHouse native protocol port
- `CLICKHOUSE_DATABASE` - Target ClickHouse database
- `POSTGRES_SCHEMA` - PostgreSQL schema for task tracking

## Target Table
- **ClickHouse Table:** `pgw_sgw_csv`
- **Partition By:** `toStartOfDay(import_timestamp)`
- **Order By:** `(import_timestamp, imsi, recordID, task_id)`
""",
)

with dag:
    import_pgw_csv_files = PythonOperator(
        task_id='import_pgw_sgw_csv_files',
        python_callable=pgw_sgw_csv_import_task,
        execution_timeout=pendulum.duration(hours=1, minutes=30),
        op_kwargs={
            'flow_name_var': 'flow4_pgw_sgw_csv',
            'file_types_var': 'flow4_pgw_sgw_csv_file_types',
        }
    )
