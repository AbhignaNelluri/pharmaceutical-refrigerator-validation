import csv
from datetime import datetime
from pathlib import Path
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "Temperature-Graphs"
OUTPUT_DIR.mkdir(exist_ok=True)

FILES = {
    "OQ-Empty-Mapping.csv": "OQ Empty Chamber Mapping",
    "PQ-Minimum-Load.csv": "PQ Minimum Load Mapping",
    "PQ-Maximum-Load.csv": "PQ Maximum Load Mapping",
    "Door-Opening-Study.csv": "Door Opening Study",
    "Power-Failure-Study.csv": "Power Failure Study"
}

LOWER_LIMIT = 2.0
UPPER_LIMIT = 8.0
SETPOINT = 5.0


def plot_study(filename, title):
    logger_data = {}

    # Read temperature measurements
    with open(BASE_DIR / filename, encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            logger = row["Logger_ID"]
            timestamp = datetime.fromisoformat(row["Timestamp"])
            temperature = float(row["Temperature_C"])

            logger_data.setdefault(logger, []).append(
                (timestamp, temperature)
            )

    # Create temperature graph
    fig, ax = plt.subplots(figsize=(14, 7))

    start = min(
        timestamp
        for readings in logger_data.values()
        for timestamp, temperature in readings
    )

    for logger, readings in sorted(logger_data.items()):
        readings.sort()

        elapsed = [
            (timestamp - start).total_seconds() / 60
            for timestamp, temperature in readings
        ]

        temperatures = [
            temperature for timestamp, temperature in readings
        ]

        ax.plot(elapsed, temperatures, label=logger,
                linewidth=0.9)

    # Display acceptance limits and setpoint
    ax.axhline(UPPER_LIMIT, color="red",
               linestyle="--", label="Upper limit: 8°C")

    ax.axhline(LOWER_LIMIT, color="blue",
               linestyle="--", label="Lower limit: 2°C")

    ax.axhline(SETPOINT, color="green",
               linestyle=":", label="Setpoint: 5°C")

    ax.set_title(f"REF-001 | {title}")
    ax.set_xlabel("Elapsed Time (Minutes)")
    ax.set_ylabel("Temperature (°C)")
    ax.grid(alpha=0.25)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1))

    fig.text(
        0.5, 0.01,
        "Synthetic data - Educational simulation only",
        ha="center", fontsize=9
    )

    fig.tight_layout(rect=(0, 0.04, 1, 1))

    # Save graph
    output_file = OUTPUT_DIR / filename.replace(".csv", ".png")

    fig.savefig(output_file, dpi=200, bbox_inches="tight")
    plt.close(fig)

    print(f"Graph generated: {output_file.name}")


def main():
    print("REF-001 Temperature Mapping Graphs")

    for filename, title in FILES.items():
        plot_study(filename, title)

    print("All five graphs generated successfully.")
    print("Educational simulation only.")


if __name__ == "__main__":
    main()