
# import csv
# import json
# import os

# def add_student(name, age, grade):
#     empty = not os.path.exists("students.csv") or os.path.getsize("students.csv") == 0

#     with open("students.csv", "a", newline="") as file:
#         writer = csv.DictWriter(file, fieldnames=["name", "age", "grade"])
#         if empty:
#             writer.writeheader()
#         writer.writerow({"name": name, "age": age, "grade": grade})


# def get_students():
#     try:
#         with open("students.csv", "r") as file:
#             return list(csv.DictReader(file))
#     except FileNotFoundError:
#         return []


# def display_students():
#     students = get_students()
#     if not students:
#         print("No students found")
#     for student in students:
#         print(student)


# def calculate_average_grade():
#     students = get_students()
#     if students:
#         total = 0
#         for student in students:
#             total += int(student["grade"])
#         print("Average Grade:", total / len(students))
#     else:
#         print("No grades found")


# def export_to_json():
#     with open("student_details.json", "w") as file:
#         json.dump(get_students(), file, indent=4)
#     print("Export completed")


# def import_from_json():
#     try:
#         with open("student_details.json", "r") as file:
#             students = json.load(file)

#         for student in students:
#             add_student(student["name"], student["age"], student["grade"])
#         print("Import completed")

#     except FileNotFoundError:
#         print("JSON file not found")
#     except (ValueError, KeyError, TypeError):
#         print("Invalid JSON data")
