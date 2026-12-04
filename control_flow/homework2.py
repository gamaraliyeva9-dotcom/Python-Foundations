# Task 1

number = int(input("Enter a number: "))

reversed_number = 0
while number > 0:
    reversed_number = reversed_number * 10 + number % 10
    number //= 10

print(reversed_number)


# Task 2

number = int(input("Enter an integer: "))

divisor = 1
while divisor <= number:
    if number % divisor == 0:
        print(divisor)
    divisor += 1


# Task 3

number = int(input("Enter an integer: "))

is_prime = number > 1
divisor = 2
while divisor * divisor <= number:
    if number % divisor == 0:
        is_prime = False
        break
    divisor += 1

if is_prime:
    print("Prime")
else:
    print("Not prime")


# Task 4

number = int(input("Enter a number: "))

is_increasing = True
last_digit = number % 10
number //= 10
while number > 0:
    digit = number % 10
    if digit > last_digit:
        is_increasing = False
        break
    last_digit = digit
    number //= 10

if is_increasing:
    print("The digits are in increasing order")
else:
    print("The digits are not in increasing order")


# Task 5

negatives = 0
positives = 0
zeros = 0

i = 0
while i < 10:
    number = int(input(f"Number {i + 1}: "))
    if number < 0:
        negatives += 1
    elif number > 0:
        positives += 1
    else:
        zeros += 1
    i += 1

print(f"Negative: {negatives * 10}%")
print(f"Positive: {positives * 10}%")
print(f"Zero: {zeros * 10}%")
