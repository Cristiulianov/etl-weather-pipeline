## Overview
This project demonstrates an end-to-end ETL pipeline using Python and MySQL. It extracts live weather data from the OpenWeather API, transforms and validates it, and loads it into a MySQL database for analytics.

## Features
- Extract weather data for multiple cities via REST API
- Data validation and cleaning with Python
- Load data into a relational database (MySQL)
- SQL analytics queries for insights
- Optional daily automation

## Tech Stack
- Python (`requests`, `pandas`, `mysql-connector-python`)
- MySQL
- SQL for analytics


## Project Structure
etl-weather-project/
├── extract.py
├── transform.py
├── load.py
├── etl_pipeline.py
├── schema.sql
├── requirements.txt
└── README.md

## How to Run
1. Install dependencies:
python -m pip install -r requirements.txt

2. Set your MySQL credentials in `load.py`
3. Insert your OpenWeather API key in `extract.py`
4. Run the ETL pipeline:
python etl_pipeline.py

5. Run SQL queries in MySQL for analysis