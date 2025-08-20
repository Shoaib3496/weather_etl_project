import requests
import json

def extract_weather(cities):
    api_url = "https://api.open-meteo.com/v1/forecast"
    all_data = []

    for city in cities:
        lat, lon = city['lat'], city['lon']
        print(f"🌍 Fetching data for {city['name']} ({lat}, {lon})...")

        params = {
            "latitude": lat,
            "longitude": lon,
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,weathercode",
            "timezone": "Asia/Kolkata"
        }

        response = requests.get(api_url, params=params)
        print(f"   ↳ Status Code: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            daily = data.get('daily', {})
            dates = daily.get('time', [])

            for i in range(len(dates)):
                all_data.append({
                    "city": city['name'],
                    "date": dates[i],
                    "temperature_max": daily.get('temperature_2m_max', [None])[i],
                    "temperature_min": daily.get('temperature_2m_min', [None])[i],
                    "precipitation": daily.get('precipitation_sum', [None])[i],
                    "weather_code": daily.get('weathercode', [None])[i]
                })
        else:
            print(f"❌ Failed to fetch data for {city['name']}")

    # Save extracted data
    output_file = "/opt/airflow/dags/files/weather_raw.json"
    with open(output_file, "w") as f:
        json.dump(all_data, f, indent=2)

    print(f"✅ Extraction complete. Total records: {len(all_data)}")
    print(f"📂 Data saved to {output_file}")

    return output_file


if __name__ == "__main__":
    # Example cities
    cities = [
        {"name": "Delhi", "lat": 28.6139, "lon": 77.2090},
        {"name": "Mumbai", "lat": 19.0760, "lon": 72.8777},
        {"name": "Bengaluru", "lat": 12.9716, "lon": 77.5946}
    ]

    extract_weather(cities)


