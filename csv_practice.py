# Lab 12 - Read a Sales CSV, Write a Cleaned Report
# Giampiero De Libero - ISM2411, Fall 2026
#
# Reflection
#
# 1. Python ETL vs Excel:
#    In Excel I'd open the file, add a formula column, filter, and copy the
#    rows to a new sheet by hand, and I'd have to repeat every step next time.
#    The Python script does the whole read-transform-write in one run and
#    works the same on 12 rows or 12 million. Excel is still better for quickly
#    looking at the data and making a one-off chart.
#
# 2. A process that needs an append-mode log:
#    A store's nightly sales import could write one line per run with the time
#    and the total, so a manager can see every night's result and spot a run
#    that failed or looks wrong. Append mode keeps all the old lines; write
#    mode would erase the history every night.

import csv
from datetime import datetime

# Exercise 1: Setup - data/sales.csv is in the data folder next to this script.
with open("data/sales.csv") as f:
    print("Opened data/sales.csv")

# Exercise 2: Read and print raw rows
with open("data/sales.csv", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# Exercise 3: Skip the header
with open("data/sales.csv", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    print("Header:", header)
    for row in reader:
        print(row)

# Exercise 4: Compute totals
total_revenue = 0
with open("data/sales.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    for product, price, quantity in reader:
        price = float(price)
        quantity = int(quantity)
        total = price * quantity
        total_revenue += total
        print(f"{product}: {quantity} units × ${price:.2f} = ${total:.2f}")
print(f"Total revenue: ${total_revenue:.2f}")

# Exercise 5: Filter and write
original_count = 0
written_count = 0
with open("data/sales.csv", newline="") as f_in, \
        open("data/cleaned.csv", "w", newline="") as f_out:
    reader = csv.reader(f_in)
    writer = csv.writer(f_out)
    next(reader)
    writer.writerow(["Product", "Price", "Qty", "Total"])
    for product, price, quantity in reader:
        original_count += 1
        total = float(price) * int(quantity)
        if total > 100:
            writer.writerow([product, price, quantity, f"{total:.2f}"])
            written_count += 1
print(f"Wrote {written_count} of {original_count} rows to data/cleaned.csv")

# Exercise 6: DictReader
# csv.reader gives each row as a list, so I have to remember column positions.
# DictReader uses the header names (row["price"]), which is clearer and safer
# when columns move; plain reader is fine for tiny files or files with no header.
dict_total = 0
with open("data/sales.csv", newline="") as f:
    for row in csv.DictReader(f):
        total = float(row["price"]) * int(row["quantity"])
        dict_total += total
        print(f"{row['product']}: {row['quantity']} units × ${float(row['price']):.2f} = ${total:.2f}")
print(f"Total revenue (DictReader): ${dict_total:.2f}")

# Exercise 7: Summary dict
revenue_by_product = {}
with open("data/sales.csv", newline="") as f:
    for row in csv.DictReader(f):
        total = float(row["price"]) * int(row["quantity"])
        revenue_by_product[row["product"]] = revenue_by_product.get(row["product"], 0) + total
for product in sorted(revenue_by_product):
    print(f"{product}: ${revenue_by_product[product]:.2f}")

# Exercise 8: Append to a run log
with open("data/run_log.txt", "a") as log:
    log.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - total revenue: ${total_revenue:.2f}\n")
print("Logged this run to data/run_log.txt")
