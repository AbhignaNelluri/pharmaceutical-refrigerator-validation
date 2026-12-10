import csv
from pathlib import Path
from collections import defaultdict
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent

LOWER_LIMIT = 2.0
UPPER_LIMIT = 8.0

FILES = [
    "OQ-Empty-Mapping.csv",
    "PQ-Minimum-Load.csv",
    "PQ-Maximum-Load.csv",
    "Door-Opening-Study.csv",
    "Power-Failure-Study.csv"
]


def within_range(value):
    return LOWER_LIMIT <= value <= UPPER_LIMIT


def analyze_study(filename):
    readings = []
    time_groups = defaultdict(list)
    phases = {}

    # Read temperature data
    with open(BASE_DIR / filename, newline="") as file:
        for row in csv.DictReader(file):
            temperature = float(row["Temperature_C"])
            timestamp = datetime.fromisoformat(row["Timestamp"])

            readings.append(temperature)
            time_groups[timestamp].append(temperature)
            phases[timestamp] = row["Study_Phase"]

    timestamps = sorted(time_groups)

    # Verify sampling completeness
    if any(len(time_groups[t]) != 9 for t in timestamps):
        raise ValueError(f"Incomplete readings: {filename}")

    if any(
        (b - a).total_seconds() != 60
        for a, b in zip(timestamps, timestamps[1:])
    ):
        raise ValueError(f"Unexpected sampling interval: {filename}")

    # Calculate temperature compliance
    total = len(readings)
    excursions = sum(not within_range(t) for t in readings)
    compliance = ((total - excursions) / total) * 100

    # Identify timestamps with temperature excursions
    excursion_minutes = [
        t for t in timestamps
        if any(not within_range(v) for v in time_groups[t])
    ]

    # Estimate duration using one-minute sampling
    total_duration = len(excursion_minutes)

    longest_duration = 0
    current_duration = 0

    for t in timestamps:
        if any(not within_range(v) for v in time_groups[t]):
            current_duration += 1
            longest_duration = max(
                longest_duration, current_duration
            )
        else:
            current_duration = 0

    # Calculate sustained recovery time
    recovery_time = "N/A"

    recovery_points = [
        t for t in timestamps
        if phases[t] == "Recovery"
    ]

    if recovery_points and filename in (
    "Door-Opening-Study.csv",
    "Power-Failure-Study.csv"
):
        recovery_start = recovery_points[0]
        recovery_time = "Not achieved"

        last_excursion = -1

        for i, t in enumerate(recovery_points):
            if any(not within_range(v) for v in time_groups[t]):
                last_excursion = i

        next_index = last_excursion + 1

        if next_index < len(recovery_points):
            recovered_at = recovery_points[next_index]

            recovery_time = (
                recovered_at - recovery_start
            ).total_seconds() / 60

    # Assess temperature range
    status = (
        "Within range"
        if excursions == 0
        else "Excursion - Review required"
    )

    return {
        "Study": filename,
        "Total_Readings": total,
        "Out_of_Range_Readings": excursions,
        "Compliance_Percentage": round(compliance, 2),
        "Excursion_Duration_Min": total_duration,
        "Longest_Excursion_Min": longest_duration,
        "Recovery_Time_Min": recovery_time,
        "Range_Assessment": status
    }


def main():
    results = []

    print("REF-001 Advanced Temperature Analysis")
    print("=" * 50)

    for filename in FILES:
        result = analyze_study(filename)
        results.append(result)

        print("\nStudy:", filename)
        print("Total readings:", result["Total_Readings"])
        print("Excursions:", result["Out_of_Range_Readings"])
        print("Compliance:", result["Compliance_Percentage"], "%")
        print("Excursion duration:", result["Excursion_Duration_Min"], "min")
        print("Longest excursion:", result["Longest_Excursion_Min"], "min")
        print("Recovery time:", result["Recovery_Time_Min"])
        print("Assessment:", result["Range_Assessment"])

    output = BASE_DIR / "Advanced-Temperature-Analysis.csv"

    with open(output, "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nAdvanced analysis completed successfully.")
    print("Report generated:", output.name)
    print("Synthetic data - Educational simulation only.")


if __name__ == "__main__":
    main()