
# def add_expense():
#     name = input("Enter name: ")
#     category = input("Enter category: ")
#     amount = float(input("Enter amount: "))
#     date = input("Enter date: ")

#     with open("expenses.txt", "a") as file:
#         file.write(f"Name: {name}\nCategory: {category}\nAmount: {amount}\nDate: {date}\n--------------------\n")
#     print("Expense added")


# def display_expenses():
#     try:
#         with open("expenses.txt", "r") as file:
#             print(file.read())
#     except FileNotFoundError:
#         print("There are no expenses found")


# def calculate_total():
#     total = 0
#     try:
#         with open("expenses.txt", "r") as file:
#             for line in file:
#                 if line.startswith("Amount: "):
#                     total += float(line.split(": ")[1])
#         print("Total expenses:", total)
#     except FileNotFoundError:
#         print("No expenses found")
#     except ValueError:
#         print("Invalid amount in file")


# def find_expense():
#     name = input("Enter expense name: ")
#     try:
#         with open("expenses.txt", "r") as file:
#             text = file.read()
#             if "Name: " + name + "\n" in text:
#                 print("Expense found:", name)
#             else:
#                 print("Expense not found")
#     except FileNotFoundError:
#         print("There are no expenses found")
