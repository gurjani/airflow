import os
import logging
import psycopg2

def get_postgres_connection():
    """Get a connection to the PostgreSQL database"""
    try:
        host = os.environ["POSTGRES_HOST"]
        port = int(os.environ["POSTGRES_PORT"])
        database = os.environ["POSTGRES_DB"]
        user = os.environ["POSTGRES_USER"]
        password = os.environ["POSTGRES_PASSWORD"]
        schema = os.environ.get("POSTGRES_SCHEMA", "airflow_dev")
    except KeyError as e:
        raise RuntimeError(f"Missing required environment variable: {e}")

    # Log connection details (do not log password for security)
    logging.info(f"🔐 Using PostgreSQL connection:")
    logging.info(f"🌐 Host: {host}")
    logging.info(f"🔌 Port: {port}")
    logging.info(f"💾 Database: {database}")
    logging.info(f"📁 Schema: {schema}")
    logging.info(f"::::::::::::::::::::::::::::::")
    
    # Create connection
    conn = psycopg2.connect(
        host=host,
        port=port,
        database=database,
        user=user,
        password=password
    )
    
    # Set the search_path to the specified schema
    with conn.cursor() as cursor:
        cursor.execute(f"SET search_path TO {schema}")
        conn.commit()
        logging.info(f"✅ Set search_path to schema: {schema}")
    
    return conn


