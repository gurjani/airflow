import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator

from functions.config.dag_parse_config import get_csv_list, get_datetime, get_int
from functions.import_logic.import_files_task import pcmd_import_task


def _get_pcmd_sources() -> list[str]:
    return get_csv_list("pcmd_sources", ["kts", "tbls"])


def _make_flow4_pcmd_import_dag(source: str) -> DAG:
    src = source.lower()
    src_up = src.upper()

    default_args = {
        'owner': 'airflow',
        'depends_on_past': False,
        'email_on_failure': False,
        'email_on_retry': False,
        'retries': 1,
        'retry_delay': pendulum.duration(minutes=get_int(f'flow4_pcmd_{src}_retry_delay_minutes', 5)),
    }

    schedule_interval = pendulum.duration(minutes=get_int(f"flow4_pcmd_{src}_schedule_minutes", 5))

    end_date = get_datetime(f"flow4_pcmd_{src}_end_date")

    dag_id = f"flow4_import_pcmd_{src}_to_clickhouse"

    parallel_tasks = get_int(f"flow4_pcmd_{src}_parallel_tasks", 1)

    dag = DAG(
        dag_id,
        default_args=default_args,
        description=f'Import PCMD {src_up} JSON files to ClickHouse database',
        schedule=schedule_interval,
        start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
        end_date=end_date,
        catchup=False,
        tags=[f"pcmd-kts", "pcmd-tbls"],
        max_active_runs=1,
        max_active_tasks=parallel_tasks,
        dagrun_timeout=pendulum.duration(hours=2),
        doc_md=f"""# Flow4 Import PCMD {src_up} to ClickHouse DAG
This DAG imports processed PCMD {src_up} JSON files to ClickHouse database.

**Configuration Variables:**
- flow4_pcmd_{src}_file_types
- flow4_pcmd_{src}_max_files_per_run
- flow4_pcmd_{src}_batch_size
""",
    )

    with dag:
        for i in range(1, parallel_tasks + 1):
            PythonOperator(
                task_id=f'import_pcmd_{src}_files_{i}',
                python_callable=pcmd_import_task,
                execution_timeout=pendulum.duration(hours=1, minutes=30),
                op_kwargs={
                    'flow_name_var': f'flow4_pcmd_{src}',
                    'file_types_var': f'flow4_pcmd_{src}_file_types',
                    'source_type': src,
                }
            )

    return dag


for _src in _get_pcmd_sources():
    _dag = _make_flow4_pcmd_import_dag(_src)
    globals()[_dag.dag_id] = _dag
