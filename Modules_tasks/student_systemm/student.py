# def add_student(name, age, grade):
#     with open("students.txt", "a") as file:
#         file.write(name + "," + str(age) + "," + str(grade) + "\n")


# def get_students():
#     try:
#         with open("students.txt", "r") as file:
#             return file.readlines()
#     except FileNotFoundError:
#         return []


# def display_students():
#     students = get_students()

#     if len(students) == 0:
#         print("No students found")
#     else:
#         for student in students:
#             print(student.strip())


# def calculate_average_grade():
#     students = get_students()
#     total = 0
#     count = 0

#     for student in students:
#         data = student.strip().split(",")
#         total += int(data[2])
#         count += 1

#     if count == 0:
#         print("No grades found")
#     else:
#         print("Average Grade:", total / count)