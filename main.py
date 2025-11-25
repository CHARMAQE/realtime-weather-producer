import requests
import json
import logging
import time
from quixstreams import Application

def get_weather_data():
    response = requests.get(
        "http://api.open-meteo.com/v1/forecast",
        params={
            "latitude": 51.5,
            "longitude": -0.11,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"  # Fixed typo and added more params
        }
    )
    return response.json() 

def main():
    app = Application(
    broker_address="localhost:9092",
    loglevel="DEBUG"
    )

    with app.get_producer() as producer:
        while True:
            weather = get_weather_data()
            logging.debug(f"Weather data retrieved: {weather}")
            producer.produce(
                topic="weather-data_demo",
                key="London",
                value=json.dumps(weather)
            )
            logging.info("Produced. Sleeping ...")
            time.sleep(900)  # Send data every 15 minutes

    print("Weather data sent to Kafka successfully!") 

if __name__ == "__main__":
    logging.basicConfig(level="DEBUG")
    main()