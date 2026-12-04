# Note (repository author): active lines that read input or are not valid Python were commented out
# so that this file runs without output. Everything else is the original lesson code.


# loop - help us repeat the same operation multiple times

# 1. for 
# 2. while 

# for i in range(5):
#     print(i)

# for i in range(2,9,2):
#     print(i)


# for i in range(10,0,-1):
#     print(i)

# for i in range(2,20,2):
#     print(i)

# for i in range(1,20):
#     if i % 2 != 0:
#         print(i)

# total = 0

# for i in range(1,6):
#     # total = total + i # same operation
#     total += i

# print(total)


# Task 1 — Numbers from 1 to 100

# Write a program that prints all numbers from 1 to 100.

# Task 2 — Even Numbers

# Print all even numbers between 1 and 50.

# Task 3 — Sum of Numbers

# Calculate the sum of all integers from 1 to 100.

# Task 4 — Multiplication Table

# Ask the user to enter a number and print its multiplication table from 1 to 10.

# number = int(input("Enter the number: "))

# for i in range(1,11):
#     print(f"{number} * {i} = {number * i}")

# Task 5 — Divisibility

# Count how many numbers between 1 and 100 are divisible by 3.

# count = 0
# for i in range(1,100):
#     if i % 3 == 0:
#         count += 1
# print(count)

# for i in range(1,100):
#     if i == 55:
#         continue
#     print(i)

# for i in range(1,100):
#     if i == 55:
#         break
#     print(i)

# for i in range(5):
#     for j in range(5):
#         print(j)

# number = int(input("Enter number: "))

# for i in range(number):
#     for j in range(number):
#         if i == 0 or i == number - 1 or j == 0 or j == number - 1 or j == number // 2 or i == number // 2:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# number = int(input("Enter number: "))

# for i in range(number):
#     for j in range(number):
#         if i == 0 or i == number - 1 or j == 0 or j == number - 1 or i == j or i + j == number - 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()
