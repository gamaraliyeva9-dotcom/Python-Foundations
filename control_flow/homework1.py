# Task 1

number = 1
while number <= 100:
    if number % 3 == 0:
        print(number)
    number += 1


# Task 2

number = int(input("Enter a number: "))

factorial = 1
i = 1
while i <= number:
    factorial *= i
    i += 1

print(f"{number}! = {factorial}")


# Task 3

count = int(input("How many stars: "))

i = 0
while i < count:
    print('*', end=' ')
    i += 1
print()


# Task 4

number = 1
while number <= 50:
    if number % 2 == 0:
        print(number)
    number += 1


# Task 5

start = int(input("Start: "))
end = int(input("End: "))

even_sum = 0
odd_product = 1
number = start
while number <= end:
    if number % 2 == 0:
        even_sum += number
    else:
        odd_product *= number
    number += 1

print(f"Sum of even numbers: {even_sum}")
print(f"Product of odd numbers: {odd_product}")
