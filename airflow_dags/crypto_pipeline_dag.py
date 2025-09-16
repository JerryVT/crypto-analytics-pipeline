import os

import sys

sys.path.append("/opt/airflow/scripts")

from extract_crypto import fetch_crypto_data
from load_data import run_loader

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
from dotenv import load_dotenv


# Load environment variables from .env file
load_dotenv()

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

## Setting up Postgres connection parameters from environment variables
HOST = os.getenv("POSTGRES_HOST", "localhost")
DATABASE = os.getenv("POSTGRES_DB", "crypto_db")
USER = os.getenv("POSTGRES_USER")
PASSWORD = os.getenv("POSTGRES_PASSWORD")
TABLE_NAME = os.getenv("RAW_POSTGRESDB_TABLE_NAME", "raw.crypto_prices")

CONN_PARAMS = {
    "host": HOST,
    "database": DATABASE,
    "user": USER,
    "password": PASSWORD,
}

## Define the DAG

with DAG(
    dag_id="crypto_pipeline_dag",
    default_args=default_args,
    description="Pipeline: Extract crypto data -> Load Postgres "
    "-> Transform with dbt",
    schedule_interval=timedelta(days=1),
    start_date=datetime(2025, 9, 16),
    catchup=False,
    tags=["crypto", "ETL", "dbt"],
) as dag:

    # 1. Task to extract crypto data
    extract_task = PythonOperator(
        task_id="extract_crypto_data", python_callable=fetch_crypto_data
    )

    # 2. Task to load data into Postgres
    load_task = PythonOperator(
        task_id="load_data_to_postgres",
        python_callable=run_loader,
        # op_args=[None, TABLE_NAME, CONN_PARAMS],
    )

    # 3. Task to run dbt transformations
    dbt_run_task = BashOperator(
        task_id="dbt_run",
        bash_command="cd /opt/airflow/dbt && dbt run --profiles-dir .",
    )

    # 4. Task to test dbt models
    dbt_test_task = BashOperator(
        task_id="dbt_test",
        bash_command="cd /opt/airflow/dbt && dbt test --profiles-dir .",
    )

    # DAG order
    extract_task >> load_task >> dbt_run_task >> dbt_test_task
