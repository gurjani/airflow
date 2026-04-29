import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator

from functions.config.dag_parse_config import get_csv_list, get_datetime, get_int
from functions.copy_logic.copy_task import copy_task


def _get_pcmd_sources() -> list[str]:
    return get_csv_list("pcmd_sources", ["kts", "tbls"])


def _make_flow2_copy_pcmd_dag(source: str) -> DAG:
    src = source.lower()
    src_up = src.upper()

    default_args = {
        'owner': 'airflow',
        'depends_on_past': False,
        'email_on_failure': False,
        'email_on_retry': False,
        'retries': 1,
        'retry_delay': pendulum.duration(minutes=get_int(f'flow2_pcmd_{src}_retry_delay_minutes', 5)),
    }

    schedule_interval = pendulum.duration(minutes=get_int(f"flow2_pcmd_{src}_schedule_minutes", 5))

    end_date = get_datetime(f"flow2_pcmd_{src}_end_date")

    dag_id = f"flow2_copy_pcmd_{src}_files"

    parallel_tasks = get_int(f"flow2_pcmd_{src}_parallel_tasks", 3)

    dag = DAG(
        dag_id,
        default_args=default_args,
        description=f'Copy PCMD files from {src_up} SFTP server to local storage (parallel tasks)',
        schedule=schedule_interval,
        start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
        end_date=end_date,
        catchup=False,
        tags=[f"pcmd-{src}"],
        max_active_runs=1,
        max_active_tasks=parallel_tasks,
        dagrun_timeout=pendulum.duration(minutes=30),
        doc_md=f"""# Flow2 Copy PCMD {src_up} DAG
This DAG copies PCMD files from {src_up} SFTP server to local storage (parallel tasks).

Server: PCMD_{src_up}
Root Path: /data-pcmd/
""",
    )

    with dag:
        for i in range(1, parallel_tasks + 1):
            PythonOperator(
                task_id=f'copy_pcmd_{src}_files_{i}',
                python_callable=copy_task,
                execution_timeout=pendulum.duration(minutes=25),
                op_kwargs={
                    'flow_name_var': f'flow2_pcmd_{src}',
                    'max_files_per_run_var': f'flow2_pcmd_{src}_max_files_per_run',
                    'profile_mask_var': f'flow2_pcmd_{src}_profile_mask',
                    'use_sftp_conn_id_var': f'flow2_pcmd_{src}_sftp_conn_id',
                    'max_errors_per_run_var': f'flow2_pcmd_{src}_max_errors_per_run',
                    'server_name': f'PCMD_{src_up}',
                }
            )

    return dag


for _src in _get_pcmd_sources():
    _dag = _make_flow2_copy_pcmd_dag(_src)
    globals()[_dag.dag_id] = _dag
