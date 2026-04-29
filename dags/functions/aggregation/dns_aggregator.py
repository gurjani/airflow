import logging
import re
from pathlib import Path

from functions.authentication.clickhouse_auth import get_clickhouse_native_client
from functions.insert_and_update.insert_operations import create_task_record
from functions.insert_and_update.record_updates import update_task_status
from sql.dns_website_ip_sql import get_create_and_insert_sql


def _load_insert_sql(task_id: int):
    """Load and parameterize CREATE/INSERT SQL for dns_website_ip.

    Mirrors the behavior of the IPFIX aggregator: ensures CREATE TABLE is
    idempotent and injects the concrete task_id into the INSERT statement.
    """
    create_sql, insert_sql = get_create_and_insert_sql()

    # Ensure CREATE TABLE is idempotent
    if create_sql:
        create_sql = re.sub(
            r"(?i)\bCREATE\s+TABLE\s+(?!IF\s+NOT\s+EXISTS)",
            "CREATE TABLE IF NOT EXISTS ",
            create_sql,
            count=1,
        )
        if not create_sql.lstrip().upper().startswith("CREATE TABLE"):
            create_sql = ""

    # Inject task_id placeholder
    if "{task_id}" not in insert_sql:
        raise ValueError("No {task_id} placeholder found in DNS aggregation SQL")

    insert_sql = insert_sql.replace("{task_id}", str(int(task_id)))
    if not insert_sql.lstrip().upper().startswith("INSERT INTO"):
        raise ValueError(
            "Parsed DNS INSERT statement does not start with INSERT INTO; verify dags/sql/dns_website_ip_sql.py",
        )

    return create_sql, insert_sql


def run_dns_aggregation_for_task(import_task_id: int, conn, file_path: Path, raise_on_error: bool = False) -> None:
    """Run DNS website/IP aggregation for a given import_task_id.

    Creates a new task row in _tasks with destination_table='dns_website_ip'
    and operation_type='aggregation', then executes the CREATE/INSERT SQL
    using ClickHouse. Errors are logged and, by default, do NOT fail the
    caller (raise_on_error=False), matching the IPFIX behavior.
    """
    # Create aggregation task record
    agg_task_id = create_task_record(conn, file_path, "dns_website_ip", operation_type="aggregation")
    update_task_status(conn, agg_task_id, "processing")

    try:
        create_sql, insert_sql = _load_insert_sql(import_task_id)
        client = get_clickhouse_native_client()
        if create_sql.strip():
            client.execute(create_sql)
        client.execute(insert_sql, settings={"insert_deduplicate": 1})
        update_task_status(conn, agg_task_id, "completed")
        logging.info(
            f"Aggregated DNS website/IP view for import_task_id={import_task_id} (aggregation task_id={agg_task_id})",
        )
    except Exception as e:  # noqa: BLE001
        logging.error(f"DNS aggregation failed for import_task_id={import_task_id}: {e}")
        update_task_status(conn, agg_task_id, "failed", error=str(e))
        if raise_on_error:
            raise
