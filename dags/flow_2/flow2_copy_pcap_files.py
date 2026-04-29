import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.copy_logic.copy_task import copy_task

# Define the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow2_pcap_retry_delay_minutes', default='5'))),
}

# Get schedule interval from variable, default to 5 minutes if not set
try:
    schedule_minutes = int(Variable.get("flow2_pcap_schedule_minutes", default="5"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

# Get end date from variable, default to None if not set
try:
    end_date_str = Variable.get("flow2_pcap_end_date", default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

parallel_tasks = int(Variable.get("flow2_pcap_parallel_tasks", default="3"))

with DAG(
    'flow2_copy_pcap_files',
    default_args=default_args,
    description='Copy PCAP files from SFTP to local storage (parallel tasks)',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    end_date=end_date,
    catchup=False,
    tags=['pcap'],
    max_active_runs=1,
    max_active_tasks=parallel_tasks,
    dagrun_timeout=pendulum.duration(minutes=30),
    doc_md="""# Flow2 Copy PCAP DAG
    This DAG copies PCAP files from SFTP to local storage (parallel tasks).
    """,
) as dag:

    copy_tasks = []
    for i in range(1, parallel_tasks + 1):
        copy_files = PythonOperator(
            task_id=f'copy_files_{i}',
            python_callable=copy_task,
            execution_timeout=pendulum.duration(minutes=25),  # Individual task timeout
            op_kwargs={
                'flow_name_var': 'flow2_pcap',
                'max_files_per_run_var': 'flow2_pcap_max_files_per_run',
                'profile_mask_var': 'flow2_pcap_profile_mask',
                'use_sftp_conn_id_var': 'flow2_pcap_sftp_conn_id',
                'max_errors_per_run_var': 'flow2_pcap_max_errors_per_run',
                'server_name': 'PCAP',
            }
        )
        copy_tasks.append(copy_files)