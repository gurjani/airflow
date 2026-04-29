# SFTP Server Configuration

This document describes how to set up the SFTP connections for the three servers used in the Airflow data pipeline.

## SFTP Servers

### 1. Original Server (DEFAULT)
- **Connection ID**: `sftp_1`
- **Host**: `172.30.128.20`
- **Username**: `Tech_Airflow`
- **Password**: `z2(FPara9G69`
- **Root Path**: `/ipfix-archive`
- **Server Name**: `DEFAULT`
- **DAG**: `flow1_list_sftp_files`

### 2. TBLS Server
- **Connection ID**: `sftp_tbls`
- **Host**: `172.28.37.36`
- **Username**: `tech_pcmd`
- **Password**: `MvEqTFceNp94zAY5jXnh6g`
- **Root Path**: `/data-pcmd/`
- **Server Name**: `TBLS`
- **DAG**: `flow1_list_sftp_files_tbls`

### 3. KTS Server
- **Connection ID**: `sftp_kts`
- **Host**: `172.29.36.228`
- **Username**: `tech_pcmd`
- **Password**: `MvEqTFceNp94zAY5jXnh6g`
- **Root Path**: `/data-pcmd/`
- **Server Name**: `KTS`
- **DAG**: `flow1_list_sftp_files_kts`

## Airflow Connection Setup

To set up these SFTP connections in Airflow, you can use the following commands or create them in the Airflow UI:

### Command Line Setup:

```bash
# Original Server (sftp_1)
docker exec -it airflow-server-airflow-scheduler-1 airflow connections add 'sftp_1' --conn-type 'sftp' --conn-host '172.30.128.20' --conn-login 'Tech_Airflow' --conn-password 'z2(FPara9G69' --conn-port 22

# TBLS Server (sftp_tbls)
docker exec -it airflow-server-airflow-scheduler-1 airflow connections add 'sftp_tbls' --conn-type 'sftp' --conn-host '172.28.37.36' --conn-login 'tech_pcmd' --conn-password 'MvEqTFceNp94zAY5jXnh6g' --conn-port 22

# KTS Server (sftp_kts)
docker exec -it airflow-server-airflow-scheduler-1 airflow connections add 'sftp_kts' --conn-type 'sftp' --conn-host '172.29.36.228' --conn-login 'tech_pcmd' --conn-password 'MvEqTFceNp94zAY5jXnh6g' --conn-port 22
```

### Manual UI Setup:

#### For Original Server (`sftp_1`):
1. Go to Admin > Connections in Airflow UI
2. Click "+" to add a new connection
3. Fill in the details:
   - **Connection Id**: `sftp_1`
   - **Connection Type**: `SFTP`
   - **Host**: `172.30.128.20`
   - **Login**: `Tech_Airflow`
   - **Password**: `z2(FPara9G69`
   - **Port**: `22` (default)

#### For TBLS Server (`sftp_tbls`):
1. Go to Admin > Connections in Airflow UI
2. Click "+" to add a new connection
3. Fill in the details:
   - **Connection Id**: `sftp_tbls`
   - **Connection Type**: `SFTP`
   - **Host**: `172.28.37.36`
   - **Login**: `tech_pcmd`
   - **Password**: `MvEqTFceNp94zAY5jXnh6g`
   - **Port**: `22` (default)

#### For KTS Server (`sftp_kts`):
1. Go to Admin > Connections in Airflow UI
2. Click "+" to add a new connection
3. Fill in the details:
   - **Connection Id**: `sftp_kts`
   - **Connection Type**: `SFTP`
   - **Host**: `172.29.36.228`
   - **Login**: `tech_pcmd`
   - **Password**: `MvEqTFceNp94zAY5jXnh6g`
   - **Port**: `22` (default)

## Airflow Variables

The following variables have been added to `airflow_variables.json`:

### TBLS Variables:
- `flow1_tbls_retry_delay_minutes`: "5"
- `flow1_tbls_schedule_minutes`: "5"
- `flow1_tbls_end_date`: null
- `flow1_tbls_sftp_conn_id`: "sftp_tbls"
- `flow1_tbls_from_date`: "20250701"
- `flow1_tbls_to_date`: "20250703"

### KTS Variables:
- `flow1_kts_retry_delay_minutes`: "5"
- `flow1_kts_schedule_minutes`: "5"
- `flow1_kts_end_date`: null
- `flow1_kts_sftp_conn_id`: "sftp_kts"
- `flow1_kts_from_date`: "20250701"
- `flow1_kts_to_date`: "20250703"

## DAG Files

Three separate DAG files handle file discovery:

1. **flow1_list_sftp_files.py** - Original server (DEFAULT)
2. **flow1_list_sftp_files_tbls.py** - TBLS server
3. **flow1_list_sftp_files_kts.py** - KTS server

## Database Schema

Files from different SFTP servers are differentiated in the ClickHouse `_sftp_files` table using the `sftp_name` column:
- Original server files: `sftp_name = 'DEFAULT'`
- TBLS server files: `sftp_name = 'TBLS'`
- KTS server files: `sftp_name = 'KTS'`

## Testing

After setting up the connections and importing the variables:

1. Import the Airflow variables: `airflow variables import airflow_variables.json`
2. Enable the new DAGs in the Airflow UI
3. Test the connections by running the DAGs manually
4. Check the ClickHouse `_sftp_files` table to verify files are being discovered with the correct `sftp_name` values

## Notes

- Both TBLS and KTS servers use the same host (172.28.37.36) and credentials but are treated as separate servers in the system
- The `server_name` parameter in the DAG configuration determines how files are labeled in the database
- Each server can have different date ranges and scheduling configurations through the Airflow variables
