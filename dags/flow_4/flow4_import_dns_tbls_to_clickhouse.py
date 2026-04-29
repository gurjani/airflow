import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sdk import Variable

from functions.import_logic.import_files_task import dns_import_task


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=int(Variable.get('flow4_dns_tbls_retry_delay_minutes', default='5'))),
}

try:
    schedule_minutes = int(Variable.get('flow4_dns_tbls_schedule_minutes', default='5'))
    schedule_interval = pendulum.duration(minutes=schedule_minutes)
except (ValueError, TypeError):
    schedule_interval = pendulum.duration(minutes=5)

try:
    end_date_str = Variable.get('flow4_dns_tbls_end_date', default=None)
    end_date = pendulum.parse(end_date_str) if end_date_str else None
except (ValueError, TypeError):
    end_date = None

parallel_tasks = int(Variable.get('flow4_dns_tbls_parallel_tasks', default='5'))

with DAG(
    'flow4_import_dns_tbls_to_clickhouse',
    default_args=default_args,
    description='Import DNS TBLS JSON files from local storage to ClickHouse database',
    schedule=schedule_interval,
    start_date=pendulum.datetime(2024, 1, 1, tz='UTC'),
    end_date=end_date,
    catchup=False,
    tags=['dns', 'dns-tbls'],
    max_active_runs=1,
    max_active_tasks=parallel_tasks,
    dagrun_timeout=pendulum.duration(hours=2),
) as dag:

    for i in range(1, parallel_tasks + 1):
        PythonOperator(
            task_id=f'import_dns_tbls_files_{i}',
            python_callable=dns_import_task,
            execution_timeout=pendulum.duration(hours=1, minutes=30),
            op_kwargs={
                'flow_name_var': 'flow4_dns_tbls',
                'file_types_var': 'flow4_dns_tbls_file_types',
                'source_type': 'tbls',
            },
        )
