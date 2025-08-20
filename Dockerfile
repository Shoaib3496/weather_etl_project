FROM apache/airflow:2.7.1
USER root
RUN pip install --no-cache-dir pandas requests sqlalchemy psycopg2-binary
USER airflow