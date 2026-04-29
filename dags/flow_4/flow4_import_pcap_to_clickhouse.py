import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.import_logic.import_files_task import pcap_import_task

# Define the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow4_pcap_retry_delay_minutes', default='5'))),
}

# Get schedule interval from variable, default to 5 minutes if not set
try:
    schedule_minutes = int(Variable.get("flow4_pcap_schedule_minutes", default="5"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

with DAG(
    'flow4_import_pcap_to_clickhouse',
    default_args=default_args,
    description='Import PCAP files from local storage to database',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    catchup=False,
    tags=['pcap'],
    max_active_runs=1,
    max_active_tasks=1,
    dagrun_timeout=pendulum.duration(minutes=30),
    doc_md="""# Flow4 Import PCAP to ClickHouse DAG
    This DAG imports PCAP files from local storage to database.
    """,
) as dag:
    
    import_files = PythonOperator(
        task_id='import_pcap_files',
        python_callable=pcap_import_task,
        op_kwargs={
                'flow_name_var': 'flow4_pcap',
                'file_types_var': 'flow4_pcap_file_types',
            }
    )
