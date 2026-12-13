import csv
from pathlib import Path
from collections import defaultdict

folder = Path(__file__).resolve().parent
input_file = folder / "sales.csv"
output_file = folder / "sales_report.txt"

if not input_file.exists():
    print("ERROR: sales.csv not found.")
    print("Keep sales.csv in the same folder as this script.")
    input("Press Enter to close...")
    raise SystemExit

total_revenue = 0.0
order_count = 0
product_totals = defaultdict(float)

with input_file.open("r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    required = {"Product", "Quantity", "UnitPrice"}
    if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
        print("ERROR: CSV needs these columns: Product, Quantity, UnitPrice")
        input("Press Enter to close...")
        raise SystemExit

    for row in reader:
        try:
            product = (row.get("Product") or "").strip()
            quantity = int(row.get("Quantity") or 0)
            unit_price = float(row.get("UnitPrice") or 0)
        except ValueError:
            print("Skipping a row with invalid quantity or price.")
            continue

        if not product or quantity < 0 or unit_price < 0:
            print("Skipping a row with missing product or negative values.")
            continue

        revenue = quantity * unit_price
        total_revenue += revenue
        order_count += 1
        product_totals[product] += revenue

if order_count == 0:
    print("No valid sales rows found.")
    input("Press Enter to close...")
    raise SystemExit

top_product = max(product_totals, key=product_totals.get)

lines = [
    "SALES REPORT",
    "============",
    f"Number of orders: {order_count}",
    f"Total revenue: {total_revenue:.2f}",
    f"Top product by revenue: {top_product} ({product_totals[top_product]:.2f})",
    "",
    "Revenue by product:"
]
for product, revenue in sorted(product_totals.items(), key=lambda item: item[1], reverse=True):
    lines.append(f"- {product}: {revenue:.2f}")

report = "\n".join(lines)
output_file.write_text(report, encoding="utf-8")

print("Sales report created successfully!")
print(report)
print("Saved as:", output_file)
input("Press Enter to close...")
