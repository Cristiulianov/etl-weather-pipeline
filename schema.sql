CREATE TABLE IF NOT EXISTS weather_data (
    id AUTO_INCREMENT PRIMARY KEY,
    city VARCHAR(50),
    temperature_celsius FLOAT,
    humidity INT,
    weather_description VARCHAR(50),
    recorded_at TIMESTAMP,
    ingestion_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);