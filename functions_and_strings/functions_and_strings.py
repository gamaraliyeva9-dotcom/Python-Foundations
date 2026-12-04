# number = int(input("Enter number: "))
# result = 1

# while number > 0:
#     result *= number
#     number -= 1

# print(result)

# first_number = int(input("Enter first number: ")) # 10
# second_number = int(input("Enter second number: ")) # 20

# sum = 0 # sum of even numbers
# multi = 1 # multip of the odd numbers

# number = first_number

# while number >= first_number and number <= second_number:
#     if number % 2 == 0:
#         sum += number
#     else:
#         multi *= number

#     number += 1

# print(sum)
# print(multi)

# number = 1

# while number >= 1 and number <= 100:
#     if number % 3 == 0:
#         print(number)
#     number += 1


# number1 = 5
# square1 = number1 * number1
# print(square1)

# number2 = 8
# square2 = number2 * number2
# print(square2)

# number3 = 10
# square3 = number3 * number3
# print(square3)

# def calculate_square(number):
#     result = number * number
#     print(result)

# calculate_square(1)
# calculate_square(5)
# calculate_square(8)
# calculate_square(10)

# def say_hello(name, surname):
#     print("Hello", name, surname)

# say_hello("Gamar", "Aliyeva")

# def add(a, b):
#     return a + b

# result = add(4,5) # caller
# print(result)

# def is_even(number):
#     return number % 2 == 0

# print(is_even(10))
# print(is_even(7))

# def square(a):
#     return a * a

# def sum_of_squares(a, b):
#     return square(a) + square(b)

# result = sum_of_squares(3, 4)
# print(result)


# number1= int(input("Enter first number: "))
# number2= int(input("Enter second number: "))
# operator = input("Enter the operation: ")

# def sum(number1, number2):
#     return number1 + number2
# def subtract(number1, number2):
#     return number1 - number2
# def multiply(number1, number2):
#     return number1 * number2
# def divide(number1, number2):
#     return number1 / number2

# if operator == "+":
#     print(sum(number1, number2))
# elif operator == "-":
#     print(subtract(number1, number2))
# elif operator == "*":
#     print(multiply(number1, number2))
# elif operator == "/":
#     print(divide(number1, number2))
# else:
#     print("Wrong input")

# def is_Prime(number):
#     for i in range(2, number):
#         if number % i == 0:
#             return False
#     return True


# number = int(input("Enter a number: "))
# print(is_Prime(number))


# name = "         Huseyn"
# city = 'Baku'

# message = f"Hello my name is {name}, i live in {city}"

# print(message[0])

# print(name[-2])

# print(name[start:end])
# print(name[2:])
# print(name[2:5])

# print(name[start:end:step])
# print(name[0:4:2])
# print(name[::-1])

# print(len(name))

# print(name.upper())
# print(name.lower())

# print(name.capitalize())


# print(name)
# print(name.strip())

# text = "i python learn python"

# print(text.replace("python", "java"))
# print(text.count('py'))

# print(text.find('le'))
# print(text.find('2le'))

# word = "python"
# # word[0] = "j"

# word = "j" + word[1:]

# print(word)

# name = "Gamar"
# surname = "Aliyeva"

# full_name = name + ' ' + surname
# fullname = f"{name} {surname}"

# print(full_name)
# print(fullname)

# Tasks

# 1. Write a function for reverse the given string
# 2. Write a function for find if the given string is polindrome or not
# 3. Write a function that receives a string and counts how many vowels it contains

# Task1

# def reverse_string(text):
#     return text[::-1]

# text = input("Enter text: ")
# print(reverse_string(text))

# Task2

# def is_polindrome(text):
#     return text == text[::-1]

# text = input("Enter a word: ")
# print(is_polindrome(text))

# Task3

# def count_vowels(text):
#     count = 0
#     vowels = "aioue"

#     for letter in text:
#         if letter in vowels:
#             count += 1

#     return count

# text = input("Enter a word: ")
# print(count_vowels(text))
