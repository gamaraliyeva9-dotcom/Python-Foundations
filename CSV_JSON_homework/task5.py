# import json

# with open("CSV_JSON_homework/grades.json", "r") as file:
#     data = json.load(file)

# highest = 0
# best_student = ""

# for student in data["students"]:
#     average = sum(student["grades"]) / len(student["grades"])

#     print(student["name"], "- Average:", average)

#     if average > highest:
#         highest = average
#         best_student = student["name"]

# print("Highest Average:", best_student, "-", highest)