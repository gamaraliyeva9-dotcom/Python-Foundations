# Task 1

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# Task 2

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

if a < b:
    print(f"Kiçik ədəd {a}-dir")
elif b < a:
    print(f"Kiçik ədəd {b}-dir")
else:
    print("The numbers are equal")


# Task 3

number = float(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# Task 4

a = float(input("Enter a: "))
b = float(input("Enter b: "))

print("1) a + b")
print("2) a - b")
print("3) a * b")
print("4) a / b")
choice = input("Choose: ")

if choice == "1":
    print(a + b)
elif choice == "2":
    print(a - b)
elif choice == "3":
    print(a * b)
elif choice == "4":
    if b == 0:
        print("Division by zero is not allowed")
    else:
        print(a / b)
else:
    print("Invalid choice")


# Task 5

number = int(input("Enter a number: "))

if 1 <= number <= 50:
    print("The number is in the range 1-50")
else:
    print("The number is not in the range 1-50")
