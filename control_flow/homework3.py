# Task 6

evens = 0
odds = 0

i = 0
while i < 10:
    number = int(input(f"Number {i + 1}: "))
    if number % 2 == 0:
        evens += 1
    else:
        odds += 1
    i += 1

print(f"Even: {evens * 10}%")
print(f"Odd: {odds * 10}%")


# Task 7

number = int(input("Enter a number: "))

temp = number
reversed_number = 0
while temp > 0:
    reversed_number = reversed_number * 10 + temp % 10
    temp //= 10

if number == reversed_number:
    print("Palindrome")
else:
    print("Not a palindrome")


# Task 8

number = int(input("Enter a number: "))
shift = int(input("Shift: "))

digits = 0
temp = number
while temp > 0:
    digits += 1
    temp //= 10

shift = shift % digits
power = 10 ** (digits - shift)
result = number % power * 10 ** shift + number // power

print(result)


# Task 9

number = 2
while number <= 100:
    is_prime = True
    divisor = 2
    while divisor < number:
        if number % divisor == 0:
            is_prime = False
            break
        divisor += 1
    if is_prime:
        print(number)
    number += 1


# Task 10

day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))

days = (year - 1) * 365 + (year - 1) // 4 - (year - 1) // 100 + (year - 1) // 400

is_leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
month_lengths = [31, 29 if is_leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

m = 1
while m < month:
    days += month_lengths[m - 1]
    m += 1

days += day - 1

week_days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
print(week_days[days % 7])
