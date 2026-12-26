# Excel Data Cleanup

Repeatable cleanup for messy Excel and CSV data — deduplication, trimming, consistent formatting, and validation, delivered with a written summary of every change made.

## Typical problems fixed

- Duplicate rows and near-duplicates (extra spaces, different casing)
- Inconsistent dates, numbers stored as text, and mixed units
- Blank rows/columns, merged-cell fallout, and broken headers
- Names, emails, and phone numbers in inconsistent formats

## Included helper: `csv_cleaner.py`

A small, dependency-free Python script that removes exact duplicate rows from a CSV while preserving order and the header.

```bash
python csv_cleaner.py input.csv output.csv
```

It reports how many rows were read, kept, and removed, so the result is easy to verify.

## Process

1. **Inspect** — profile the file: columns, types, duplicates, missing values.
2. **Agree rules** — what counts as a duplicate, which format wins.
3. **Clean on a copy** — the original is never overwritten.
4. **Validate** — row counts and spot checks before/after.
5. **Document** — a short written changelog of transformations.

## Tools

Excel (formulas, Power Query), Python (csv module), and careful manual review.

Part of the portfolio of [Sasan M](https://github.com/sasanm4) — Written Geek Help Delivered.
