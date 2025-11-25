# Weather Data to Kafka Producer - Summary

This Python application fetches real-time weather data from the Open-Meteo API and streams it to Apache Kafka using QuixStreams.

## What It Does

The app collects weather data for London (temperature, humidity, wind speed) every 15 minutes and publishes it to a Kafka topic called `weather-data_demo`. It uses Docker Compose to run Kafka and Zookeeper locally.

## Key Components

- **Data Source**: Open-Meteo API (free, no API key needed)
- **Streaming**: QuixStreams library for Kafka integration
- **Infrastructure**: Docker-based Kafka cluster
- **Data Format**: JSON messages with weather metrics

## Quick Start

1. Install dependencies: `pip install -r requirements.txt`
2. Start Kafka: `docker-compose up -d`
3. Run producer: `python main.py`
4. Monitor messages: 
```bash
docker exec -it send_to_kafka-kafka-1 kafka-console-consumer \
  --bootstrap-server localhost:9092 \
  --topic weather-data_demo \
  --from-beginning
```

## Use Case

This project demonstrates a basic real-time data pipeline pattern - fetching data from an external API and streaming it to Kafka for downstream processing or analysis.