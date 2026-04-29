import os
import logging
from clickhouse_driver import Client

def get_clickhouse_native_client():
    """Get ClickHouse native client connection"""
    try:
        clickhouse_host = os.environ["CLICKHOUSE_HOST"]
        clickhouse_port = int(os.environ["CLICKHOUSE_NATIVE_PORT"])
        clickhouse_database = os.environ["CLICKHOUSE_DATABASE"]
        clickhouse_user = os.environ["CLICKHOUSE_USER"]
        clickhouse_password = os.environ["CLICKHOUSE_PASSWORD"]
    except KeyError as e:
        raise RuntimeError(f"Missing required environment variable: {e}")
    
    logging.info(f"🔐 Using ClickHouse native client connection:")
    logging.info(f"🌐 Host: {clickhouse_host}")
    logging.info(f"🔌 Port: {clickhouse_port}")
    logging.info(f"💾 Database: {clickhouse_database}")
    logging.info(f"::::::::::::::::::::::::::::::")
    
    client = Client(
        host=clickhouse_host,
        port=clickhouse_port,
        database=clickhouse_database,
        user=clickhouse_user,
        password=clickhouse_password,
        settings={'use_numpy': False}
    )
    
    return client