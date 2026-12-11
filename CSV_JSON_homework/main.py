
# import student

# while True:
#     print("\n===== STUDENT MANAGEMENT SYSTEM =====")
#     print("1. Add Student")
#     print("2. Display Students")
#     print("3. Calculate Average Grade")
#     print("4. Export to JSON")
#     print("5. Import from JSON")
#     print("6. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         try:
#             name = input("Enter name: ")
#             age = int(input("Enter age: "))
#             grade = int(input("Enter grade: "))

#             if not name.strip() or age < 0 or grade < 0 or grade > 100:
#                 print("Invalid student information")
#             else:
#                 student.add_student(name, age, grade)
#                 print("Student added")

#         except ValueError:
#             print("Invalid input")

#     elif choice == "2":
#         student.display_students()

#     elif choice == "3":
#         try:
#             student.calculate_average_grade()
#         except ValueError:
#             print("Invalid grade")

#     elif choice == "4":
#         student.export_to_json()

#     elif choice == "5":
#         student.import_from_json()

#     elif choice == "6":
#         print("Goodbye")
#         break

#     else:
#         print("Invalid choice")
