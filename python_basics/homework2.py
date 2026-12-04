# Task 1

x = int(input("Enter X: "))
y = int(input("Enter Y: "))

if y != 0 and x % y == 0:
    print("Yes")
else:
    print("No")


# Task 2

number = int(input("Enter a number: "))

if number % 3 == 0:
    print("Divisible by 3")
else:
    print("Not divisible by 3")

if number % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")

if number % 7 == 0:
    print("Divisible by 7")
else:
    print("Not divisible by 7")


# Task 3

number = float(input("Enter a number: "))

if number < 0:
    modulus = -number
else:
    modulus = number

print(modulus)


# Task 4

number = int(input("Enter a number (max 4 digits): "))

if number < 0:
    number = -number

if number < 10:
    print(1)
elif number < 100:
    print(2)
elif number < 1000:
    print(3)
elif number < 10000:
    print(4)
else:
    print("The number has more than 4 digits")


# Task 5

number = int(input("Enter a 5-digit number: "))

digit1 = number // 10000
digit2 = number // 1000 % 10
digit4 = number // 10 % 10
digit5 = number % 10

if digit1 == digit5 and digit2 == digit4:
    print("Palindrome")
else:
    print("Not a palindrome")


# Task 6

stored_password = "python123"
password = input("Enter the password: ")

if password == stored_password:
    print("--Access succesfully completed--")
else:
    print("--Acces denied--")
