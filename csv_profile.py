"""Profile a CSV before cleaning: columns, blanks, duplicates, types."""
import csv
import sys
from collections import Counter

def profile(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = reader.fieldnames or []
    seen = Counter(tuple((r.get(c) or "").strip().lower() for c in fields) for r in rows)
    print(f"Rows: {len(rows)}  Columns: {len(fields)}")
    print(f"Exact duplicate rows (extra copies): {sum(n-1 for n in seen.values() if n > 1)}")
    for col in fields:
        values = [(r.get(col) or "").strip() for r in rows]
        blanks = sum(1 for v in values if not v)
        numeric = sum(1 for v in values if v.replace('.', '', 1).replace('-', '', 1).isdigit())
        print(f"- {col}: blanks={blanks}, unique={len(set(values))}, numeric-looking={numeric}")
    return rows, fields

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python csv_profile.py file.csv")
        raise SystemExit(1)
    profile(sys.argv[1])
