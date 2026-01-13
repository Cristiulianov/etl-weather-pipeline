import pandas as pd

def transform_weather_data(df: pd.DataFrame) -> pd.DataFrame:

    df = df.dropna(subset=["temperature_celsius", "humidity"])

    df["temperature_celsius"] = df["temperature_celsius"].astype(float)
    df["humidity"] = df["humidity"].astype(int)

    df["city"] = df["city"].str.title()
    df["weather_description"] = df["weather_description"].str.lower()

    df =df[(df["temperature_celsius"] >= -50) & (df["temperature_celsius"] <= 60)]

    return df