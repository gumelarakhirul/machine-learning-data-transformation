"""Check the input data without fitting models or changing files."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_rows(filename, required):
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = set(required).difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{filename}: missing columns {sorted(missing)}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{filename}: empty dataset")
    for number, row in enumerate(rows, 2):
        if None in row or any(not (row[key] or "").strip() for key in required):
            raise ValueError(f"{filename}: incomplete record {number}")
    return rows


def main():
    import math

    rows = read_rows("mobile price dataset.csv", ["Price", "Rating"])
    for i, row in enumerate(rows, 2):
        price, rating = float(row["Price"]), float(row["Rating"])
        if not math.isfinite(price) or price <= 0 or not 0 <= rating <= 5:
            raise ValueError(f"Check price and rating at record {i}")
    gaps = {key: sum(not (r[key] or "").strip() for r in rows) for key in rows[0]}
    print("Phone records:", len(rows))
    for key in sorted(gaps, key=gaps.get, reverse=True)[:5]:
        if gaps[key]:
            print(f"{key}: {gaps[key]} missing")


if __name__ == "__main__":
    main()
