
import json
import os
import time
from pathlib import Path

from azure.iot.device import IoTHubDeviceClient, Message
from dotenv import load_dotenv

from sensor_simulator import generate_reading

# Define the project directory and local telemetry output file.
BASE_DIR = Path(__file__).parent
OUTPUT_FILE = BASE_DIR / "data" / "sensor_readings.jsonl"

# Load credentials securely from the local environment file.
load_dotenv(BASE_DIR / ".env")

# Configure the simulation duration and reporting interval.
TOTAL_CYCLES = 181
INTERVAL_SECONDS = 10

# Define monitoring locations and their environment variables.
DEVICES = [
    ("dows-lake", "Dow's Lake", "DOWS_LAKE_CONNECTION_STRING"),
    ("fifth-avenue", "Fifth Avenue", "FIFTH_AVENUE_CONNECTION_STRING"),
    ("nac", "NAC", "NAC_CONNECTION_STRING"),
]


def main():
    """Generate and transmit simulated telemetry to Azure IoT Hub."""

    # Validate required connection settings before connecting.
    missing = [
        variable
        for _, _, variable in DEVICES
        if not os.getenv(variable, "").strip()
    ]

    if missing:
        print("Missing configuration: " + ", ".join(missing))
        return

    clients = {}
    messages_sent = 0

    # Create the local data directory if it does not exist.
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    try:
        # Establish an IoT Hub connection for each device.
        for device_id, _, variable in DEVICES:
            client = IoTHubDeviceClient.create_from_connection_string(
                os.environ[variable],
                websockets=True
            )

            clients[device_id] = client
            client.connect()
            print(f"CONNECTED: {device_id}", flush=True)

        print("Sending every 10 seconds for approximately 30 minutes.")
        print("Press Ctrl+C to stop early.")

        # Generate telemetry and retain a local JSON Lines backup.
        with OUTPUT_FILE.open("a", encoding="utf-8") as output:

            for cycle in range(TOTAL_CYCLES):
                cycle_start = time.monotonic()

                for device_id, location, _ in DEVICES:

                    # Generate simulated environmental measurements.
                    reading = generate_reading(device_id, location)
                    payload = json.dumps(reading)

                    # Configure the IoT message as JSON.
                    message = Message(payload)
                    message.content_encoding = "utf-8"
                    message.content_type = "application/json"

                    # Send telemetry to Azure IoT Hub.
                    clients[device_id].send_message(message)
                    messages_sent += 1

                    # Save a local copy for troubleshooting.
                    output.write(payload + "\n")
                    output.flush()

                    print(
                        f"SENT: {device_id} | {reading['timestamp']}",
                        flush=True
                    )

                # Maintain the ten-second reporting interval.
                if cycle < TOTAL_CYCLES - 1:
                    elapsed = time.monotonic() - cycle_start
                    time.sleep(max(0, INTERVAL_SECONDS - elapsed))

        print(f"Test complete: {messages_sent} messages sent.")

    except KeyboardInterrupt:
        # Allow the user to stop the simulation safely.
        print("\nStopped by user.")

    except Exception as error:
        # Report errors without exposing connection credentials.
        print(f"Stopped: {type(error).__name__}")

    finally:
        # Release all IoT Hub connections.
        for device_id, client in clients.items():
            try:
                client.shutdown()
            except Exception:
                print(f"Cleanup warning: {device_id}")

        print(f"Total messages sent: {messages_sent}")


if __name__ == "__main__":
    main()
