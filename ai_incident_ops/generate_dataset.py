"""Utility script used to generate a synthetic CSV of incidents.

The original version lived at the project root; it has been refactored so that
other tools (including tests) can call the generator programmatically.
"""

import argparse
import random
from datetime import datetime, timedelta
from pathlib import Path
from typing import List

import pandas as pd


DEFAULT_MACHINES: List[str] = [
    "Furnace 1",
    "Furnace 2",
    "Furnace 3",
    "Conveyor A",
    "Robot Cell 2",
    "Press Machine 4",
]

DEFAULT_DESCRIPTIONS: List[str] = [
    "Operator noticed abnormal temperature spike",
    "Burner valve failed to respond to PLC signal",
    "Sensor returned intermittent readings",
    "Robot stopped mid cycle",
    "Motor vibration increased suddenly",
    "Unexpected pressure drop detected",
]

DEFAULT_SEVERITY = ["low", "medium", "high"]


def create_dataset(
    output_file: Path = Path("data/incidents.csv"),
    num_records: int = 200,
) -> pd.DataFrame:
    """Generate a DataFrame containing synthetic incident records.

    Args:
        output_file: where to write the CSV file (parent directory will be
            created if necessary).
        num_records: how many rows to produce.

    Returns:
        The pandas DataFrame that was written.
    """

    rows = []
    now = datetime.now()

    for i in range(num_records):
        incident = {
            "incident_id": i,
            "timestamp": now - timedelta(minutes=random.randint(0, 50000)),
            "description": random.choice(DEFAULT_DESCRIPTIONS),
            "machine": random.choice(DEFAULT_MACHINES),
            "severity": random.choice(DEFAULT_SEVERITY),
        }
        rows.append(incident)

    df = pd.DataFrame(rows)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)
    return df


def main(args=None):
    parser = argparse.ArgumentParser(description="Generate a sample incident dataset.")
    parser.add_argument(
        "--output", type=Path, default=Path("data/incidents.csv"), help="CSV file to write"
    )
    parser.add_argument(
        "--count", type=int, default=200, help="Number of rows to generate"
    )
    parsed = parser.parse_args(args=args)

    df = create_dataset(parsed.output, parsed.count)
    print(f"Dataset created at {parsed.output} ({len(df)} records)")


if __name__ == "__main__":
    main()
