@'
# Rideau Canal Sensor Simulation

## Overview
A Python-based IoT sensor simulator for the Rideau Canal Monitoring System using Microsoft Azure.

## Monitoring Locations
- Dow's Lake
- Fifth Avenue
- National Arts Centre (NAC)

## Sensor Measurements
- Ice thickness
- Surface temperature
- External temperature
- Snow accumulation

## Architecture
Python Simulator -> Azure IoT Hub -> Azure Stream Analytics -> Cosmos DB and Blob Storage -> Web Dashboard

## Installation

python -m venv .venv

.\.venv\Scripts\python.exe -m pip install azure-iot-device python-dotenv

## Configuration
Create a local .env file with your Azure IoT device connection settings. Never publish credentials.

## Run the Simulator

.\.venv\Scripts\python.exe azure_simulator.py

## Test IoT Connection

.\.venv\Scripts\python.exe test_iot_connection.py

## Technologies
- Python
- Azure IoT Hub
- Azure Stream Analytics
- Azure Cosmos DB
- Azure Blob Storage
- GitHub

## Related Repositories
- https://github.com/tajudeenbash/rideau-canal-monitoring
- https://github.com/tajudeenbash/rideau-canal-dashboard

## Security
Credentials are stored in environment variables and excluded from Git.

## Disclaimer
All sensor readings are simulated for educational purposes.

## Author
Bashiru Tajudeen Opeyemi
Algonquin College
Cloud Development and Operations
December 2026
'@ | Set-Content README.md -Encoding UTF8