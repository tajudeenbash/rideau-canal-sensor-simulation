import os
from pathlib import Path

from azure.iot.device import IoTHubDeviceClient, Message
from dotenv import load_dotenv

from sensor_simulator import generate_reading
import json

load_dotenv(Path(__file__).parent / ".env")

DEVICES = [
    ("dows-lake", "Dow's Lake", "DOWS_LAKE_CONNECTION_STRING"),
    ("fifth-avenue", "Fifth Avenue", "FIFTH_AVENUE_CONNECTION_STRING"),
    ("nac", "NAC", "NAC_CONNECTION_STRING"),
]


def main():
    missing = [
        variable
        for _, _, variable in DEVICES
        if not os.getenv(variable, "").strip()
    ]

    if missing:
        print("Missing configuration: " + ", ".join(missing))
        return

    for device_id, location, variable in DEVICES:
        client = None

        try:
            print(f"Connecting: {device_id}", flush=True)

            client = IoTHubDeviceClient.create_from_connection_string(
                os.environ[variable],
                websockets=True
            )
            client.connect()

            reading = generate_reading(device_id, location)
            message = Message(json.dumps(reading))
            message.content_encoding = "utf-8"
            message.content_type = "application/json"

            client.send_message(message)
            print(f"SENT: {device_id}", flush=True)

        except Exception as error:
            # Print the error type without exposing connection strings.
            print(f"FAILED: {device_id} ({type(error).__name__})")

        finally:
            if client is not None:
                try:
                    client.shutdown()
                except Exception:
                    print(f"Cleanup warning: {device_id}")


if __name__ == "__main__":
    main()