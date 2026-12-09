"""Validate and print the de-identified WordFreq completion observations."""

import csv
from decimal import Decimal
from pathlib import Path


def main() -> None:
    results = Path(__file__).with_name("public-results.csv")
    with results.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))

    if not rows or len({row["run"] for row in rows}) != len(rows):
        raise ValueError("Expected at least one observation and distinct run IDs")

    print("| Run | EC2 worker | Scale-out step | Conservative completion interval |")
    print("| --- | --- | ---: | ---: |")
    for row in rows:
        lower = Decimal(row["completion_lower_seconds"])
        upper = Decimal(row["completion_upper_seconds"])
        if not lower.is_finite() or not upper.is_finite() or not 0 <= lower < upper:
            raise ValueError(f"Invalid completion interval for {row['run']}")

        scale_out = int(row["scale_out_step"])
        print(f"| {row['run']} | `{row['instance_type']}` | +{scale_out} | ({lower}, {upper}] s |")


if __name__ == "__main__":
    main()
