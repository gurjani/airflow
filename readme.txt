# Project Overview

## Brief Description
This project is an Airflow-based data pipeline system that handles various types of network traffic data (PCAP, IPFIX, NetFlow). 
It processes, imports, and manages data from multiple sources through different stages of processing.

---

## Environment Requirements
1. **Operating System**
   - Windows 10/11 or Linux
   - Docker Desktop (for Windows) or Docker Engine (for Linux)
   - WSL2 (for Windows users)

2. **Software Requirements**
   - Docker Engine 28.3.2+
   - Docker Compose 3.0.3 (exact same version recommended)
   - Git 2.47.1+
   - Python 3.12.9+ (for local development)
   - Database Tools (DBeaver (or similar) for PostgreSQL and ClickHouse)
   - SFTP Client (WinSCP (or others) for manual file transfers and verification)
   - ClickHouse Client (clickhouse-client` must be installed in the Airflow Docker image/environment)
   # Used for fast, reliable bulk imports into ClickHouse (see "Airflow Bulk Import Dependency" below)

3. **Airflow Configuration (airflow.cfg)**
   - Required configuration:
     - [celery] section with broker_url and result_backend
     - [core] section with local timezone (e.g. Asia/Tbilisi) (optional)
   - Changes require Airflow restart to take effect
   - Will be overridden by environment variables

4. **Network Access**
   - Access to SFTP servers
   - Access to PostgreSQL database
   - Access to ClickHouse database
   - Access to Redis server (for Celery message broker)
   - Port 8080 for Airflow web interface
   - Port 5555 for Flower monitoring
   - Port 8793 for Airflow worker log server (required for remote workers to serve logs to the web UI)

---

## Environment Configuration

Airflow server requires a `.env` file with the following variables configured:

- `CLICKHOUSE_HOST`, `CLICKHOUSE_PORT`, `CLICKHOUSE_NATIVE_PORT`, `CLICKHOUSE_DATABASE`, `CLICKHOUSE_USER`, `CLICKHOUSE_PASSWORD`: Connection details for ClickHouse database (if used by your DAGs).
- `POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_SCHEMA`: Connection details for any additional PostgreSQL databases accessed by your DAGs.
- `REDIS_HOST`, `REDIS_PORT`: Connection details for any additional Redis instances used by your DAGs.:
- `SFTP_DOWNLOADS_DIR`, `MISTAKE_DIR`, `PROCESSED_DATA_DIR`, `BACKUP_DIR`: Local paths for data directories used by your DAGs and tasks.
- 'AIRFLOW_GID' default: 0, 'AIRFLOW_UID' default: 5000
- 'AIRFLOW__WEBSERVER__SECRET_KEY': Secret key for web interface
- 'AIRFLOW__WEBSERVER__HOST': Hostname for Airflow webserver
- 'AIRFLOW__WEBSERVER__PORT': Port for Airflow webserver
- 'CREDENTIALS_PATH': Path to credentials file (default: /opt/airflow/custom_passwords.json)
   - Contains JSON object with username/password pairs
   - Format: {"username": "password"}

Note:
- All connection details must point to the correct servers accessible from the main server.

---

## Data Flow Overview
1. **File Discovery**
   - Discovers files on SFTP servers
   - Stores file metadata for tracking
   - Uses `_sftp_files` table in ClickHouse:
     - Tracks file path, name, and parent directory
     - Records SFTP server name and modification time
     - Stores discovery time and status
     - Maintains error information

2. **File Copy**
   - Copies files from SFTP servers to local storage
   - Handles different file types and patterns
   - Uses atomic rename operations for safe file transfers:
     - Creates temporary files with `.tmp` extension
     - Verifies file integrity after copy
     - Renames only after successful copy
     - Prevents partial file processing
   - Uses `_processed_files` table in PostgreSQL:
     - Records file paths and names
     - Tracks processing status and timestamps
     - Stores flow name and record type
     - Maintains error information

3. **File Processing**
   - PCAP: Processes PCAP files containing IPFIX data (outputs CSV for ClickHouse import)
   - PCMD: Parses telecom PCMD text files and converts to JSONEachRow (outputs .json.gz)
   - Converts and transforms data into usable formats
   - Handles batch processing and compression
   - Uses temporary storage for processing:
     - Creates backup files in `backup` directory
     - Maintains backup copies during processing
     - Cleans up backup files after successful processing
     - Handles large files through chunked processing
   - Uses `_processed_files` table in PostgreSQL:
     - Tracks file processing status
     - Records processing timestamps
     - Stores flow name and record type
     - Maintains error information
   - Uses error directory for failed files:
     - Moves failed files to `mistake` directory
     - Logs error details and timestamps
     - Maintains original file for debugging
     - Prevents reprocessing of failed files

4. **Data Import**
   - Imports processed files into databases
   - Manages database connections and table creation
   - Handles data validation and error logging
   - Uses error directory for failed files:
     - Moves failed files to `mistake` directory
     - Logs error details and timestamps
     - Maintains original file for debugging
     - Prevents reprocessing of failed files
   - Uses `_tasks` table in PostgreSQL:
     - Tracks file processing status
     - Records file sizes and types
     - Stores execution time and row counts
     - Maintains task completion timestamps
   - Uses `ipfix_raw` table in ClickHouse (PCAP):
     - Stores network flow records
     - Tracks flow start/end times
     - Records source/destination information
     - Maintains protocol and packet details
   - Uses `mme` table in ClickHouse (PCMD):
     - Stores PCMD records from JSONEachRow
     - `secondary_records` stored as a single JSON object (keys "0", "1", ...)
     - Per-row `task_id` (UUID) stamped during import for lineage

---

## Database Tables and Tracking
- `_sftp_files` (ClickHouse): Tracks discovered files
- `_processed_files` (PostgreSQL): Records file processing
- `_tasks` (PostgreSQL): Monitors import operations
- `ipfix_raw` (ClickHouse): Stores flow records
- `mme` (ClickHouse): Stores PCMD records
- Table structures include:
  - File metadata (name, size, timestamps)
  - Processing status and results
  - Error details and recovery attempts
  - Connection and path information

---

## ClickHouse Table Engines:
The system uses ClickHouse table engines optimized for different use cases:

## ipfix_raw Table:
# Deduplication Strategy
- **Approach**: Post-ingestion deduplication via materialized views
- **Process**: Raw data → `ipfix_raw` table → Materialized view → Aggregated table
- **Benefits**: 
  - Preserves all raw data for debugging
  - Flexible deduplication logic in materialized views
  - Better performance than ReplacingMergeTree for high-volume ingestion

# Table Partitioning
- **Partition Strategy**: By day and hour using `(event_day, event_hour)` for `ipfix_raw`
- **Partition Management**: Old partitions can be dropped automatically using TTL or manual `ALTER TABLE DROP PARTITION` commands
- **Benefits**: Improved query performance and efficient data lifecycle management

# Time-To-Live (TTL)
- **Purpose**: Automatically delete old data based on time criteria
- **Configuration**: Set on table creation using `TTL` clause
- **Current Setting**: `TTL toStartOfHour(event_ts) + toIntervalHour(1440)` (60 days retention)

# ORDER BY Configuration
- **Purpose**: Defines the primary sorting key for data storage

## mme Table:
- **Format**: Ingests JSONEachRow (both `.json` and `.json.gz` supported)
- **Task Lineage**: `task_id` is stamped per row at import time
- **Import Path**: Direct streaming via `clickhouse-client` for performance

---

## General Settings
- DAG Run Timeout
- Concurrent Runs: Limited to 1 run at a time by default
- Parallel Tasks: Some DAGs are designed to run multiple tasks in parallel within a single DAG run
- Catchup: Disabled (`catchup=False`) to prevent historical runs
- SFTP: Single connection per flow
- Memory Monitoring: 
  - Continuous operation without timeout
  - 60-second check intervals for disk space
  - Automatic DAG control based on available space
  - Uses Simple Auth Manager for API authentication

# Configurable Parameters
- End Date: Can be set via Airflow variables
- Schedule Interval: Default 5 minutes, configurable via variables
- Memory Monitoring: Continuous operation without timeout
- Retry Delay: Default 5 minutes between retries

---

## SFTP Connection Setup
docker exec -it projects-airflow-worker-1 airflow connections add '"conn_id"' \
    --conn-type 'sftp' \
    --conn-host '{host}' \
    --conn-login '{username}' \
    --conn-password '{password}' \
    --conn-port {port}

# Example of creating an SFTP connection for flow2
docker exec -it projects-airflow-worker-1 airflow connections add 'sftp_1' --conn-type 'sftp' --conn-host '172.30.128.20' --conn-login 'Tech_Airflow' --conn-password 'z2(FPara9G69' --conn-port 22

---

## Fernet Key Generation
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

---

### Airflow Variables Setup
# These variables control the behavior of your DAGs

## You can bulk load variables into Airflow from a JSON file using the Airflow CLI 
- airflow_variables.json 
# You can add or edit variabkes in Airflow CLI

## To set a variable, first enter any Airflow container (scheduler recommended)
docker exec -it "container name"
# Example:
docker exec -it airflow-server-airflow-scheduler-1 bash

# Then use the airflow variables set command:
airflow variables set "flow{number}"_variable "input"
# Example:
airflow variables set flow2_retry_delay_minutes "input"

---

## Available Variables by DAG Type:
# General

flow{number}_retry_delay_minutes  # Default: '5' - Delay between retries
# Time to wait between retry attempts in minutes

flow{number}_schedule_minutes     # Default: '5' - How often the DAG runs
# Controls the frequency of DAG execution in minutes

flow{number}_end_date # Default 'None' 
# Flow end date

flow{number}_max_errors_per_run   # Default: '3' - Maximum errors allowed per DAG run
# Controls error tolerance before DAG fails

AIRFLOW_WEBSERVER_HOST 
# Hostname or network address of the Airflow webserver (API server).
# Used by memory monitoring DAG to connect to API server

AIRFLOW_WEBSERVER_PORT 
# Port of the Airflow API server
# Used by memory monitoring DAG to connect to API server

---

## Get files DAG 

# This DAG discovers files on SFTP servers and stores their metadata

flow{number}_{type}_conn_id                   
# ID of the SFTP connection to use

flow{number}_{type}_from_date                      
# Date in YYYYMMDD format for folder filtering

flow{number}_{type}_to_date                        
# Date in YYYYMMDD format for folder filtering

---

## Copy DAGs 

flow{number}_{type}_max_files_per_run  
# Maximum number of files to process in each run

flow{number}_{type}_max_errors_per_run
# Controls error tolerance before DAG fails

flow{number}_{type}_sftp_conn_id    
# ID of the SFTP connection to use

flow{number}_{type}_profile_mask
# Regex pattern to match specific files

flow{number}_{type}_parallel_tasks
# Number of parallel tasks for processing

## Processing DAGs

flow{number}_{type}_batch_size   
# Number of records to save in each batch

flow{number}_{type}_parallel_tasks  
# Number of parallel tasks for processing

flow{number}_{type}_file_patterns    
# Comma-separated patterns to match {type} files

# Import DAGs 

# These DAGs import processed files into the database

flow{number}_{type}_file_types   
# Comma-separated list of file types to process

flow{number}_{type}_parallel_tasks
# Number of parallel tasks for import

---

## Memory Monitoring DAG 

flow{number}_min_disk_gb             
# Triggers DAG pausing when space falls below this value

flow{number}_disk_path_to_monitor    
# Directory to monitor for available space

flow{number}_controlled_dags        
# Comma-separated list of DAGs to control based on disk space

flow{number}_allow_copy_{server_name} 
# Server-specific flag indicating if copy operations are allowed
# Used and set automatically by dag

## Global Directory Variables
# pcap
{server_name}_{kts/tbls(if needed)}sftp_downloads_dir                   
{server_name}_{kts/tbls(if needed)}processed_data_dir                   
{server_name}_{kts/tbls(if needed)}backup_dir                          
{server_name}_{kts/tbls(if needed)}mistake_dir                         

---

## Directory Structure
The system uses several key directories for different purposes:

1. **/opt/airflow/sftp_downloads{dev/prod}{server_name}{kts/tbls(if needed)}**
   - Primary storage for files copied from SFTP
   - Contains raw PCAP files before processing
   - Managed by copy DAGs 

2. **/opt/airflow/mistake{dev/prod}{server_name}{kts/tbls(if needed)}**
   - Error directory for failed files
   - Contains files that failed processing or import
   - Used for debugging and error analysis
   - Prevents reprocessing of failed files

3. **/opt/airflow/processed_data{dev/prod}{server_name}{kts/tbls(if needed)}**
   - Storage for processed files
   - Contains converted CSV/JSON files
   - Used by import DAGs 
   - Final destination before database import

4. **/opt/airflow/backup{dev/prod}{server_name}{kts/tbls(if needed)}**
   - Temporary storage during processing
   - Contains backup copies during operations
   - Automatically cleaned up after successful processing
   - Prevents data loss during processing

5. **/opt/airflow/logs{dev/prod}{server_name}{kts/tbls(if needed)}**
   - Stores Airflow task and scheduler logs
   - Used by the Airflow UI to display task logs
   - Must be accessible to both the webserver and workers for log viewing

6. **/opt/airflow/config{dev/prod}{server_name}{kts/tbls(if needed)}**
   - Stores configuration files for Airflow and custom components
   - Includes authentication files, environment settings, and other config JSONs
   - Used to manage credentials, passwords, and other runtime settings

---

## DAG Dependencies and Execution Order
The system follows a specific execution order to ensure proper data flow:

1. **File Discovery**
   - Updates `_sftp_files` table
   - No dependencies on other DAGs

2. **File Copy**
   - Depends on file discovery
   - Updates `_processed_files` table
   - Controlled by flow6_memory_aware for disk space management
   - Automatically paused when disk space is low (< 80GB)

3. **File Processing**
   - Depends on file copy
   - Updates `_processed_files` table
   - Creates files in processed_data

4. **Data Import**
   - Depends on file processing 
   - Updates `_tasks` and `ipfix_raw` tables (PCAP) or `mme` table (PCMD)

5. **Disk Space Monitoring**
   - Independent monitoring DAG
   - Runs continuously with 60-second check intervals
   - Controls copy DAGs based on available disk space
   - No dependencies on other DAGs

---

## Credentials Management
Credentials are managed through Airflow connections and variables:

1. **SFTP Connections**
   - Stored in Airflow connections
   - Created using `airflow connections add` command
   - Named as `sftp_flow{number}`
   - Contains host, port, username, password

2. **Database Credentials**
   - Stored in Airflow connections
   - PostgreSQL and ClickHouse connections
   - Managed through Airflow UI or CLI

3. **Configuration Variables**
   - Stored in Airflow variables
   - Contains processing parameters
   - Managed through Airflow UI or CLI

4. **Web Interface Authentication**
   - Managed through SimpleAuthManager
   - Credentials stored in `config/simple_auth_manager_passwords.json`
   - JSON format for user credentials
   - Can be updated through configuration files
   - Supports multiple user accounts
   - Credentials are loaded at Airflow startup

---

## Docker Compose Files Overview

This project uses several Docker Compose files for different deployment scenarios:

- **docker-compose.server.{dev/prod}.yaml**:  
  This file runs the main Airflow services **and includes a local worker**.  
  Use this for all-in-one deployments, local development, or when you want the main server to also execute tasks.  
  This is suitable for small-scale or standalone setups.

- **docker-compose.core.yaml**:  
  This file runs the main Airflow services (web UI, scheduler, API, etc.) **without a local worker**.  
  Use this when you want the main server to only schedule and coordinate tasks, and have all task execution handled by remote workers (using `docker-compose.worker.yaml`).  
  This is the recommended setup for distributed or production environments.

- **docker-compose.worker.yaml**:  
  Use this file to start a **remote Airflow worker** that connects to the main server.  
  This is useful for scaling out task execution across multiple machines.  
  The worker will pick up tasks from the main server but does not run the web UI or scheduler.

Summary:
- For a distributed/production setup: use `docker-compose.core.yaml` for the main server and `docker-compose.worker.yaml` for each remote worker.
- For a single-machine or all-in-one setup: use `docker-compose.server.{dev/prod}.yaml`.

---

## Monitoring DAG Execution
DAG execution can be monitored through:

1. **Airflow Web Interface**
   - Access at http://<your-airflow-server-host>:8080
   # Replace <your-airflow-server-host> with the actual hostname or IP address of your Airflow webserver
   - View DAG runs and task status
   - Check logs and errors
   - Monitor task duration

2. **Logs**
   - Available in Airflow UI
   - Located in /opt/airflow/logs on each worker
   - Contains detailed execution information
   - Includes error traces

3. **Directory Monitoring**
   - Check /opt/airflow/sftp_downloads for new files
   - Monitor /opt/airflow/mistake for errors
   - Verify /opt/airflow/processed_data for processed files
   - Review /opt/airflow/backup for backups

4. **Flower Monitoring Tool**
   - Access at http://<your-airflow-server-host>:5555/workers
   # Replace <your-airflow-server-host> with the actual hostname or IP address of your Airflow webserver
   - Provides real-time monitoring of Celery workers, task queues, and task history
   - Useful for debugging distributed execution and checking worker health

---

### Remote Celery Workers
The system supports remote Celery workers for distributed task processing across multiple servers.

## Remote Worker Setup
- **Purpose**: Distribute task processing across multiple servers
- **Configuration**: Uses `docker-compose.worker.yml` for remote worker deployment
- **Connection**: Connects to main Airflow server via Redis and PostgreSQL
- **Concurrency**: Configurable via `AIRFLOW__CELERY__WORKER_CONCURRENCY`

## Files Required for Remote Worker
- **`docker-compose.worker.yml`**: Worker configuration and environment
- **`Dockerfile.worker`**: Worker image definition
- **`requirements.txt`**: Python dependencies
- **`.env`**: Environment variables for data directories
- **DAG files and code modules**: All DAG Python files and any imported code (e.g., the `dags/` and `dags/functions/` directories) must be present and kept in sync with the main server, so the worker can execute tasks

## Remote Worker Configuration
- **Database Connection**: Points to main server's PostgreSQL
- **Message Broker**: Connects to main server's Redis
- **API Server**: Communicates with main server's Airflow API
- **Data Directories**: Local paths for SFTP, processed data, backup, and error files
- **External Database Connections**: The worker must have connection details (host, port, credentials) for any databases accessed by DAGs, such as ClickHouse and any additional PostgreSQL databases, to read/write data as required by your workflows.

## Remote Worker Deployment Steps
1. **Copy files** to the server:

2. Create nessesiry directories

3. **Create .env file** on the server:

The `.env` file must include connection details and credentials for all services your worker needs to access. Configure the following variables:

- `WORKER_DNS_NAME`: The DNS name or hostname of this worker (used for log serving).
- `AIRFLOW__WEBSERVER__SECRET_KEY`: Secret key for Airflow webserver authentication.
- `AIRFLOW__CELERY__RESULT_BACKEND`: Connection string for Celery result backend (usually the same PostgreSQL database).
- `AIRFLOW__CELERY__BROKER_URL`: Connection string for the Celery message broker (Redis).
- `CLICKHOUSE_HOST`, `CLICKHOUSE_PORT`, `CLICKHOUSE_NATIVE_PORT`, `CLICKHOUSE_DATABASE`, `CLICKHOUSE_USER`, `CLICKHOUSE_PASSWORD`: Connection details for ClickHouse database (if used by your DAGs).
- `POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_SCHEMA`: Connection details for any additional PostgreSQL databases accessed by your DAGs.
- `REDIS_HOST`, `REDIS_PORT`: Connection details for any additional Redis instances used by your DAGs.
- `SFTP_DOWNLOADS_DIR`, `MISTAKE_DIR`, `PROCESSED_DATA_DIR`, `BACKUP_DIR`: Local paths for data directories used by your DAGs and tasks.
```

Note:
- All connection details must point to the correct servers accessible from the remote worker.

---

### Remote Worker Architecture
- **Main Server**: Scheduler, webserver, database, Redis
- **Remote Workers**: Task execution only
- **Task Distribution**: Automatic via Celery message broker
- **Load Balancing**: Tasks distributed across available workers

## Benefits
- **Scalability**: Add workers to increase processing capacity
- **Resource Distribution**: Spread load across multiple servers
- **Fault Tolerance**: Workers can be added/removed without affecting main server
- **Geographic Distribution**: Workers can be deployed in different locations

---

### Docker Compose Remote Worker: Troubleshooting & Best Practices

## Common Issues & Solutions

1. **File and Directory Permissions**
   - All files and directories (including subfolders) in your Airflow data directories (e.g., `sftp_downloads`, `processed_data`, `mistake`, `backup`, `logs`, and all DAGs and functions) must be readable and writable by the user running Airflow in the container (often UID 50000).
   - For development, you can set:
     ```bash
     sudo find location of project -type d -exec chmod 777 {} \;
     sudo find location of project -type f -exec chmod 666 {} \;
     ```
   - For production, use group permissions or set ownership to the Airflow user for better security.

2. **Network Connectivity**
   - Ensure the remote worker can connect to the main server's PostgreSQL and Redis using the correct hostnames/IPs and ports.
   - Test connectivity with `psql` (for Postgres) and `nc`/`telnet` (for Redis) from the remote worker host.
   - If using hostnames, ensure DNS resolution works inside the container (use `extra_hosts` in Docker Compose if needed).

3. **DAG and Code Synchronization**
   - The remote worker must have access to the same DAGs and any imported code (e.g., `functions/`).
   - Use volume mounts to ensure the container sees the latest code.
   - Check permissions on all code directories and files.

4. **Log Access in Airflow UI**
   - The Airflow webserver fetches logs from the worker's log server (default port 8793).
   - Ensure this port is published in `docker-compose.worker.yml`:
     ```yaml
     ports:
       - "8793:8793"
     ```
   - The worker's hostname must be resolvable from the webserver container (use DNS or `extra_hosts`).
   - If you see "Permission denied" or "connection refused" errors, check both network and file permissions.

5. **User/Group Mismatch**
   - Files created by the Airflow container may be owned by UID 50000. If you need to manage them from the host, use `sudo` or adjust ownership as needed.

6. **Restarting After Permission Changes**
   - After changing permissions or ownership, restart the worker container to ensure changes take effect.

## Quick Checklist for New Remote Workers
- [ ] PostgreSQL and Redis connection strings are correct and reachable
- [ ] All required directories are mounted and permissions are set
- [ ] DAGs and all imported code are present and readable
- [ ] Log server port (8793) is published and accessible
- [ ] Hostname resolution works between webserver and worker
- [ ] Worker container is restarted after any permission or config changes
For more details, see the full Remote Worker section above or consult the Airflow documentation.

---


## Protocol and Flow End Reason Reference

### IPFIX Protocol Numbers (IANA)
Used in ClickHouse PROTOCOL ENUM:

| ID  | Name         | Description                                    |
|-----|--------------|------------------------------------------------|
| 0   | HOPOPT       | IPv6 Hop-by-Hop Option                       |
| 1   | ICMP         | Internet Control Message                       |
| 2   | IGMP         | Internet Group Management                      |
| 3   | GGP          | Gateway-to-Gateway                            |
| 4   | IPv4         | IPv4 encapsulation                            |
| 5   | ST           | Stream                                        |
| 6   | TCP          | Transmission Control                          |
| 7   | CBT          | CBT                                           |
| 8   | EGP          | Exterior Gateway Protocol                     |
| 9   | IGP          | Any private interior gateway (Cisco IGRP)    |
| 17  | UDP          | User Datagram                                 |
| 41  | IPv6         | IPv6 encapsulation                            |
| 43  | IPv6-Route   | Routing Header for IPv6                       |
| 44  | IPv6-Frag    | Fragment Header for IPv6                      |
| 46  | RSVP         | Reservation Protocol                          |
| 47  | GRE          | Generic Routing Encapsulation                 |
| 50  | ESP          | Encap Security Payload                        |
| 51  | AH           | Authentication Header                         |
| 58  | IPv6-ICMP    | ICMP for IPv6                                |
| 59  | IPv6-NoNxt   | No Next Header for IPv6                      |
| 60  | IPv6-Opts    | Destination Options for IPv6                  |
| 88  | EIGRP        | EIGRP                                        |
| 89  | OSPF         | Open Shortest Path First                      |
| 103 | PIM          | Protocol Independent Multicast                |
| 112 | VRRP         | Virtual Router Redundancy Protocol            |
| 132 | SCTP         | Stream Control Transmission Protocol          |
| 133 | FC           | Fibre Channel                                |
| 136 | UDPLite      | UDP-Lite                                     |
| 137 | MPLS-in-IP   | MPLS-in-IP                                   |
| 255 | UNKNOWN      | Unknown/Unmapped Protocol                     |

### IPFIX Flow End Reasons (IANA)
Used in ClickHouse FLOW_END_REASON ENUM:

| ID | Name                    | Description                                  |
|----|-------------------------|----------------------------------------------|
| 0  | reserved               | Reserved value                               |
| 1  | idle timeout           | Flow terminated due to inactivity            |
| 2  | active timeout         | Flow terminated for reporting while active   |
| 3  | end of flow detected   | Flow end detected (e.g. TCP FIN flag)      |
| 4  | forced end             | External event forced termination           |
| 5  | lack of resources      | Flow terminated due to resource constraints  |
| 127| unknown                | Unknown/Unmapped reason                      |

### Usage Notes
- Protocol and flow end reason mappings are now handled by ClickHouse ENUMs
- ENUMs store both numeric ID and string name internally
- Use `toUInt16(PROTOCOL)` to get protocol ID, `toString(PROTOCOL)` to get name
- Use `toUInt8(FLOW_END_REASON)` to get reason ID, `toString(FLOW_END_REASON)` to get name
- CSV files contain only numeric IDs, conversion happens during import