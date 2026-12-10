import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path

LOCATIONS = {
    "dows-lake": "Dow's Lake",
    "fifth-avenue": "Fifth Avenue",
    "nac": "NAC",
}

OUTPUT_FILE = Path(__file__).parent / "data" / "sensor_readings.jsonl"


def generate_reading(device_id, location):
    return {
        "deviceId": device_id,
        "location": location,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "iceThickness": round(random.uniform(20, 40), 2),
        "surfaceTemperature": round(random.uniform(-8, 2), 2),
        "snowAccumulation": round(random.uniform(0, 10), 2),
        "externalTemperature": round(random.uniform(-15, 3), 2),
    }


def main():
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    print("Local sensor simulation started.")
    print(f"Saving readings to: {OUTPUT_FILE}")
    print("Press Ctrl+C to stop.\n")

    try:
        with OUTPUT_FILE.open("a", encoding="utf-8") as output:
            while True:
                cycle_start = time.monotonic()

                for device_id, location in LOCATIONS.items():
                    reading = generate_reading(device_id, location)
                    message = json.dumps(reading)
                    print(message, flush=True)
                    output.write(message + "\n")

                output.flush()
                elapsed = time.monotonic() - cycle_start
                time.sleep(max(0, 10 - elapsed))

    except KeyboardInterrupt:
        print("\nSimulation stopped. Your readings are saved.")


if __name__ == "__main__":
    main()