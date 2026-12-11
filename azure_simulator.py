import json
import os
import time
from pathlib import Path

from azure.iot.device import IoTHubDeviceClient, Message
from dotenv import load_dotenv

from sensor_simulator import generate_reading

BASE_DIR = Path(__file__).parent
OUTPUT_FILE = BASE_DIR / "data" / "sensor_readings.jsonl"

load_dotenv(BASE_DIR / ".env")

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

    clients = {}
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    try:
        for device_id, _, variable in DEVICES:
            client = IoTHubDeviceClient.create_from_connection_string(
                os.environ[variable],
                websockets=True
            )
            clients[device_id] = client
            client.connect()
            print(f"CONNECTED: {device_id}", flush=True)

        print("Sending every 10 seconds for 2 minutes.")
        print("Press Ctrl+C to stop early.")

        # A short, bounded test: 12 readings per device.
        with OUTPUT_FILE.open("a", encoding="utf-8") as output:
            for cycle in range(181):
                cycle_start = time.monotonic()

                for device_id, location, _ in DEVICES:
                    reading = generate_reading(device_id, location)
                    payload = json.dumps(reading)

                    message = Message(payload)
                    message.content_encoding = "utf-8"
                    message.content_type = "application/json"

                    clients[device_id].send_message(message)

                    output.write(payload + "\n")
                    output.flush()

                    print(
                        f"SENT: {device_id} | {reading['timestamp']}",
                        flush=True
                    )

                if cycle < 180:
                    elapsed = time.monotonic() - cycle_start
                    time.sleep(max(0, 10 - elapsed))

        print("Test complete: 36 messages sent.")

    except KeyboardInterrupt:
        print("\nStopped by user.")

    except Exception as error:
        print(f"Stopped: {type(error).__name__}")

    finally:
        for device_id, client in clients.items():
            try:
                client.shutdown()
            except Exception:
                print(f"Cleanup warning: {device_id}")


if __name__ == "__main__":
    main()