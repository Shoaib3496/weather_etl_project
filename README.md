# Weather ETL Project

This project extracts daily weather data from Open-Meteo API, transforms it, and loads it into PostgreSQL using Airflow.

## Setup

1. Clone the repo
2. Run: `docker-compose up --build`
3. Open Airflow at `http://localhost:8080`
4. Trigger DAG: `weather_etl_dag`
5. Check PostgreSQL database `weather_db` for table `weather_data`