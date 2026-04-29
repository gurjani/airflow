import logging
import requests

def get_auth_token(airflow_host: str, airflow_port: str, username: str, password: str)-> str:
    """Get an auth token from the Simple Auth Manager token endpoint
    
    Args:
        airflow_host (str): Hostname of the Airflow API server
        airflow_port (str): Port of the Airflow API server
        username (str): Username for authentication
        password (str): Password for authentication
        
    Returns:
        str: Authentication token if successful, None otherwise
    """
    try:
        # Use the Simple Auth Manager token endpoint
        token_url = f"http://{airflow_host}:{airflow_port}/auth/token"
        
        # Make POST request to get token
        response = requests.post(
            token_url,
            json={
                "username": username,
                "password": password
            },
            headers={
                "Content-Type": "application/json"
            }
        )
        
        # Accept both 200 and 201 as success codes
        if response.status_code in (200, 201):
            token_data = response.json()
            token = token_data.get("access_token")
            if token:
                logging.info("Successfully obtained auth token from Simple Auth Manager")
                return token
            else:
                logging.error("No access_token in response")
                return None
        else:
            logging.error(f"Failed to get auth token: {response.status_code} - {response.text}")
            return None
            
    except Exception as e:
        logging.error(f"Error getting auth token: {str(e)}")
        return None
