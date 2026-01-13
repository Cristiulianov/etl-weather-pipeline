import mysql.connector
import pandas as pd

def load_to_mysql(df: pd.DataFrame):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Quantum123098",
        database="weather"
    )

    cursor = connection.cursor()

    insert_query ="""
    INSERT INTO weather_data (city, temperature_celsius, humidity, weather_description, recorded_at)
    VALUES (%s, %s, %s, %s, %s)
    """
    data = [
        (row.city,
         row.temperature_celsius,
         row.humidity,
         row.weather_description,
         row.recorded_at
         )
         for row in df.itertuples(index=False)
    ]

    cursor.executemany(insert_query, data)
    connection.commit()

    cursor.close()
    connection.close()
