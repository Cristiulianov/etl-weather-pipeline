from extract import extract_weather_data
from transform import transform_weather_data
from load import load_to_mysql

def run_etl():

    df_raw = extract_weather_data()
    df_clean = transform_weather_data(df_raw)
    load_to_mysql(df_clean)
    print("ETL pipeline completed successfully.")

if __name__ == "__main__":
    run_etl()