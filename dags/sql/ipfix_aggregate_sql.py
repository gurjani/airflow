import os

def get_create_and_insert_sql():
    database_name = os.environ.get("CLICKHOUSE_DATABASE", "datalake_prod")
    create_sql = f"""
CREATE TABLE {database_name}.ipfix_flows
(
    observationDomainId      UInt64,
    flowId                   UInt64,
    IP_SRC_ADDR              IPv6,
    IP_DST_ADDR              IPv6,
    L4_SRC_PORT              UInt16,
    L4_DST_PORT              UInt16,
    PROTOCOL                 UInt8,
    flowStartMilliseconds    DateTime64(3, 'Asia/Tbilisi'),
    flowEndMilliseconds      DateTime64(3, 'Asia/Tbilisi'),
    flowDurationMilliseconds UInt64 MATERIALIZED toUInt64(dateDiff('millisecond', flowStartMilliseconds, flowEndMilliseconds)),
    flowEndReason            UInt8,
    nokNatIP                 IPv6,
    nokInsideServiceID       UInt16,
    nokOutsideServiceID      UInt16,
    pairedFlowHash           UInt64,
    insertTimeMilliseconds   DateTime64(3, 'Asia/Tbilisi')
)
ENGINE = ReplacingMergeTree(insertTimeMilliseconds)
PARTITION BY toStartOfHour(flowStartMilliseconds)
ORDER BY (
    flowStartMilliseconds,
    pairedFlowHash,
    observationDomainId,
    flowId
)
TTL
    flowStartMilliseconds + toIntervalDay(30),
    flowStartMilliseconds + toIntervalDay(4) RECOMPRESS CODEC(ZSTD(19))
SETTINGS index_granularity = 8192;
"""

    insert_sql = f"""
INSERT INTO {database_name}.ipfix_flows
(
    observationDomainId,
    flowId,
    IP_SRC_ADDR,
    IP_DST_ADDR,
    L4_SRC_PORT,
    L4_DST_PORT,
    PROTOCOL,
    flowStartMilliseconds,
    flowEndMilliseconds,
    flowEndReason,
    nokNatIP,
    nokInsideServiceID,
    nokOutsideServiceID,
    pairedFlowHash,
    insertTimeMilliseconds
)
SELECT
    q.observationDomainId,
    q.flowId,
    q.IP_SRC_ADDR,
    q.IP_DST_ADDR,
    q.L4_SRC_PORT,
    q.L4_DST_PORT,
    q.PROTOCOL,
    q.flowStartMilliseconds,
    q.end_ms            AS flowEndMilliseconds,
    q.end_reason        AS flowEndReason,
    q.nokNatIP,
    q.nokInsideServiceID,
    q.nokOutsideServiceID,
    sipHash64(
        q.observationDomainId,
        q.flowId,
        q.IP_SRC_ADDR,
        q.IP_DST_ADDR,
        q.L4_SRC_PORT,
        q.L4_DST_PORT,
        q.PROTOCOL,
        q.flowStartMilliseconds,
        q.end_ms,
        q.end_reason,
        q.nokNatIP,
        q.nokInsideServiceID,
        q.nokOutsideServiceID
    ) AS pairedFlowHash,
    toTimeZone(now64(3), 'Asia/Tbilisi') AS insertTimeMilliseconds
FROM
(
    SELECT
        toUInt64(r.observationDomainId) AS observationDomainId,
        r.flowId                        AS flowId,
        if(
            isIPv4String(r.IP_SRC_ADDR) OR isIPv6String(r.IP_SRC_ADDR),
            toIPv6(r.IP_SRC_ADDR),
            toIPv6('::')
        ) AS IP_SRC_ADDR,
        if(
            isIPv4String(r.IP_DST_ADDR) OR isIPv6String(r.IP_DST_ADDR),
            toIPv6(r.IP_DST_ADDR),
            toIPv6('::')
        ) AS IP_DST_ADDR,
        toUInt16(r.L4_SRC_PORT)         AS L4_SRC_PORT,
        toUInt16(r.L4_DST_PORT)         AS L4_DST_PORT,
        toUInt8(r.PROTOCOL)             AS PROTOCOL,
        r.flowStartMilliseconds         AS flowStartMilliseconds,
        lead(r.flowEndMilliseconds)  OVER w AS end_ms,
        toUInt8(lead(r.flowEndReason) OVER w) AS end_reason,
        lead(r.templateId)           OVER w AS next_template,
        if(
            isIPv4String(r.nokNatSubString) OR isIPv6String(r.nokNatSubString),
            toIPv6(r.nokNatSubString),
            toIPv6('::')
        ) AS nokNatIP,
        toUInt16(r.nokInsideServiceID)  AS nokInsideServiceID,
        toUInt16(r.nokOutsideServiceID) AS nokOutsideServiceID,
        r.templateId AS templateId
    FROM {database_name}.ipfix_raw AS r
    PREWHERE r.templateId IN (256, 257)
    WHERE r.taskId = {{task_id}}
    WINDOW w AS
    (
      PARTITION BY toUInt64(r.observationDomainId), r.flowId
      ORDER BY
        if(r.templateId = 256, r.flowStartMilliseconds, r.flowEndMilliseconds) ASC,
        r.templateId ASC
    )
) AS q
WHERE
    q.templateId = 256
    AND q.next_template = 257
    AND q.end_ms >= q.flowStartMilliseconds;
"""

    return create_sql, insert_sql
