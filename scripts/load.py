import psycopg2
import pandas as pd

def load_to_postgres(csv_file):
    conn = psycopg2.connect(
        host="weather_etl_project-postgres-1",  # or just "postgres"
        port=5432,
        database="weather_db",
        user="postgres",
        password="postgres"
    )
    cur = conn.cursor()

    # Create table if not exists
    cur.execute("""
        CREATE TABLE IF NOT EXISTS weather_data (
            city VARCHAR(50),
            date DATE,
            temperature_max FLOAT,
            temperature_min FLOAT,
            precipitation FLOAT,
            weather_code INT
        );
    """)

    # Load CSV into DataFrame
    df = pd.read_csv(csv_file)

    # Insert rows
    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO weather_data (city, date, temperature_max, temperature_min, precipitation, weather_code)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (row['city'], row['date'], row['temperature_max'], row['temperature_min'], row['precipitation'], row['weather_code']))

    conn.commit()
    cur.close()
    conn.close()
    print(f"✅ Data loaded into Postgres ({len(df)} records).")

if __name__ == "__main__":
    csv_file = "/opt/airflow/dags/files/weather_transformed.csv"
    load_to_postgres(csv_file)
