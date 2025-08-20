import json
import pandas as pd

def transform_weather(raw_file, transformed_file):
    # Load raw JSON
    with open(raw_file, "r") as f:
        data = json.load(f)

    if not data:
        print("⚠️ No data found in raw file. Skipping transformation.")
        return None

    # Convert to DataFrame
    df = pd.DataFrame(data)

    # Ensure correct column order
    df = df[["city", "date", "temperature_max", "temperature_min", "precipitation", "weather_code"]]

    # Save as CSV
    df.to_csv(transformed_file, index=False)

    print(f"✅ Transformation complete. Records: {len(df)}")
    print(f"📂 Data saved to {transformed_file}")

    return transformed_file


if __name__ == "__main__":
    raw_file = "/opt/airflow/dags/files/weather_raw.json"
    transformed_file = "/opt/airflow/dags/files/weather_transformed.csv"
    transform_weather(raw_file, transformed_file)



