import os


def get_create_and_insert_sql():
    """Return CREATE TABLE and parameterized INSERT SQL for dns_website_ip.

    The INSERT statement expects a `{task_id}` placeholder which will be
    replaced by the aggregator code, mirroring the ipfix_flows pattern.
    """
    database_name = os.environ.get("CLICKHOUSE_DATABASE", "datalake_prod")

    create_sql = f"""
CREATE TABLE {{database_name}}.dns_website_ip
(
    `event_time`       DateTime64(3, 'Asia/Tbilisi'),
    `client_ip`        IPv6,
    `website`          String,
    `website_ip`       IPv6,
    `response_time_ms` Nullable(Int64),
    `query_time`       DateTime64(3, 'Asia/Tbilisi'),
    `response_time`    DateTime64(3, 'Asia/Tbilisi'),
    `identity`         Nullable(String),
    `message_type`     Nullable(String),
    `source_file`      String,
    `task_id`          UInt64
)
ENGINE = MergeTree
PARTITION BY toStartOfDay(event_time)
ORDER BY (event_time, client_ip, website)
SETTINGS index_granularity = 8192;
""".replace("{database_name}", database_name)

    insert_sql = f"""
INSERT INTO {{database_name}}.dns_website_ip
(
    event_time,
    client_ip,
    website,
    website_ip,
    response_time_ms,
    query_time,
    response_time,
    identity,
    message_type,
    source_file,
    task_id
)
SELECT
    response_time AS event_time,
    toIPv6(query_address) AS client_ip,
    JSONExtractString(record_data, 'dns_resolved_name') AS website,
    toIPv6(JSONExtractString(record_data, 'dns_resolved_ip')) AS website_ip,
    dateDiff('millisecond', query_time, response_time) AS response_time_ms,
    query_time,
    response_time,
    identity,
    message_type,
    source_file,
    task_id
FROM {{database_name}}.dns
WHERE
    task_id = {{task_id}}
    AND identity = 'server'
    AND message_type = 'CLIENT_RESPONSE'
    AND JSONExtractString(record_data, 'dns_resolved_name') != ''
    AND JSONExtractString(record_data, 'dns_resolved_ip') != '';
""".replace("{database_name}", database_name)

    return create_sql, insert_sql
