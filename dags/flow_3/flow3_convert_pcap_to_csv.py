import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.backup.backup_cleanup import cleanup_backup
from functions.processing_logic.pcap.pcap_processor import process_pcap_file

# Default arguments for the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow3_pcap_retry_delay_minutes', default='5'))),
}

# Get schedule interval from variable, default to 30 minutes if not set
try:
    schedule_minutes = int(Variable.get("flow3_pcap_schedule_minutes", default="30"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=30)

# Get end date from variable, default to None if not set
try:
    end_date_str = Variable.get("flow3_pcap_end_date", default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

parallel_tasks = int(Variable.get("flow3_pcap_parallel_tasks", default="10"))

with DAG(
    'flow3_convert_pcap_to_csv',
    default_args=default_args,
    description='Process PCAP files containing IPFIX data (parallel tasks)',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    end_date=end_date,
    catchup=False,
    max_active_runs=1,
    max_active_tasks=parallel_tasks,
    dagrun_timeout=pendulum.duration(minutes=90),
    tags=['pcap'],
    doc_md="""# Flow PCAP Processor DAG
    This DAG processes PCAP files containing IPFIX data in parallel tasks.
    """,
) as dag:
    
    processing_tasks = []
    for i in range(1, parallel_tasks + 1):
        convert_pcap_to_csv = PythonOperator(
            task_id=f'convert_pcap_to_csv_{i}',
            python_callable=process_pcap_file,
            execution_timeout=pendulum.duration(minutes=80),  # Individual task timeout
            op_kwargs={
                'flow_name_var': 'flow3_pcap',
                'progress_interval_var': 'flow3_pcap_progress_interval',
                'write_batch_size_var': 'flow3_pcap_write_batch_size',
                'check_subdirectories_var': 'flow3_pcap_check_subdirectories',
                'max_errors_per_run_var': 'flow3_pcap_max_errors_per_run',
            }
        )
        processing_tasks.append(convert_pcap_to_csv)

    cleanup_task = PythonOperator(
        task_id='cleanup_backup',
        python_callable=cleanup_backup
    )

    for task in processing_tasks:
        task >> cleanup_task