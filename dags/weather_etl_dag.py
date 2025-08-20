from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import os
import subprocess

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

dag = DAG(
    "weather_etl_pipeline",
    default_args=default_args,
    description="Weather ETL pipeline",
    schedule_interval="@daily",
    start_date=datetime(2025, 1, 1),
    catchup=False,
)

def run_extract():
    subprocess.run(["python3", "/opt/airflow/dags/scripts/extract.py"], check=True)

def run_transform():
    subprocess.run(["python3", "/opt/airflow/dags/scripts/transform.py"], check=True)

def run_load():
    subprocess.run(["python3", "/opt/airflow/dags/scripts/load.py"], check=True)

extract_task = PythonOperator(
    task_id="extract_weather_data", python_callable=run_extract, dag=dag
)

transform_task = PythonOperator(
    task_id="transform_weather_data", python_callable=run_transform, dag=dag
)

load_task = PythonOperator(
    task_id="load_weather_data", python_callable=run_load, dag=dag
)

extract_task >> transform_task >> load_task


