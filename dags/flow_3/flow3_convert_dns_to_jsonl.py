import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator

from functions.backup.backup_cleanup import cleanup_backup
from functions.config.dag_parse_config import get_csv_list, get_datetime, get_int
from functions.processing_logic.dns.dns_processor import process_dns_file

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': pendulum.duration(minutes=get_int('flow3_dns_retry_delay_minutes', 5)),
}

schedule_interval = pendulum.duration(minutes=get_int("flow3_dns_schedule_minutes", 30))

end_date = get_datetime("flow3_dns_end_date")


def _get_dns_sources() -> list[str]:
    return get_csv_list("dns_sources", ["kts", "tbls"])


def _make_flow3_dns_process_dag(source: str) -> DAG:
    src = source.lower()
    src_up = src.upper()

    default_args_local = {
        'owner': 'airflow',
        'depends_on_past': False,
        'email_on_failure': False,
        'email_on_retry': False,
        'retries': 1,
        'retry_delay': pendulum.duration(minutes=get_int(f'flow3_dns_{src}_retry_delay_minutes', 5)),
    }

    schedule_interval_local = pendulum.duration(minutes=get_int(f"flow3_dns_{src}_schedule_minutes", 30))

    end_date_local = get_datetime(f"flow3_dns_{src}_end_date")

    dag_id = f"flow3_convert_dns_{src}_to_jsonl"
    parallel_tasks = get_int(f"flow3_dns_{src}_parallel_tasks", 10)

    dag_local = DAG(
        dag_id,
        default_args=default_args_local,
        description=f'Process DNSTAP {src_up} files into JSONL (parallel tasks)',
        schedule=schedule_interval_local,
        start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
        end_date=end_date_local,
        catchup=False,
        max_active_runs=1,
        max_active_tasks=parallel_tasks,
        dagrun_timeout=pendulum.duration(minutes=90),
        tags=['dns', f'dnstap-{src}'],
    )

    with dag_local:
        processing_tasks: list[PythonOperator] = []

        for i in range(1, parallel_tasks + 1):
            t = PythonOperator(
                task_id=f'convert_dns_{src}_to_jsonl_{i}',
                python_callable=process_dns_file,
                execution_timeout=pendulum.duration(minutes=80),
                op_kwargs={
                    'source_type': src,
                    'flow_name_var': f'flow3_dns_{src}',
                    'progress_interval_var': f'flow3_dns_{src}_progress_interval',
                    'check_subdirectories_var': f'flow3_dns_{src}_check_subdirectories',
                    'max_errors_per_run_var': f'flow3_dns_{src}_max_errors_per_run',
                    'file_patterns_var': f'flow3_dns_{src}_file_patterns',
                }
            )
            processing_tasks.append(t)

        cleanup_task = PythonOperator(
            task_id='cleanup_backup',
            python_callable=cleanup_backup
        )

        for task in processing_tasks:
            task >> cleanup_task

    return dag_local


for _src in _get_dns_sources():
    _dag = _make_flow3_dns_process_dag(_src)
    globals()[_dag.dag_id] = _dag
