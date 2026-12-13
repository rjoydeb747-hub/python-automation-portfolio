import csv
from pathlib import Path

# This script looks for input.csv in the same folder as this Python file.
folder = Path(__file__).resolve().parent
input_file = folder / "input.csv"
output_file = folder / "cleaned.csv"

if not input_file.exists():
    print("ERROR: input.csv was not found.")
    print("Keep input.csv in the same folder as csv_cleaner.py.")
    input("Press Enter to exit...")
    raise SystemExit

with input_file.open("r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames
    if not fieldnames:
        print("ERROR: The CSV file is empty or has no header row.")
        input("Press Enter to exit...")
        raise SystemExit
    rows = list(reader)

cleaned_rows = []
seen = set()

for row in rows:
    cleaned = {
        key: (value.strip() if value else "")
        for key, value in row.items()
    }

    if not any(cleaned.values()):
        continue

    row_key = tuple(cleaned.get(name, "") for name in fieldnames)
    if row_key not in seen:
        seen.add(row_key)
        cleaned_rows.append(cleaned)

with output_file.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(cleaned_rows)

print("Cleaning complete!")
print("Original rows:", len(rows))
print("Cleaned rows:", len(cleaned_rows))
print("Removed duplicate/empty rows:", len(rows) - len(cleaned_rows))
print("Saved file:", output_file)
input("Press Enter to close...")
