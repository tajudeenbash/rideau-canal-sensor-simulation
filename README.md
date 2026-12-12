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
## Configuration

Create a `.env` file in the project root directory with the following environment variables:

```env
DOWS_LAKE_CONNECTION_STRING=your_device_connection_string
FIFTH_AVENUE_CONNECTION_STRING=your_device_connection_string
NAC_CONNECTION_STRING=your_device_connection_string
```

Obtain the individual device connection strings from Azure IoT Hub under Device Management > Devices.

Ensure that `.env` is excluded from Git using `.gitignore`. Never publish actual connection strings or access keys.

## Simulation Behaviour

- Monitoring locations: 3
- Reporting interval: 10 seconds
- Simulation duration: Approximately 30 minutes
- Readings per device: 181
- Maximum total messages: 543
- Local output: `data/sensor_readings.jsonl`

Press Ctrl+C to stop the simulator early.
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