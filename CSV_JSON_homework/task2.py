# import csv
# import os

# name = input("Enter student name: ")
# age = int(input("Enter student age: "))
# grade = int(input("Enter student grade: "))

# new_file = not os.path.exists("students.csv") or os.path.getsize("students.csv") == 0

# with open("students.csv", "a", newline="") as file:
#     writer = csv.writer(file)

#     if new_file:
#         writer.writerow(["name", "age", "grade"])

#     writer.writerow([name, age, grade])

# print("Student successfully added!")