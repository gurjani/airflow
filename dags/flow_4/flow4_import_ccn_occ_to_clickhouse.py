import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.import_logic.import_files_task import ccn_occ_import_task


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow4_ccn_occ_retry_delay_minutes', default='5'))),
}

try:
    schedule_minutes = int(Variable.get("flow4_ccn_occ_schedule_minutes", default="5"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

try:
    end_date_str = Variable.get("flow4_ccn_occ_end_date", default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

dag = DAG(
    'flow4_import_ccn_occ_to_clickhouse',
    default_args=default_args,
    description='Import Ericsson CCN/OCC JSONL files to ClickHouse database',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    end_date=end_date,
    catchup=False,
    tags=['ccn_occ'],
    max_active_runs=1,
    max_active_tasks=1,
    dagrun_timeout=pendulum.duration(hours=2),
    doc_md="""# Flow4 Import Ericsson CCN/OCC to ClickHouse DAG

This DAG imports processed Ericsson CCN/OCC JSONL files to ClickHouse database.

## Configuration Variables
- `flow4_ccn_occ_file_types` - File extensions to process (default: `.jsonl,.jsonl.gz`)
- `flow4_ccn_occ_schedule_minutes` - Schedule interval in minutes (default: 5)
- `flow4_ccn_occ_retry_delay_minutes` - Retry delay in minutes (default: 5)
- `flow4_ccn_occ_end_date` - Optional end date for DAG execution
- `ccn_occ_processed_data_dir` - Directory containing processed JSONL files

## Features
- **Gzip Support:** Handles both compressed and uncompressed files
- **Streaming Import:** Direct streaming to ClickHouse for efficiency
- **Task Tracking:** Full audit trail in PostgreSQL _tasks table
- **UUID Tracking:** Each record tagged with task_id for traceability
- **Error Handling:** Failed files moved to error directory
""",
)

with dag:
    import_ccn_occ_files = PythonOperator(
        task_id='import_ccn_occ_files',
        python_callable=ccn_occ_import_task,
        execution_timeout=pendulum.duration(hours=1, minutes=30),
        op_kwargs={
            'flow_name_var': 'flow4_ccn_occ',
            'file_types_var': 'flow4_ccn_occ_file_types',
        }
    )
