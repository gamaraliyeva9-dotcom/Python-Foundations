
import csv
import json

def read_products():
    try:
        with open("products.csv", "r") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return []

def save_products(products):
    with open("products.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["id", "name", "category", "price", "quantity"])
        writer.writeheader()
        writer.writerows(products)

def add_product():
    products = read_products()
    product = {
        "id": input("Product ID: "),
        "name": input("Product name: "),
        "category": input("Category: "),
        "price": float(input("Price: ")),
        "quantity": int(input("Quantity: "))
    }
    products.append(product)
    save_products(products)
    print("Product added")

def display_products():
    for product in read_products():
        print(product)

def search_product():
    id = input("Product ID: ")
    for product in read_products():
        if product["id"] == id:
            print(product)
            return
    print("Not found")

def update_quantity():
    products = read_products()
    id = input("Product ID: ")
    for product in products:
        if product["id"] == id:
            product["quantity"] = int(input("New quantity: "))
            save_products(products)
            print("Updated")
            return
    print("Not found")

def calculate_total():
    total = 0
    for product in read_products():
        total += float(product["price"]) * int(product["quantity"])
    print("Total:", total)

def export_json():
    with open("products.json", "w") as file:
        json.dump(read_products(), file, indent=4)
    print("Exported")

def import_json():
    try:
        with open("products.json", "r") as file:
            products = json.load(file)
        save_products(products)
        print("Imported")
    except FileNotFoundError:
        print("JSON file not found")
