
# import expense

# while True:
#     print("\n===== PERSONAL EXPENSE TRACKER =====")
#     print("1. Add Expense")
#     print("2. Display All Expenses")
#     print("3. Calculate Total Expenses")
#     print("4. Search Expense")
#     print("5. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         try:
#             expense.add_expense()
#         except ValueError:
#             print("Invalid amount")
#     elif choice == "2":
#         expense.display_expenses()
#     elif choice == "3":
#         expense.calculate_total()
#     elif choice == "4":
#         expense.find_expense()
#     elif choice == "5":
#         break
#     else:
#         print("Invalid choice")
