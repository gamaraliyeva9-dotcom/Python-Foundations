# Note (repository author): active lines that read input or are not valid Python were commented out
# so that this file runs without output. Everything else is the original lesson code.

# numbers = [10,20,30]
# print(numbers[2])

# try:
#     number = int(input("Enter a number: "))
#     result = 100 / number
# except ValueError:
#     print("Please enter a valid integer!")
# except ZeroDivisionError:
#     print("You cannot divide by zero!")
# finally:
#     print("Program execution finished.")

# 13:40 - break end

# age = -5

# try:
#     if age < 0:
#         raise ValueError("Age cannot be negative.")
# except ValueError:
#     print()

#############  Tasks  #################


# Task 1

# Asks the user for two numbers.

# Divides the first number by the second.

# Handles invalid input.

# Handles division by zero.

# Task 2

numbers = [10, 20, 30, 40, 50]
# Ask the user to enter an index and print the corresponding element.

# Task 3

# student = {
#     "name": "Gamar",
#     "age": 20,
#     "grade": 95
# }

# Ask the user which key they want to access.

# If the key doesn't exist, handle the KeyError.

# Task 4

# Asks the user to enter a grade.

# Converts it into an integer.

# Raises a ValueError if the grade is below 0 or above 100.

# Handles invalid input.


# Task 5

students = {
    "S001": {"name": "Ali", "grade": 85},
    "S002": {"name": "Gamar", "grade": 95}
}

# 1. Display all students.
# 2. Ask the user for a student ID and display their information.
# 3. Handle missing student IDs.
# 4. Allow the user to update a student's grade.
# 5. Handle invalid grade input.
# 6. Ensure grades are between 0 and 100.
# 7. Handle unexpected user input without crashing the program.
# Use try, except, else, finally, and raise where appropriate.
