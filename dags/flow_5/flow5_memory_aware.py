import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.memory_aware_logic.control_dags import dag_controller

# Default arguments for the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=5),
}

try:
    schedule_minutes = int(Variable.get('flow5_schedule_minutes', default='15'))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=15)

# Create the DAG
with DAG(
    'flow5_controller',
    default_args=default_args,
    description='Controls processor DAGs based on availible memory',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    catchup=False,
    max_active_runs=1,
    max_active_tasks=1,
    tags=['memory'],
    doc_md="""# Flow5 Controller memory-aware DAG
    This DAG controls the processor DAGs based on availible memory.
    """,
) as dag:

    # Create the disk monitoring task
    disk_monitor_task = PythonOperator(
        task_id='monitor_disk',
        python_callable=dag_controller,
        op_kwargs={
            'flow_name_var': 'flow5',
            'disk_path_to_monitor_var': 'flow5_disk_path_to_monitor',
            'min_disk_gb_var': 'flow5_min_disk_gb',
        }
    )