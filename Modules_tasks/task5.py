# try:
#     with open("grades.txt", "r") as file:
#         grades = file.readlines()

#     total = 0
#     count = 0

#     for grade in grades:
#         total += int(grade)
#         count += 1

#     if count == 0:
#         print("No grades found")
#     else:
#         average = total / count
#         print("Total Grade is :", total)
#         print("Average Grade is:", average)

# except FileNotFoundError:
#     print("File not found")

# except ValueError:
#     print("Invalid grade in file")