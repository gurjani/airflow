import logging
import os
import csv

def create_processed_files_table(conn, schema : str) -> None:
    """Create the processed files table if it doesn't exist"""
    try:
        with conn.cursor() as cur:
            cur.execute(f"CREATE SCHEMA IF NOT EXISTS {schema}")
            
            # Check if table exists
            cur.execute(f"""
            SELECT 1 
            FROM information_schema.tables 
            WHERE table_schema = '{schema}' 
            AND table_name = '_processed_files'
            """)
            
            if cur.fetchone():
                logging.info(f"INFO: Processed files table already exists in schema '{schema}'")
                
                # Check if task_name column exists and add it if missing
                cur.execute(f"""
                SELECT 1 
                FROM information_schema.columns 
                WHERE table_schema = '{schema}' 
                AND table_name = '_processed_files'
                AND column_name = 'task_name'
                """)
                
                if not cur.fetchone():
                    logging.info(f"INFO: Adding missing task_name column to _processed_files table in schema '{schema}'")
                    conn.commit()
                    logging.info(f"✅ Successfully added task_name column to _processed_files table")
                
                return
        
        # Check for orphaned types (types without corresponding tables)
        with conn.cursor() as cur:
            cur.execute(f"""
            SELECT 1 
            FROM pg_type t
            JOIN pg_namespace n ON t.typnamespace = n.oid
            WHERE t.typname = '_processed_files' 
            AND n.nspname = '{schema}'
            """)
            
            if cur.fetchone():
                logging.warning(f"WARNING: Found orphaned type '_processed_files' in schema '{schema}', cleaning up")
                try:
                    # Drop any dependent objects first
                    cur.execute(f"DROP TYPE IF EXISTS {schema}._processed_files CASCADE")
                    # Also try dropping any composite types that might be lingering
                    cur.execute(f"DROP TYPE IF EXISTS {schema}.\"_processed_files\" CASCADE")
                    conn.commit()
                    logging.info(f"SUCCESS: Cleaned up orphaned type '_processed_files'")
                except Exception as cleanup_exc:
                    logging.error(f"ERROR: Failed to cleanup orphaned type: {cleanup_exc}")
                    conn.rollback()
                    raise
                
            # Create the table
            cur.execute(f"""
            CREATE TABLE {schema}._processed_files (
                file_path TEXT,
                file_name TEXT,
                processed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                task_name TEXT,
                dag_type TEXT NOT NULL,
                status TEXT DEFAULT 'queued',
                error TEXT,
                relative_path TEXT,
                server TEXT DEFAULT 'PCAP',
                CONSTRAINT unique_file_per_dag_server UNIQUE (file_path, dag_type, server),
                CONSTRAINT unique_relative_path_per_dag_server UNIQUE (relative_path, dag_type, server)
            )
            """)
            
            # Create indexes
            cur.execute(f"""
            CREATE INDEX IF NOT EXISTS idx_processed_files_task_name 
            ON {schema}._processed_files(task_name)
            """)
            
            cur.execute(f"""
            CREATE INDEX IF NOT EXISTS idx_processed_files_file_name 
            ON {schema}._processed_files(file_name)
            """)
            
            cur.execute(f"""
            CREATE INDEX IF NOT EXISTS idx_processed_files_status 
            ON {schema}._processed_files(status)
            """)
            
            cur.execute(f"""
            CREATE INDEX IF NOT EXISTS idx_processed_files_relative_path 
            ON {schema}._processed_files(relative_path)
            """)
            
            conn.commit()
            logging.info(f"SUCCESS: Created new processed files table in schema '{schema}'")
            
    except Exception as e:
        conn.rollback()
        logging.error(f"ERROR: Error checking/creating processed files table: {str(e)}")
        raise 

# Used by import dags to create public._tasks table
def create_tasks_table(conn, schema : str) -> None:
    """Create tasks table if it doesn't exist."""
    try:
        with conn.cursor() as cur:
            cur.execute(f"CREATE SCHEMA IF NOT EXISTS {schema}")
            
            cur.execute(f"""
                SELECT EXISTS (
                    SELECT FROM information_schema.tables 
                    WHERE table_schema = '{schema}' 
                    AND table_name = '_tasks'
                )
            """)
            table_exists = cur.fetchone()[0]
            
            if table_exists:
                logging.info(f"INFO: Table {schema}._tasks already exists")
                return
            
            cur.execute(f"""
                CREATE TABLE {schema}._tasks (
                    task_id BIGSERIAL PRIMARY KEY,
                    filename TEXT NOT NULL,
                    filetype TEXT,
                    filesize_compressed BIGINT,
                    filesize_uncompressed BIGINT,
                    status TEXT CHECK (status IN ('queued', 'processing', 'completed', 'failed')) DEFAULT 'queued',
                    error TEXT,
                    execution_time_milliseconds INTEGER DEFAULT 0,
                    row_count BIGINT DEFAULT 0,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP WITH TIME ZONE,
                    completed_at TIMESTAMP WITH TIME ZONE,
                    destination_table TEXT NOT NULL,
                    operation_type TEXT NOT NULL,
                    task_name TEXT,
                    CONSTRAINT unique_task_per_file_dest_op UNIQUE (filename, destination_table, operation_type)
                )
            """)
            
            cur.execute(f"CREATE INDEX IF NOT EXISTS idx_tasks_filename ON {schema}._tasks(filename)")
            cur.execute(f"CREATE INDEX IF NOT EXISTS idx_tasks_status ON {schema}._tasks(status)")
            cur.execute(f"CREATE INDEX IF NOT EXISTS idx_tasks_created_at ON {schema}._tasks(created_at)")
            cur.execute(f"CREATE INDEX IF NOT EXISTS idx_tasks_task_name ON {schema}._tasks(task_name)")
            
            conn.commit()
            logging.info(f"SUCCESS: Successfully created table {schema}._tasks")
            
    except Exception as e:
        conn.rollback()
        logging.error(f"ERROR: Failed to create tasks table: {str(e)}")
        raise 

# Used by import dags to create ipfix_raw table in ClickHouse
def create_ipfix_raw_table(database_name : str, client) -> None:
    """Create ipfix_raw table if it doesn't exist."""
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = 'ipfix_raw'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.ipfix_raw already exists")
            return
        create_table_query = f"""
        CREATE TABLE {database_name}.ipfix_raw
        (
            `exportTime`             DateTime64(3, 'Asia/Tbilisi'),
            `sequenceId`             UInt64,
            `observationDomainId`    UInt64,
            `flowId`                 UInt64,
            `IP_SRC_ADDR`            String DEFAULT '_N',
            `IP_DST_ADDR`            String DEFAULT '_N',
            `L4_SRC_PORT`            UInt16,
            `L4_DST_PORT`            UInt16,
            `flowStartMilliseconds`  DateTime64(3, 'Asia/Tbilisi') DEFAULT toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi'),
            `flowEndMilliseconds`    DateTime64(3, 'Asia/Tbilisi') DEFAULT toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi'),
            `PROTOCOL`               UInt8 DEFAULT 255,
            `PADDING`                LowCardinality(String) DEFAULT '_N',
            `flowEndReason`          UInt8 DEFAULT 127,
            `nokInsideServiceID`     UInt16 DEFAULT 0,
            `nokOutsideServiceID`    UInt16 DEFAULT 0,
            `nokNatSubString`        String DEFAULT '_N',
            `templateId`             UInt16 DEFAULT 0,
            `taskId`                 UInt64 DEFAULT 0,
            `fileDate`               DateTime DEFAULT now(),
            `eventTimeMilliseconds`  DateTime64(3, 'Asia/Tbilisi') MATERIALIZED greatest(flowStartMilliseconds, flowEndMilliseconds),
            `flowHash`               FixedString(16) MATERIALIZED sipHash128(observationDomainId, flowId, IP_SRC_ADDR, IP_DST_ADDR, L4_SRC_PORT, L4_DST_PORT, PROTOCOL, nokInsideServiceID, nokOutsideServiceID, nokNatSubString),
            `flowHashString`         String ALIAS hex(flowHash),
            `insertTimeMilliseconds` DateTime64(3, 'Asia/Tbilisi') DEFAULT now64(3),
            INDEX idx_IP_DST_ADDR IP_DST_ADDR TYPE set(1000) GRANULARITY 1,
            INDEX idx_nokNatSubString nokNatSubString TYPE set(1000) GRANULARITY 1,
            INDEX idx_flowHash flowHash TYPE bloom_filter(0.01) GRANULARITY 64
        )
        ENGINE = MergeTree
        PARTITION BY toStartOfHour(fileDate)
        ORDER BY (fileDate, IP_DST_ADDR, nokNatSubString)
        TTL fileDate + toIntervalDay(4)
        SETTINGS index_granularity = 8192
        """        
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.ipfix_raw")
    except Exception as e:
        logging.error(f"ERROR: Failed to create table: {str(e)}")
        raise Exception(f"Failed to create table: {str(e)}")

def create_ipfix_raw_table_legacy(database_name: str, client) -> None:
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = 'ipfix_raw'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: (legacy) Table {database_name}.ipfix_raw already exists")
            return
        create_table_query = f"""
        CREATE TABLE {database_name}.ipfix_raw
        (
            `exportTime`             DateTime64(3, 'Asia/Tbilisi'),
            `sequenceId`             UInt64,
            `observationDomainId`    UInt64,
            `flowId`                 UInt64,
            `IP_SRC_ADDR`            String DEFAULT '_N',
            `IP_DST_ADDR`            String DEFAULT '_N',
            `L4_SRC_PORT`            UInt16,
            `L4_DST_PORT`            UInt16,
            `flowStartMilliseconds`  DateTime64(3, 'Asia/Tbilisi') DEFAULT toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi'),
            `flowEndMilliseconds`    DateTime64(3, 'Asia/Tbilisi') DEFAULT toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi'),
            `PROTOCOL`               UInt8 DEFAULT 255,
            `PADDING`                LowCardinality(String) DEFAULT '_N',
            `flowEndReason`          UInt8 DEFAULT 127,
            `nokInsideServiceID`     UInt16 DEFAULT 0,
            `nokOutsideServiceID`    UInt16 DEFAULT 0,
            `nokNatSubString`        String DEFAULT '_N',
            `templateId`             UInt16 DEFAULT 0,
            `taskId`                 UInt64 DEFAULT 0,
            `fileDate`               DateTime DEFAULT now(),
            `eventTimeMilliseconds`  DateTime64(3, 'Asia/Tbilisi') MATERIALIZED least(flowStartMilliseconds, flowEndMilliseconds),
            `flowHash`               FixedString(16) MATERIALIZED sipHash128(observationDomainId, flowId, IP_SRC_ADDR, IP_DST_ADDR, L4_SRC_PORT, L4_DST_PORT, PROTOCOL, nokInsideServiceID, nokOutsideServiceID, nokNatSubString),
            `flowHashString`         String ALIAS hex(flowHash),
            `insertTimeMilliseconds` DateTime64(3, 'Asia/Tbilisi') DEFAULT now64(3),
            INDEX idx_IP_DST_ADDR IP_DST_ADDR TYPE set(1000) GRANULARITY 1,
            INDEX idx_nokNatSubString nokNatSubString TYPE set(1000) GRANULARITY 1,
            INDEX idx_flowHash flowHash TYPE bloom_filter(0.01) GRANULARITY 64
        )
        ENGINE = MergeTree
        PARTITION BY toStartOfHour(fileDate)
        ORDER BY (fileDate, IP_DST_ADDR, nokNatSubString)
        TTL fileDate + toIntervalDay(4)
        SETTINGS index_granularity = 8192
        """        
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created legacy table {database_name}.ipfix_raw")
    except Exception as e:
        logging.error(f"ERROR: Failed to create legacy table: {str(e)}")
        raise Exception(f"Failed to create legacy table: {str(e)}")


# Used by import dags to create mme table in ClickHouse
def create_mme_table(database_name : str, client) -> None:
    """Create mme table if it doesn't exist."""
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = 'mme'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.mme already exists")
            return
        # Build dynamic columns from CSV configs
        def _map_ck_type(csv_type: str) -> str:
            t = (csv_type or '').strip().lower()
            if t in ('int', 'int8', 'int16', 'int32', 'int64'):
                return 'Int64'
            if t in ('float', 'float32', 'float64', 'double'):
                return 'Float64'
            if t == 'bool':
                return 'Bool'
            return 'String'

        config_dir = '/opt/airflow/config'
        primary_csv = os.path.join(config_dir, 'pcmd_fields', 'primary_fields.csv')

        primary_fields = []
        try:
            with open(primary_csv, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name = row.get('field_name', '').strip()
                    ctype = _map_ck_type(row.get('field_type', ''))
                    if name:
                        primary_fields.append(f"`{name}` Nullable({ctype})")
        except Exception as e:
            logging.error(f"ERROR: Failed to load primary field definitions from {primary_csv}: {e}")
            raise

        columns = []
        columns.append("`task_id` UUID")
        # Optional metadata not present in CSV
        columns.append("`plmn` Nullable(String)")
        columns.append("`imei_tac` Nullable(String)")
        # All CSV-defined primary fields
        columns.extend(primary_fields)
        # Nested data as single JSON object
        columns.append("`secondary_records` JSON")

        columns_sql = ",\n            ".join(columns)

        create_table_query = f"""
        CREATE TABLE {database_name}.mme
        (
            {columns_sql}
        )
        ENGINE = MergeTree
        PRIMARY KEY task_id
        ORDER BY task_id
        SETTINGS index_granularity = 8192
        """
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.mme")
    except Exception as e:
        logging.error(f"ERROR: Failed to create table: {str(e)}")
        raise Exception(f"Failed to create table: {str(e)}")


# Used by PCMD import dags to create pcmd_mme table in ClickHouse
def create_pcmd_mme_table(database_name: str, client) -> None:
    """Create pcmd_mme table if it doesn't exist with updated schema requirements."""
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = 'pcmd_mme'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.pcmd_mme already exists")
            return
        
        # Build dynamic columns from CSV configs
        def _map_ck_type(csv_type: str) -> str:
            t = (csv_type or '').strip().lower()
            if t in ('int', 'int8', 'int16', 'int32', 'int64'):
                return 'Int64'
            if t in ('float', 'float32', 'float64', 'double'):
                return 'Float64'
            if t == 'bool':
                return 'Bool'
            return 'String'

        config_dir = '/opt/airflow/config'
        primary_csv = os.path.join(config_dir, 'pcmd_fields', 'primary_fields.csv')

        # Load all primary fields from CSV
        all_primary_fields = {}
        try:
            with open(primary_csv, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name = row.get('field_name', '').strip()
                    ctype = _map_ck_type(row.get('field_type', ''))
                    if name:
                        all_primary_fields[name] = ctype
        except Exception as e:
            logging.error(f"ERROR: Failed to load primary field definitions from {primary_csv}: {e}")
            raise

        columns = []
        # task_id as UInt64 (BIGINT) instead of UUID
        columns.append("`task_id` UInt64")
        
        # First three primary fields from CSV (pcmd_version, pcmd_id, sending_node_id)
        for field_name in ['pcmd_version', 'pcmd_id', 'sending_node_id']:
            if field_name in all_primary_fields:
                columns.append(f"`{field_name}` Nullable({all_primary_fields[field_name]})")
                del all_primary_fields[field_name]  # Remove so we don't add them again later

        # These special fields are defined explicitly below; do not add them again from CSV
        for special_field in ['year', 'month_day', 'mme_time_zone', 'procedure_start_time']:
            if special_field in all_primary_fields:
                del all_primary_fields[special_field]

        # Dependencies for MATERIALIZED column - must be non-nullable with defaults
        columns.append("`year` String DEFAULT '1970'")
        columns.append("`month_day` String DEFAULT '01:01'")
        columns.append("`mme_time_zone` String DEFAULT '+0400'")
        columns.append("`procedure_start_time` Int64 DEFAULT 0")

        
        # Complex MATERIALIZED timestamp with timezone handling
        columns.append(
            "`procedure_start_time_ts` DateTime64(3, 'Asia/Tbilisi') MATERIALIZED "
            "toTimeZone((coalesce(parseDateTime64BestEffortOrNull(concat(year, '-', replaceOne(month_day, ':', '-'), ' 00:00:00')), "
            "toDateTime64('1970-01-01 00:00:00', 3, 'UTC')) - "
            "toIntervalSecond(if(startsWith(mme_time_zone, '-'), -1, 1) * "
            "((toInt32OrZero(substring(mme_time_zone, 2, 2)) * 3600) + (toInt32OrZero(substring(mme_time_zone, 5, 2)) * 60)))) + "
            "toIntervalMillisecond(procedure_start_time), 'Asia/Tbilisi')"
        )
        
        # Site identifier
        columns.append("`site` String")
        
        # MATERIALIZED computed columns
        columns.append(
            "`plmn` String MATERIALIZED substring(coalesce(imsi, ''), 1, 5)"
        )
        columns.append(
            "`imei_tac` String MATERIALIZED substring(coalesce(imei_sv, ''), 1, 8)"
        )
        
        # All remaining CSV-defined primary fields (these will be Nullable)
        for field_name, ctype in all_primary_fields.items():
            columns.append(f"`{field_name}` Nullable({ctype})")
        
        # Nested data as single JSON object
        columns.append("`secondary_records` JSON")

        columns_sql = ",\n            ".join(columns)

        create_table_query = f"""
        CREATE TABLE {database_name}.pcmd_mme
        (
            {columns_sql}
        )
        ENGINE = MergeTree
        PARTITION BY toStartOfHour(procedure_start_time_ts)
        ORDER BY (procedure_start_time_ts, task_id)
        TTL procedure_start_time_ts + INTERVAL 7 DAY
        SETTINGS index_granularity = 8192
        """
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.pcmd_mme")
    except Exception as e:
        logging.error(f"ERROR: Failed to create pcmd_mme table: {str(e)}")
        raise Exception(f"Failed to create pcmd_mme table: {str(e)}")


# Used by Nokia PGW_SGW import DAGs to create pgw_records table in ClickHouse
def create_pgw_records_table(database_name: str, client) -> None:
    """Create pgw_records table if it doesn't exist for Nokia PGW/SGW CDR data."""
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = 'pgw_sgw'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.pgw_sgw already exists")
            return
        
        create_table_query = f"""
        CREATE TABLE {database_name}.pgw_sgw
        (
            `task_id` UInt64,
            `record_type_name` Nullable(String),
            `recordType` Nullable(Int32),
            `servedIMSI` String DEFAULT '',
            `p_GWAddress` String DEFAULT '',
            `chargingID` Int64 DEFAULT 0,
            `servingNodeAddress` String DEFAULT '',
            `accessPointNameNI` Nullable(String),
            `pDPPDNType` Nullable(String),
            `servedPDPPDNAddress` String DEFAULT '',
            `dynamicAddressFlag` Nullable(Bool),
            `recordOpeningTime` DateTime DEFAULT now(),
            `duration` Nullable(Int64),
            `causeForRecClosing` Nullable(String),
            `diagnostics` Nullable(String),
            `recordSequenceNumber` Nullable(Int64),
            `nodeID` Nullable(String),
            `recordExtensions` Nullable(String),
            `localSequenceNumber` Nullable(Int64),
            `aPNSelectionMode` Nullable(String),
            `servedMSISDN` Nullable(String),
            `chargingCharacteristics` Nullable(String),
            `chChSelectionMode` Nullable(String),
            `iMSsignalingContext` Nullable(String),
            `externalChargingID` Nullable(String),
            `servingNodePLMNIdentifier` Nullable(String),
            `pSFurnishChargingInformation` Nullable(String),
            `servedIMEISV` Nullable(String),
            `rATType` Nullable(String),
            `mSTimeZone` Nullable(String),
            `userLocationInformation` Nullable(String),
            `cAMELChargingInformation` Nullable(String),
            `listOfServiceData` String DEFAULT '',
            `servingNodeType` Array(String),
            `servedMNNAI` Nullable(String),
            `p_GWPLMNIdentifier` Nullable(String),
            `startTime` Nullable(String),
            `stopTime` Nullable(String),
            `served3GPP2MEID` Nullable(String),
            `pDNConnectionChargingID` Nullable(Int64),
            `iMSIunauthenticatedFlag` Nullable(Bool),
            `userCSGInformation` Nullable(String),
            `threeGPP2UserLocationInformation` Nullable(String),
            `servedPDPPDNAddressExt` Nullable(String),
            `lowPriorityIndicator` Nullable(Bool),
            `dynamicAddressFlagExt` Nullable(Bool),
            `servingNodeiPv6Address` Array(String),
            `p_GWiPv6AddressUsed` Nullable(String),
            `tWANUserLocationInformation` Nullable(String),
            `retransmission` Nullable(Bool),
            `userLocationInfoTime` Nullable(String),
            `cNOperatorSelectionEnt` Nullable(String),
            `ePCQoSInformation` Nullable(String),
            `presenceReportingAreaInfo` Nullable(String),
            `lastUserLocationInformation` Nullable(String),
            `lastMSTimeZone` Nullable(String),
            `enhancedDiagnostics` Nullable(String),
            `uWANUserLocationInformation` Nullable(String),
            `sGiPtPTunnellingMethod` Nullable(String),
            `uniPDUCPOnlyFlag` Nullable(Bool),
            `servingPLMNRateControl` Nullable(String),
            `aPNRateControl` Nullable(String),
            `pDPPDNTypeExtension` Nullable(String),
            `mOExceptionDataCounter` Nullable(String),
            `listOfRANSecondaryRATUsageReports` String DEFAULT '',
            `source_file` String,
            `import_timestamp` DateTime DEFAULT now()
        )
        ENGINE = MergeTree()
        PARTITION BY toStartOfDay(recordOpeningTime)
        ORDER BY (recordOpeningTime, servedIMSI, chargingID)
        SETTINGS index_granularity = 8192
        """
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.pgw_sgw")
    except Exception as e:
        logging.error(f"ERROR: Failed to create pgw_sgw table: {str(e)}")
        raise Exception(f"Failed to create pgw_sgw table: {str(e)}")


# Used by Nokia PGW_SGW CSV import DAGs to create pgw_sgw_csv table in ClickHouse
def create_pgw_sgw_csv_table(database_name: str, client) -> None:
    """Create pgw_sgw_csv table if it doesn't exist for flat PGW/SGW CSV data."""
    try:
        from functions.processing_logic.pgw_sgw_csv.pgw_sgw_csv_decoder import CSV_FIELD_ORDER

        check_query = f"""
        SELECT name
        FROM system.tables
        WHERE database = '{database_name}'
        AND name = 'pgw_sgw_csv'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.pgw_sgw_csv already exists")
            return

        column_defs = ["`task_id` UInt64"]
        for field_name in CSV_FIELD_ORDER:
            column_defs.append(f"`{field_name}` String DEFAULT ''")
        column_defs.append("`source_file` String")
        column_defs.append("`import_timestamp` DateTime DEFAULT now()")

        columns_sql = ",\n            ".join(column_defs)
        create_table_query = f"""
        CREATE TABLE {database_name}.pgw_sgw_csv
        (
            {columns_sql}
        )
        ENGINE = MergeTree()
        PARTITION BY toStartOfDay(import_timestamp)
        ORDER BY (import_timestamp, imsi, recordID, task_id)
        SETTINGS index_granularity = 8192
        """
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.pgw_sgw_csv")
    except Exception as e:
        logging.error(f"ERROR: Failed to create pgw_sgw_csv table: {str(e)}")
        raise Exception(f"Failed to create pgw_sgw_csv table: {str(e)}")


# Used by Nokia SGSN import DAGs to create sgsn table in ClickHouse
def create_sgsn_pdp_records_table(database_name: str, client) -> None:
    """Create sgsn table if it doesn't exist for Nokia SGSN CDR data."""
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = 'sgsn'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.sgsn already exists")
            return
        
        create_table_query = f"""
        CREATE TABLE {database_name}.sgsn
        (
            task_id UUID,
            recordtype Nullable(String),
            servedimsi String DEFAULT '',
            servedimei Nullable(String),
            sgsnaddress String DEFAULT '',
            msnetworkcapability String DEFAULT '',
            routingareacode Nullable(String),
            locationareacode Nullable(String),
            cellidentifier String DEFAULT '',
            chargingid UInt64 DEFAULT 0,
            ggsnaddressused String DEFAULT '',
            accesspointnameni Nullable(String),
            pdptype Nullable(String),
            servedpdpaddress String DEFAULT '',
            listoftrafficvolumes String DEFAULT '',
            recordopeningtime DateTime DEFAULT now(),
            duration Nullable(UInt32),
            sgsnchange Nullable(Bool),
            causeforrecclosing Nullable(String),
            diagnostics String DEFAULT '',
            nodeid Nullable(String),
            recordextensions String DEFAULT '',
            localsequencenumber Nullable(Int32),
            accesspointnameoi Nullable(String),
            servedmsisdn Nullable(String),
            chargingcharacteristics Nullable(String),
            rattype Nullable(String),
            chchselectionmode Nullable(String),
            recordopeningtime_str Nullable(String),
            source_file String,
            import_timestamp DateTime DEFAULT now()
        )
        ENGINE = MergeTree()
        PARTITION BY toStartOfDay(recordopeningtime)
        ORDER BY (recordopeningtime, servedimsi, chargingid)
        SETTINGS index_granularity = 8192
        """
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.sgsn")
    except Exception as e:
        logging.error(f"ERROR: Failed to create sgsn table: {str(e)}")
        raise Exception(f"Failed to create sgsn table: {str(e)}")


# Used by Ericsson SDP import DAGs to create sdp_records table in ClickHouse
def create_sdp_records_table(database_name: str, client) -> None:
    """Create sdp table if it doesn't exist for Ericsson SDP CDR data."""
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = 'sdp'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.sdp already exists")
            return
        
        create_table_query = f"""
        CREATE TABLE {database_name}.sdp
        (
            `task_id` UUID,
            `record_type` String,
            `record_data` String DEFAULT '',
            `cdrFileSequenceNumber` Nullable(Int64),
            `sdpID` String DEFAULT '',
            `cdrFileTimeStamp` Nullable(String),
            `cdrFileName` Nullable(String),
            `adjustmentRecordType` Nullable(String),
            `cdrID` Nullable(String),
            `accountNumber` String DEFAULT '',
            `subscriberNumber` Nullable(String),
            `adjustmentTimeStamp` Nullable(String),
            `adjustmentAction` Nullable(String),
            `balanceBefore` Nullable(String),
            `balanceAfter` Nullable(String),
            `adjustmentAmount` Nullable(String),
            `serviceClassId` Nullable(Int32),
            `currencyType` Nullable(Int32),
            `originNodeType` Nullable(String),
            `originNodeId` Nullable(String),
            `origTransactionID` Nullable(String),
            `origTransactionTimeStamp` Nullable(String),
            `transactionType` Nullable(String),
            `accountFlagsBefore` Nullable(String),
            `accountFlagsAfter` Nullable(String),
            `activationDate` Nullable(String),
            `adjustmentDedicatedAccounts` String DEFAULT '',
            `adjustmentAccumulators` String DEFAULT '',
            `duplicatingCDRNode` Nullable(String),
            `adjustmentOffers` String DEFAULT '',
            `adjustmentTransactionType` Nullable(String),
            `adjustmentUsageCounters` String DEFAULT '',
            `timeBasedAction` String DEFAULT '',
            `supervisionExpDateBefore` Nullable(String),
            `supervisionExpDateAfter` Nullable(String),
            `servFeeExpDateBefore` Nullable(String),
            `servFeeExpDateAfter` Nullable(String),
            `source_file` String,
            `import_timestamp` DateTime DEFAULT now()
        )
        ENGINE = MergeTree()
        PARTITION BY toStartOfDay(import_timestamp)
        ORDER BY (import_timestamp, sdpID, accountNumber)
        SETTINGS index_granularity = 8192
        """
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.sdp")
    except Exception as e:
        logging.error(f"ERROR: Failed to create sdp table: {str(e)}")
        raise Exception(f"Failed to create sdp table: {str(e)}")


# Used by Ericsson AIR import DAGs to create air table in ClickHouse
def create_air_records_table(database_name: str, client) -> None:
    """Create air table if it doesn't exist for Ericsson AIR CDR data."""
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = 'air'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.air already exists")
            return
        
        create_table_query = f"""
        CREATE TABLE {database_name}.air
        (
            `task_id` UUID,
            `record_type` String,
            `record_data` String DEFAULT '',
            `originNodeType` Nullable(String),
            `originHostName` Nullable(String),
            `originTransactionID` Nullable(String),
            `originTimeStamp` Nullable(String),
            `hostName` Nullable(String),
            `localSequenceNumber` Nullable(Int64),
            `timeStamp` Nullable(String),
            `currentServiceClass` Nullable(Int32),
            `voucherBasedRefill` Nullable(Bool),
            `transactionType` Nullable(String),
            `transactionAmount` Nullable(String),
            `transactionCurrency` Nullable(String),
            `refillDivisionAmount` Nullable(String),
            `refillType` Nullable(Int32),
            `refillProfileID` Nullable(String),
            `segmentationID` Nullable(String),
            `accountNumber` String DEFAULT '',
            `accountCurrency` Nullable(String),
            `subscriberNumber` Nullable(String),
            `accountInformationBeforeRefill` String DEFAULT '',
            `accountInformationAfterRefill` String DEFAULT '',
            `maximumServiceFeePeriod` Nullable(Int32),
            `maximumSupervisionPeriod` Nullable(Int32),
            `activationDate` Nullable(String),
            `welcomeStatus` Nullable(Bool),
            `accountGroupId` Nullable(Int32),
            `externalData1` Nullable(String),
            `externalData2` Nullable(String),
            `selectionTreeParameter` String DEFAULT '',
            `treeDefinedFields` String DEFAULT '',
            `accountHomeRegion` Nullable(Int32),
            `requestedRefillType` Nullable(Int32),
            `source_file` String,
            `import_timestamp` DateTime DEFAULT now()
        )
        ENGINE = MergeTree()
        PARTITION BY toStartOfDay(import_timestamp)
        ORDER BY (import_timestamp, accountNumber)
        SETTINGS index_granularity = 8192
        """
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.air")
    except Exception as e:
        logging.error(f"ERROR: Failed to create air table: {str(e)}")
        raise Exception(f"Failed to create air table: {str(e)}")


# Used by Ericsson CCN/OCC import DAGs to create ccn_occ table in ClickHouse
def create_ccn_occ_records_table(database_name: str, client) -> None:
    """Create ccn_occ table if it doesn't exist for Ericsson CCN/OCC CDR data."""
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = 'ccn_occ'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.ccn_occ already exists")
            return
        
        create_table_query = f"""
        CREATE TABLE {database_name}.ccn_occ
        (
            `task_id` UUID,
            `record_type` String,
            `record_data` String DEFAULT '',
            `resultCode` Nullable(Int32),
            `resultCodeExtension` Nullable(Int32),
            `triggerTime` Nullable(String),
            `nodeName` Nullable(String),
            `serviceContextID` Nullable(String),
            `chargingContextID` Nullable(String),
            `serviceSessionID` Nullable(String),
            `recordIdentificationNumber` Nullable(String),
            `partialSequenceNumber` Nullable(Int32),
            `lastPartialOutput` Nullable(Bool),
            `servedSubscriptionID` String DEFAULT '',
            `correlationID` String DEFAULT '',
            `servingElement` String DEFAULT '',
            `creditControlRecords` String DEFAULT '',
            `source_file` String,
            `import_timestamp` DateTime DEFAULT now()
        )
        ENGINE = MergeTree()
        PARTITION BY toStartOfDay(import_timestamp)
        ORDER BY (import_timestamp, task_id)
        SETTINGS index_granularity = 8192
        """
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.ccn_occ")
    except Exception as e:
        logging.error(f"ERROR: Failed to create ccn_occ table: {str(e)}")
        raise Exception(f"Failed to create ccn_occ table: {str(e)}")


def create_dns_table(database_name: str, client) -> None:
    try:
        check_query = f"""
        SELECT name
        FROM system.tables
        WHERE database = '{database_name}'
        AND name = 'dns'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}.dns already exists")
            return

        create_table_query = f"""
        CREATE TABLE {database_name}.dns
        (
            `task_id` UInt64 DEFAULT 0,
            `record_type` Nullable(String),
            `identity` Nullable(String),
            `version` Nullable(String),
            `message_type` Nullable(String),
            `query_time` DateTime64(3, 'Asia/Tbilisi') DEFAULT toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi'),
            `response_time` DateTime64(3, 'Asia/Tbilisi') DEFAULT toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi'),
            `socket_family` Nullable(String),
            `socket_protocol` Nullable(String),
            `query_address` Nullable(String),
            `response_address` Nullable(String),
            `query_port` Nullable(UInt32),
            `response_port` Nullable(UInt32),
            `query_message` String DEFAULT '',
            `response_message` String DEFAULT '',
            `record_data` String DEFAULT '',
            `source_file` String,
            `start_ts` DateTime64(3, 'Asia/Tbilisi') MATERIALIZED multiIf(
                query_time != toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi'), query_time,
                response_time != toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi'), response_time,
                toDateTime64('1970-01-01 00:00:00', 3, 'Asia/Tbilisi')
            ),
            `ttl` Nullable(Int32)
        )
        ENGINE = MergeTree
        PARTITION BY toStartOfDay(start_ts)
        ORDER BY (start_ts, ifNull(query_address, ''), ifNull(response_address, ''))
        SETTINGS index_granularity = 8192
        """
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}.dns")
    except Exception as e:
        logging.error(f"ERROR: Failed to create dns table: {str(e)}")
        raise Exception(f"Failed to create dns table: {str(e)}")


# Used by get_files dags to create _sftp_files table in ClickHouse
def create_sftp_files_table(database_name : str, client) -> None:
    """Create the SFTP files table in ClickHouse if it doesn't exist"""
    try:
        check_query = f"""
        SELECT name 
        FROM system.tables 
        WHERE database = '{database_name}' 
        AND name = '_sftp_files'
        """
        result = client.execute(check_query)
        if result:
            logging.info(f"INFO: Table {database_name}._sftp_files already exists")
            return
        create_table_query = f"""
        CREATE TABLE IF NOT EXISTS {database_name}._sftp_files (
            file_path String,
            file_name String,
            parent_dir String,
            sftp_name String,
            last_modified DateTime64(3),
            discovered_at DateTime64(3) DEFAULT now64(3),
            error String,
            status String DEFAULT 'queued'
        ) ENGINE = MergeTree()
        ORDER BY (sftp_name, parent_dir, file_name)
        """
        logging.info(f"INFO: Creating table {database_name}._sftp_files")
        client.execute(create_table_query)
        logging.info(f"SUCCESS: Successfully created table {database_name}._sftp_files")
    except Exception as e:
        logging.error(f"ERROR: Error creating SFTP files table in ClickHouse: {str(e)}")
        raise
