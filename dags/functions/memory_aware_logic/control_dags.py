import logging
import time
import socket
import os
import json
from airflow.sdk import Variable
from functions.authentication.token_auth import get_auth_token
import requests

def list_airflow_dags(airflow_api_url: str, headers: dict) -> list:
    try:
        response = requests.get(f"{airflow_api_url}/dags", headers=headers)
        if response.status_code == 200:
            dags = response.json().get('dags', [])
            logging.info("Available DAGs:")
            for dag in dags:
                logging.info(f"- {dag.get('dag_id')} (paused: {dag.get('is_paused')})")
            return [dag.get('dag_id') for dag in dags]
        else:
            logging.warning(f"Could not list DAGs: {response.status_code} - {response.text}")
            return []
    except Exception as e:
        logging.warning(f"Error listing DAGs: {str(e)}")
        return []

def pause_unpause_dags(context, airflow_api_url: str, dags_to_control: list, has_space: bool, headers: dict, get_auth_token: callable, airflow_host: str, airflow_port: str, airflow_username: str, airflow_password: str) -> None:
    for dag_id in dags_to_control:
        dag_id = dag_id.strip()
        try:
            response = requests.get(f"{airflow_api_url}/dags/{dag_id}", headers=headers)
            if response.status_code == 200:
                dag_info = response.json()
                is_paused = dag_info.get('is_paused', False)
                if has_space and is_paused:
                    logging.info(f" Enabling DAG {dag_id} - sufficient disk space available")
                    requests.patch(f"{airflow_api_url}/dags/{dag_id}", json={"is_paused": False}, headers=headers)
                elif not has_space and not is_paused:
                    logging.warning(f" Pausing DAG {dag_id} - insufficient disk space")
                    requests.patch(f"{airflow_api_url}/dags/{dag_id}", json={"is_paused": True}, headers=headers)
            else:
                logging.warning(f" Could not get status for DAG {dag_id}: {response.status_code} - {response.text}")
                if response.status_code in (401, 403):
                    auth_token = get_auth_token(airflow_host, airflow_port, airflow_username, airflow_password)
                    if auth_token:
                        headers['Authorization'] = f"Bearer {auth_token}"
                        logging.info("Refreshed auth token")
        except Exception as e:
            logging.warning(f" Error managing DAG {dag_id}: {str(e)}")

def dag_controller(**context) -> None:
    """Monitor disk space and control DAG execution"""
    server_name = socket.gethostname()
    logging.info(f"Starting disk monitor on server: {server_name}")

    airflow_host = os.getenv('AIRFLOW_WEBSERVER_HOST', default='airflow-apiserver-dev')
    airflow_port = os.getenv('AIRFLOW_WEBSERVER_PORT', default='8080')
    airflow_api_url = f"http://{airflow_host}:{airflow_port}/api/v2"
    credentials_path = os.getenv('CREDENTIALS_PATH', '/opt/airflow/custom_passwords.json')
    logging.info(f"Reading credentials from: {credentials_path}")
    try:
        with open(credentials_path, 'r') as f:
            credentials = json.load(f)
            airflow_username = next(iter(credentials))
            airflow_password = credentials[airflow_username]
            logging.info(f"Successfully read credentials for user: {airflow_username}")
    except Exception as e:
        logging.error(f"Error reading credentials file: {str(e)}")
        return
    auth_token = get_auth_token(airflow_host, airflow_port, airflow_username, airflow_password)
    if not auth_token:
        logging.error("Failed to get auth token, cannot proceed with API requests")
        return
    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f"Bearer {auth_token}"
    }
    logging.info(f"Using Airflow API URL: {airflow_api_url}")
    try:
        test_response = requests.get(
            f"{airflow_api_url}/version",
            headers=headers,
            timeout=10
        )
        logging.info(f"Test connection response: {test_response.status_code} - {test_response.text}")
    except Exception as e:
        logging.error(f"Error testing connection: {str(e)}")
    from functions.memory_aware_logic.disk_monitoring import check_disk_availability
    run_duration_seconds = 600  # Run for approximately 10 minutes per DAG run
    end_time = time.time() + run_duration_seconds
    while time.time() < end_time:
        has_space = check_disk_availability(context)
        Variable.set(f"allow_copy_{server_name}", str(has_space).lower())
        dags_to_control = Variable.get(
            "flow5_controlled_dags",
            default="flow2_copy_pcap_files,flow2_copy_pcmd_kts_files,flow2_copy_pcmd_tbls_files",
        ).split(",")
        list_airflow_dags(airflow_api_url, headers)
        pause_unpause_dags(context, airflow_api_url, dags_to_control, has_space, headers, get_auth_token, airflow_host, airflow_port, airflow_username, airflow_password)
        time.sleep(60)