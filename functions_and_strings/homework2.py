import random


def random_list(size, low, high):
    numbers = []
    for i in range(size):
        numbers.append(random.randint(low, high))
    return numbers


# Task 1

def count_divisible_by_3_not_5(numbers):
    count = 0
    for number in numbers:
        if number % 3 == 0 and number % 5 != 0:
            count += 1
    return count


numbers = random_list(10, 1, 100)
print(numbers)
print(count_divisible_by_3_not_5(numbers))


# Task 2

def sum_after_first_negative(numbers):
    total = 0
    found = False
    for number in numbers:
        if found:
            total += number
        elif number < 0:
            found = True
    return total


numbers = random_list(10, -10, 30)
print(numbers)
print(sum_after_first_negative(numbers))
print(sum_after_first_negative([1, 2, -3, 4, 5, -6, 7]))


# Task 3

def sum_after_first_positive(numbers):
    total = 0
    found = False
    for number in numbers:
        if found:
            total += number
        elif number > 0:
            found = True
    return total


numbers = random_list(10, -30, 20)
print(numbers)
print(sum_after_first_positive(numbers))


# Task 4

def find_max_min(numbers):
    largest = numbers[0]
    smallest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
        if number < smallest:
            smallest = number
    return largest, smallest


numbers = random_list(20, 1, 100)
print(numbers)
largest, smallest = find_max_min(numbers)
print(f"Max: {largest}, Min: {smallest}")


# Task 5

def digit_percentages(numbers):
    one_digit = 0
    two_digit = 0
    three_digit = 0
    for number in numbers:
        if number < 10:
            one_digit += 1
        elif number < 100:
            two_digit += 1
        else:
            three_digit += 1
    size = len(numbers)
    return one_digit / size * 100, two_digit / size * 100, three_digit / size * 100


numbers = random_list(20, 1, 200)
print(numbers)
one, two, three = digit_percentages(numbers)
print(f"1-digit: {one}%, 2-digit: {two}%, 3-digit: {three}%")
