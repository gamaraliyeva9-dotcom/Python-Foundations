# s = "Iphone X, Iphone XR"

# iphones = s.split(",")
# print(iphones)

# numbers = [1,2,3,4,5]
# print(numbers[2:])

# remove - value
# pop - index

# append -
# insert -

# extend -


# numbers = {1, 2, 3, 3, 3, 5, 5, 5, 1, 1, 2, 3, 4, 5}
# print(numbers)

# numbers = set()

# numbers.add(1)
# numbers.add(2)
# numbers.add(3)

# numbers.remove(2)

# print(numbers)

# # numbers.remove(2) # raise KeyError
# numbers.discard(2) # nothing

a = {1, 2, 3, 4}
b = {4, 5, 6}

# print(a | b)
# print(a & b)
# print(a - b)
# print(a ^ b)

# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))
# print(a.symmetric_difference(b))


# numbers = [10, 20, 10, 30, 40, 20, 30, 50]
# numbers = set(numbers)
# print(numbers)

# student_1 = {"reading", "football", "coding", "music"}
# student_2 = {"gaming", "hockey", "swimming", "music"}

# print(student_1.intersection(student_2))
# print(student_1.union(student_2))

student = {
    "name": "Gamar",
    "age": 15,
    "course": "Python"
}

# print(student["name1"])
# print(student.get("name1", "It is not provided"))

# student["grade"] = 100
# student["course"] = "AI"

# print(student)

# del student["grade"]
# student.pop("grade")

# print(student)

# print(student.keys())
# print(student.values())
# print(student.items())

# for key, value in student.items():
#     print(key, ":", value)


# students = {
#     "student_1": {
#         "name": "Gamar",
#         "grade": 100
#     },
#     "student_2": {
#         "name": "Gamar2",
#         "grade": 99
#     },
# }

# print(students["student_2"]["name"])


############### Task ###############

students = {
    "S001": {
        "name": "Ali",
        "age": 19,
        "grade": 85,
        "subjects": {"Python", "Math"}
    },
    "S002": {
        "name": "Gamar",
        "age": 20,
        "grade": 95,
        "subjects": {"Python", "English"}
    }
}


# 1. Display all students and their information.

# print(students)

# 2. Add a new student.

# students["S003"] = {
#     "name": "Gamar3",
#     "age": 15,
#     "grade": 90,
#     "subjects": {"Math", "English"}
# }

# print(students["S003"])

# 3. Update a student's grade.

# students["S001"]["grade"] = 92

# 4. Remove a student using their ID.

# del students["S001"]
# students.pop("S001")

# 5. Find the student with the highest grade.

# top_student = "S001"

# for student_id, student_info in students.items():
#     if student_info["grade"] > students[top_student]["grade"]:
#         top_student = student_id

# print("Top student: ", students[top_student]["name"])
# print("Highest grade: ", students[top_student]["grade"])

# 6. Find all unique subjects studied by the students.

# all_subjects = set()

# for student_info in students.values():
#     all_subjects.update(student_info["subjects"])

# print(all_subjects)

# 7. Find common subjects between two students.

# first_subjects = students["S001"]["subjects"]
# second_subjects = students["S002"]["subjects"]

# common_subjects = first_subjects & second_subjects
# print(common_subjects)

# 8. Calculate the average grade of all students.

# total_grade = 0
# student_count = 0

# for student_info in students.values():
#     total_grade += int(student_info["grade"])
#     student_count += 1

# average = total_grade / student_count
# print(average)


############### Task 2 ###############

# Imagine you are writing a program to manage laptop data for an electronics store's database. Write Python code that performs the following steps in order:

# Step 1: Creating a Dictionary

# Create a dictionary named `laptop` and add the following key-value pairs to it:

# id: 101

# brand: "Apple"

# model: "MacBook Pro"

# price: 2500

# stock: 10

# Step 2: Reading Data

# Using the dictionary, print the laptop's brand and model side-by-side to the console (for example, the output should look like this: Apple MacBook Pro).

# Step 3: Updating a Value

# Update the laptop's price to 2600.

# Step 4: Safe Lookup (`get`)

# Use the `.get()` method to look up the product's `color`. If the key does not exist, the program should not throw an error; instead, it should print "Color information has not been entered" to the console.

# Step 5: Deleting (`pop`)

# Remove the `id` key and its corresponding value from the dictionary using the `.pop()` method.

# Step 6: Conditional Addition (`setdefault`)

# Use the `.setdefault()` method to add a new key named `operating_system` and set its value to "macOS". Step 7: Printing All Data (items)

# Using a `for` loop and the `.items()` method, print all the remaining key-value pairs in the dictionary to the screen, one after another, in a readable format. 
# (Example output format: brand -> Apple)
