import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator

from functions.config.dag_parse_config import get_csv_list, get_datetime, get_int
from functions.processing_logic.pcmd.pcmd_processor import process_pcmd_file


def _get_pcmd_sources() -> list[str]:
    return get_csv_list("pcmd_sources", ["kts", "tbls"])


def _make_flow3_pcmd_process_dag(source: str) -> DAG:
    src = source.lower()
    src_up = src.upper()

    default_args = {
        'owner': 'airflow',
        'depends_on_past': False,
        'email_on_failure': False,
        'email_on_retry': False,
        'retries': 1,
        'retry_delay': pendulum.duration(minutes=get_int(f'flow3_pcmd_{src}_retry_delay_minutes', 5)),
    }

    schedule_interval = pendulum.duration(minutes=get_int(f"flow3_pcmd_{src}_schedule_minutes", 5))

    end_date = get_datetime(f"flow3_pcmd_{src}_end_date")

    dag_id = f"flow3_convert_pcmd_{src}_to_json"

    parallel_tasks = get_int(f"flow3_pcmd_{src}_parallel_tasks", 10)

    dag = DAG(
        dag_id,
        default_args=default_args,
        description=f'Convert PCMD {src_up} files to JSON format (parallel tasks)',
        schedule=schedule_interval,
        start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
        end_date=end_date,
        catchup=False,
        tags=[f"pcmd-{src}"],
        max_active_runs=1,
        max_active_tasks=parallel_tasks,
        dagrun_timeout=pendulum.duration(hours=4),
        doc_md=f"""# Flow3 Convert PCMD {src_up} to JSON DAG
This DAG processes PCMD {src_up} files and converts them to JSON format (parallel tasks).

**Configuration Variables:**
- flow3_pcmd_{src}_max_files_per_run
- flow3_pcmd_{src}_max_errors_per_run
- flow3_pcmd_{src}_file_patterns
- flow3_pcmd_{src}_batch_size
""",
    )

    with dag:
        for i in range(1, parallel_tasks + 1):
            PythonOperator(
                task_id=f'process_pcmd_{src}_files_{i}',
                python_callable=process_pcmd_file,
                execution_timeout=pendulum.duration(hours=3),
                op_kwargs={
                    'flow_name_var': f'flow3_pcmd_{src}',
                    'max_errors_per_run_var': f'flow3_pcmd_{src}_max_errors_per_run',
                    'file_patterns_var': f'flow3_pcmd_{src}_file_patterns',
                    'batch_size_var': f'flow3_pcmd_{src}_batch_size',
                    'source_type': src,
                }
            )

    return dag


for _src in _get_pcmd_sources():
    _dag = _make_flow3_pcmd_process_dag(_src)
    globals()[_dag.dag_id] = _dag
