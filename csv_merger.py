import csv
from pathlib import Path

folder = Path(__file__).resolve().parent
input_folder = folder / "csv_files"
output_file = folder / "merged.csv"

csv_files = sorted(input_folder.glob("*.csv"))

if not csv_files:
    print("No CSV files found in the csv_files folder.")
    print("Put two or more CSV files inside that folder and run again.")
    input("Press Enter to close...")
    raise SystemExit

all_rows = []
fieldnames = None

for csv_file in csv_files:
    with csv_file.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            print(f"Skipping empty CSV: {csv_file.name}")
            continue

        if fieldnames is None:
            fieldnames = reader.fieldnames
        elif reader.fieldnames != fieldnames:
            print(f"Skipping {csv_file.name}: columns do not match the first CSV.")
            continue

        all_rows.extend(reader)

if not fieldnames:
    print("No usable CSV files with headers were found.")
    input("Press Enter to close...")
    raise SystemExit

with output_file.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(all_rows)

print("CSV merge complete!")
print("Files found:", len(csv_files))
print("Rows merged:", len(all_rows))
print("Saved as:", output_file)
input("Press Enter to close...")
