import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.processing_logic.sdp.sdp_processor import process_sdp_file

# Default arguments for the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow3_sdp_retry_delay_minutes', default='5'))),
}

# Get schedule interval from variable, default to 5 minutes if not set
try:
    schedule_minutes = int(Variable.get("flow3_sdp_schedule_minutes", default="5"))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

# Get end date from variable, default to None if not set
try:
    end_date_str = Variable.get("flow3_sdp_end_date", default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

# Get number of parallel tasks from variable, default to 10
try:
    parallel_tasks = int(Variable.get("flow3_sdp_parallel_tasks", default="10"))
except (ValueError, TypeError):
    parallel_tasks = 10

with DAG(
    'flow3_convert_sdp_to_json',
    default_args=default_args,
    description='Process Ericsson SDP BER-encoded CDR files to JSON format (parallel tasks)',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    end_date=end_date,
    catchup=False,
    max_active_runs=1,
    max_active_tasks=parallel_tasks,
    dagrun_timeout=pendulum.duration(hours=4),
    tags=['sdp'],
    doc_md="""# Flow3 Convert SDP to JSON DAG

""",
) as dag:
    
    processing_tasks = []
    for i in range(1, parallel_tasks + 1):
        convert_sdp_to_json = PythonOperator(
            task_id=f'convert_sdp_to_json_{i}',
            python_callable=process_sdp_file,
            execution_timeout=pendulum.duration(hours=3),
            op_kwargs={
                'flow_name_var': 'flow3_sdp',
                'max_errors_per_run_var': 'flow3_sdp_max_errors_per_run',
                'file_patterns_var': 'flow3_sdp_file_patterns',
            }
        )
        processing_tasks.append(convert_sdp_to_json)
