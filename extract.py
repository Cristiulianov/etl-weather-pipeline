import requests
import pandas as pd
from datetime import datetime
from transform import transform_weather_data

API_KEY = "8a24ed55effbc0eb53f7863da6377aad"
CITIES = ["Bucharest", "Tulcea", "Constanta", "Cluj-Napoca", "Iasi"]

def extract_weather_data():
    records = []

    for city in CITIES:
        url = (f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={API_KEY}&units=metric")
        
        response = requests.get(url)
        data = response.json()
         
        record = {
            "city": city,
            "temperature_celsius": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "weather_description": data["weather"][0]["description"],
            "recorded_at": datetime.fromtimestamp(data["dt"])
        }
        
        records.append(record)

    df = pd.DataFrame(records)
    return df

if __name__ == "__main__":
    df = extract_weather_data()
    print(df)

df = extract_weather_data()
df_clean = transform_weather_data(df)
print(df_clean)
