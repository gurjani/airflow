import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator

from functions.config.dag_parse_config import get_csv_list, get_datetime, get_int
from functions.get_files_logic.get_files_task import get_files_task


def _get_pcmd_sources() -> list[str]:
    return get_csv_list("pcmd_sources", ["kts", "tbls"])


def _make_flow1_pcmd_list_dag(source: str) -> DAG:
    src = source.lower()
    src_up = src.upper()

    # Default args
    default_args = {
        'owner': 'airflow',
        'depends_on_past': False,
        'email_on_failure': False,
        'email_on_retry': False,
        'retries': 1,
        'retry_delay': pendulum.duration(minutes=get_int(f'flow1_pcmd_{src}_retry_delay_minutes', 5)),
    }

    schedule_interval = pendulum.duration(minutes=get_int(f"flow1_pcmd_{src}_schedule_minutes", 5))

    end_date = get_datetime(f"flow1_pcmd_{src}_end_date")

    dag_id = f"flow1_list_pcmd_files_{src}"

    dag = DAG(
        dag_id,
        default_args=default_args,
        description=f'Discover files from {src_up} SFTP server and store their metadata',
        schedule=schedule_interval,
        start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
        end_date=end_date,
        catchup=False,
        tags=[f"pcmd-{src}"],
        max_active_runs=1,
        max_active_tasks=1,
        dagrun_timeout=pendulum.duration(minutes=30),
        doc_md=f"""# Flow1 List Files DAG - {src_up}
This DAG discovers files from {src_up} SFTP server and stores their metadata.
Server: PCMD_{src_up}
Root Path: /data-pcmd/
""",
    )

    with dag:
        PythonOperator(
            task_id=f'list_pcmd_files_{src}',
            python_callable=get_files_task,
            op_kwargs={
                'flow_name_var': f'flow1_pcmd_{src}',
                'sftp_conn_id_var': f'flow1_pcmd_{src}_conn_id',
                'from_date_var': f'flow1_pcmd_{src}_from_date',
                'to_date_var': f'flow1_pcmd_{src}_to_date',
                'server_name': f'PCMD_{src_up}',
                'root_path': '/data-pcmd',
                'file_pattern': 'MME',
                'skip_date_filter': True,
            }
        )

    return dag


# Generate DAGs for all PCMD sources
for _src in _get_pcmd_sources():
    _dag = _make_flow1_pcmd_list_dag(_src)
    globals()[_dag.dag_id] = _dag
