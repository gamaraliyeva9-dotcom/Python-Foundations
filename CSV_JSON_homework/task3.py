# import csv

# total = 0

# with open("CSV_JSON_homework/products.csv", "r") as file:
#     reader = csv.DictReader(file)

#     for row in reader:
#         print(row["product"], "-", row["price"])
#         total += int(row["price"]) * int(row["quantity"])

# print("Total Inventory Value:", total)