import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.get_files_logic.get_files_task import get_files_task

# Define the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow1_pcap_retry_delay_minutes', default='5'))),
}

# Get schedule interval from variable, default to 5 minutes if not set
try:
    schedule_minutes = int(Variable.get("flow1_pcap_schedule_minutes", default="5"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

# Get end date from variable, default to None if not set
try:
    end_date_str = Variable.get("flow1_pcap_end_date", default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

with DAG(
    'flow1_list_pcap_files',
    default_args=default_args,
    description='Discover files from PCAP SFTP server and store their metadata',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    end_date=end_date,
    catchup=False,
    tags=['pcap'],
    max_active_runs=1,
    max_active_tasks=1,
    dagrun_timeout=pendulum.duration(minutes=30),
    doc_md="""# Flow1 List Files DAG
    This DAG discovers files from SFTP servers and stores their metadata.
    """,
) as dag:
    
    list_pcap_files = PythonOperator(
        task_id='list_pcap_files',
        python_callable=get_files_task,
        op_kwargs={
            'flow_name_var': 'flow1_pcap',
            'sftp_conn_id_var': 'flow1_pcap_conn_id',
            'from_date_var': 'flow1_pcap_from_date',
            'to_date_var': 'flow1_pcap_to_date',
            'server_name': 'PCAP',
            'root_path': '',
        }
    )