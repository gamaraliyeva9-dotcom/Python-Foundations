
import inventory

while True:
    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. Display All Products")
    print("3. Search Product")
    print("4. Update Product Quantity")
    print("5. Calculate Inventory Value")
    print("6. Export CSV to JSON")
    print("7. Import JSON Data")
    print("8. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            inventory.add_product()
        elif choice == "2":
            inventory.display_products()
        elif choice == "3":
            inventory.search_product()
        elif choice == "4":
            inventory.update_quantity()
        elif choice == "5":
            inventory.calculate_total()
        elif choice == "6":
            inventory.export_json()
        elif choice == "7":
            inventory.import_json()
        elif choice == "8":
            break
        else:
            print("Invalid choice")
    except ValueError:
        print("Invalid number")
