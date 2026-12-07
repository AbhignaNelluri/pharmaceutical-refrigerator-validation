import csv
import math
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Reproducible synthetic temperature data
random.seed(42)

OUTPUT_DIR = Path(__file__).resolve().parent
EQUIPMENT_ID = "REF-001"
SETPOINT = 5.0

# Data logger locations and temperature offsets
LOGGERS = {
    "DL-01": ("Upper front left", 0.45),
    "DL-02": ("Upper front right", 0.30),
    "DL-03": ("Upper rear left", -0.25),
    "DL-04": ("Upper rear right", -0.35),
    "DL-05": ("Center", 0.00),
    "DL-06": ("Lower front left", 0.20),
    "DL-07": ("Lower front right", 0.10),
    "DL-08": ("Lower rear left", -0.55),
    "DL-09": ("Lower rear right", -0.40),
}

FIELDS = [
    "Study_ID",
    "Timestamp",
    "Equipment_ID",
    "Logger_ID",
    "Location",
    "Temperature_C",
    "Load_Percentage",
    "Study_Phase",
    "Data_Source",
]


# Generate normal temperature fluctuations
def normal_temperature(minute, offset, load):
    cycling = 0.45 * math.sin(2 * math.pi * minute / 40)
    noise = random.gauss(0, 0.08)
    load_effect = load * 0.002

    return SETPOINT + offset + cycling + noise + load_effect


# Simulate temperature increase during door opening
def door_effect(elapsed):
    if elapsed < 0:
        return 0.0

    if elapsed == 0:
        return 3.2

    return 3.2 * math.exp(-elapsed / 5)


# Generate and save a mapping dataset
def generate_mapping(filename, study_id, hours, load, start):

    path = OUTPUT_DIR / filename
    minutes = hours * 60
    count = 0

    with path.open("x", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()

        for minute in range(minutes):
            timestamp = start + timedelta(minutes=minute)
            phase = "Steady-state"
            elapsed = None

            # Three routine door openings per day during PQ
            if load > 0:
                minute_of_day = minute % 1440

                for event in [480, 720, 960]:
                    difference = minute_of_day - event

                    if 0 <= difference <= 30:
                        elapsed = difference
                        phase = (
                            "Challenge" if difference == 0
                            else "Recovery"
                        )
                        break

            for logger_id, (location, offset) in LOGGERS.items():

                temperature = normal_temperature(
                    minute, offset, load
                )

                if elapsed is not None:
                    sensitivity = (
                        1.0 if "front" in location else 0.6
                    )
                    temperature += (
                        door_effect(elapsed) * sensitivity
                    )

                writer.writerow({
                    "Study_ID": study_id,
                    "Timestamp": timestamp.isoformat(),
                    "Equipment_ID": EQUIPMENT_ID,
                    "Logger_ID": logger_id,
                    "Location": location,
                    "Temperature_C": round(temperature, 2),
                    "Load_Percentage": load,
                    "Study_Phase": phase,
                    "Data_Source": "Synthetic simulation",
                })

                count += 1

    print(f"{filename}: {count:,} records generated")


# Generate separate OQ challenge studies
def generate_challenge(filename, study_id, challenge, start):

    baseline = 30

    if challenge == "door":
        duration = 1
        recovery = 30
    else:
        duration = 30
        recovery = 60

    total_minutes = baseline + duration + recovery
    path = OUTPUT_DIR / filename
    count = 0

    with path.open("x", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()

        for minute in range(total_minutes):
            timestamp = start + timedelta(minutes=minute)

            if minute < baseline:
                phase = "Baseline"
                effect = 0.0

            elif minute < baseline + duration:
                phase = "Challenge"
                elapsed = minute - baseline

                if challenge == "door":
                    effect = 3.2
                else:
                    effect = 0.13 * (elapsed + 1)

            else:
                phase = "Recovery"
                elapsed = minute - baseline - duration

                if challenge == "door":
                    effect = 3.2 * math.exp(-(elapsed + 1) / 5)
                else:
                    effect = 3.9 * math.exp(-elapsed / 12)

            for logger_id, (location, offset) in LOGGERS.items():

                temperature = normal_temperature(
                    minute, offset, 0
                )

                sensitivity = 1.0

                if challenge == "door" and "front" not in location:
                    sensitivity = 0.6

                temperature += effect * sensitivity

                writer.writerow({
                    "Study_ID": study_id,
                    "Timestamp": timestamp.isoformat(),
                    "Equipment_ID": EQUIPMENT_ID,
                    "Logger_ID": logger_id,
                    "Location": location,
                    "Temperature_C": round(temperature, 2),
                    "Load_Percentage": 0,
                    "Study_Phase": phase,
                    "Data_Source": "Synthetic simulation",
                })

                count += 1

    print(f"{filename}: {count:,} records generated")


# Execute all simulated studies
def main():

    start = datetime(2026, 1, 1, tzinfo=timezone.utc)

    filenames = [
        "OQ-Empty-Mapping.csv",
        "PQ-Minimum-Load.csv",
        "PQ-Maximum-Load.csv",
        "Door-Opening-Study.csv",
        "Power-Failure-Study.csv",
    ]

    # Protect existing datasets from accidental overwriting
    if any((OUTPUT_DIR / name).exists() for name in filenames):
        raise FileExistsError(
            "Existing datasets found. Archive them before regenerating."
        )

    generate_mapping(
        "OQ-Empty-Mapping.csv",
        "TM-01", 24, 0, start
    )

    generate_mapping(
        "PQ-Minimum-Load.csv",
        "TM-02", 72, 30,
        start + timedelta(days=2)
    )

    generate_mapping(
        "PQ-Maximum-Load.csv",
        "TM-03", 72, 80,
        start + timedelta(days=6)
    )

    generate_challenge(
        "Door-Opening-Study.csv",
        "TM-04", "door",
        start + timedelta(days=1)
    )

    generate_challenge(
        "Power-Failure-Study.csv",
        "TM-05", "power",
        start + timedelta(days=1, hours=3)
    )

    print("\nSynthetic temperature data generation completed.")
    print("Educational simulation only - not actual equipment data.")


if __name__ == "__main__":
    main()
