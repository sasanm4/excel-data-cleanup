"""Remove exact duplicate rows from a CSV file.

Usage:
    python csv_cleaner.py input.csv output.csv

The header row is kept, original row order is preserved, and a
short summary is printed so the result can be verified.
"""

import csv
import sys


def clean(input_path, output_path):
    seen = set()
    kept = []
    total = 0
    with open(input_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for row in reader:
            total += 1
            key = tuple(cell.strip() for cell in row)
            if key in seen:
                continue
            seen.add(key)
            kept.append([cell.strip() for cell in row])
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if header:
            writer.writerow([cell.strip() for cell in header])
        writer.writerows(kept)
    print(f"Rows read: {total}")
    print(f"Rows kept: {len(kept)}")
    print(f"Duplicates removed: {total - len(kept)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python csv_cleaner.py input.csv output.csv")
        raise SystemExit(1)
    clean(sys.argv[1], sys.argv[2])
