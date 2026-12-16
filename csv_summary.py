"""Print a simple summary of a CSV file using Python's standard library."""
import argparse
import csv
from pathlib import Path


def summarize(path):
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("the CSV needs a header row")
        rows = list(reader)
    print(f"Rows: {len(rows)}")
    print("Columns:")
    for name in reader.fieldnames:
        values = [row.get(name, "").strip() for row in rows if row.get(name, "").strip()]
        numbers = []
        try:
            numbers = [float(value) for value in values]
        except ValueError:
            pass
        if values and len(numbers) == len(values):
            print(f"- {name}: {len(values)} numbers, min {min(numbers):g}, max {max(numbers):g}, mean {sum(numbers)/len(numbers):.2f}")
        else:
            print(f"- {name}: {len(values)} filled values (treated as text)")


def main():
    parser = argparse.ArgumentParser(description="A beginner-friendly CSV summary.")
    parser.add_argument("path", type=Path, help="CSV file to summarize")
    args = parser.parse_args()
    if not args.path.is_file():
        parser.error("please give the path to a CSV file that exists")
    try:
        summarize(args.path)
    except (OSError, csv.Error, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()