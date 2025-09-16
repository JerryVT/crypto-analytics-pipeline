FROM apache/airflow:2.9.3-python3.11

USER root
RUN apt-get update && apt-get install -y libpq-dev gcc && rm -rf /var/lib/apt/lists/*
USER airflow

COPY requirements.txt .
RUN pip install --no-cache-dir --prefer-binary -r requirements.txt

COPY airflow_dags/ /opt/airflow/dags/
COPY scripts/ /opt/airflow/scripts/
COPY dbt/ /opt/airflow/dbt/
