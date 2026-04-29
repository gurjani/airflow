import logging
import re
from pathlib import Path
from typing import Optional

from functions.authentication.clickhouse_auth import get_clickhouse_native_client
from functions.insert_and_update.insert_operations import create_task_record
from functions.insert_and_update.record_updates import update_task_status
from sql.ipfix_aggregate_sql import get_create_and_insert_sql


def _load_insert_sql(task_id: int):
    # Load SQL statements from code module to avoid filesystem dependency
    create_sql, insert_sql = get_create_and_insert_sql()

    # Ensure CREATE TABLE is idempotent
    if create_sql:
        create_sql = re.sub(r"(?i)\bCREATE\s+TABLE\s+(?!IF\s+NOT\s+EXISTS)", "CREATE TABLE IF NOT EXISTS ", create_sql, count=1)
        # Sanity check: only execute if it actually looks like CREATE TABLE
        if not create_sql.lstrip().upper().startswith("CREATE TABLE"):
            create_sql = ""

    # Replace {task_id} placeholder with the actual task_id
    if "{task_id}" not in insert_sql:
        raise ValueError("No {task_id} placeholder found in SQL file")

    insert_sql = insert_sql.replace("{task_id}", str(int(task_id)))
    # Sanity check: ensure we're executing an INSERT
    if not insert_sql.lstrip().upper().startswith("INSERT INTO"):
        raise ValueError("Parsed INSERT statement does not start with INSERT INTO; verify dags/sql/ipfix_aggregate.sql")

    return create_sql, insert_sql


def run_ipfix_aggregation_for_task(import_task_id: int, conn, file_path: Path, raise_on_error: bool = False) -> None:
    """Run IPFIX aggregation for a given import_task_id.

    Creates a new task row in _tasks with operation_type='aggregation' and updates
    its status using common fields. Uses import_task_id to parameterize the SQL filter.
    """
    # Create aggregation task record
    agg_task_id = create_task_record(conn, file_path, 'ipfix_flows', operation_type='aggregation')
    update_task_status(conn, agg_task_id, 'processing')

    try:
        create_sql, insert_sql = _load_insert_sql(import_task_id)
        client = get_clickhouse_native_client()
        if create_sql.strip():
            client.execute(create_sql)
        client.execute(insert_sql, settings={"insert_deduplicate": 1})
        update_task_status(conn, agg_task_id, 'completed')
        logging.info(f"Aggregated IPFIX flows for import_task_id={import_task_id} (aggregation task_id={agg_task_id})")
    except Exception as e:
        logging.error(f"Aggregation failed for import_task_id={import_task_id}: {e}")
        update_task_status(conn, agg_task_id, 'failed', error=str(e))
        if raise_on_error:
            raise
