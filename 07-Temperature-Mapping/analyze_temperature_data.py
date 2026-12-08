import csv
from pathlib import Path
from collections import defaultdict
from statistics import mean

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


def analyze_file(filename):
    file_path = BASE_DIR / filename
    temperatures = []
    logger_data = defaultdict(list)
    locations = {}
    excursions = 0

    # Read temperature records
    with open(file_path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            temp = float(row["Temperature_C"])
            logger = row["Logger_ID"]

            temperatures.append(temp)
            logger_data[logger].append(temp)
            locations[logger] = row["Location"]

            # Check temperature excursions
            if not LOWER_LIMIT <= temp <= UPPER_LIMIT:
                excursions += 1

    if not temperatures:
        raise ValueError(f"No readings in {filename}")

    # Identify hot and cold spots by average temperature
    hot_spot = max(logger_data, key=lambda x: mean(logger_data[x]))
    cold_spot = min(logger_data, key=lambda x: mean(logger_data[x]))

    # Prepare analysis results
    result = {
        "Study": filename,
        "Total_Readings": len(temperatures),
        "Minimum_C": round(min(temperatures), 2),
        "Maximum_C": round(max(temperatures), 2),
        "Average_C": round(mean(temperatures), 2),
        "Hot_Spot": hot_spot,
        "Hot_Spot_Location": locations[hot_spot],
        "Cold_Spot": cold_spot,
        "Cold_Spot_Location": locations[cold_spot],
        "Excursion_Readings": excursions,
        "Range_Check": (
            "Within range" if excursions == 0
            else "Excursions detected"
        )
    }

    print("\n" + "=" * 50)

    for key, value in result.items():
        print(f"{key}: {value}")

    return result


def main():
    results = []

    print("REF-001 Temperature Mapping Analysis")
    print("Synthetic data - Educational simulation only")

    for filename in FILES:
        results.append(analyze_file(filename))

    # Export summary results
    output_file = BASE_DIR / "Temperature-Analysis-Summary.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nTemperature analysis completed.")
    print(f"Summary saved to: {output_file.name}")


if __name__ == "__main__":
    main()