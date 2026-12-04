import random


# Task 1

def merge_alternately(a, b):
    c = []
    for i in range(len(a)):
        c.append(a[i])
        c.append(b[i])
    return c


a = [1, 2, 3, 4, 5]
b = [10, 20, 30, 40, 50]
print(merge_alternately(a, b))


# Task 2

def copy_by_sign(numbers):
    result = []
    for number in numbers:
        if number < 0:
            result.append(number)
    for number in numbers:
        if number == 0:
            result.append(number)
    for number in numbers:
        if number > 0:
            result.append(number)
    return result


numbers = []
for i in range(10):
    numbers.append(random.randint(-4, 4))
print(numbers)
print(copy_by_sign(numbers))
print(copy_by_sign([1, -2, 0, -3]))


# Task 3

def bubble_sort(numbers):
    for i in range(len(numbers) - 1):
        for j in range(len(numbers) - 1 - i):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers


numbers = []
for i in range(5):
    numbers.append(random.randint(1, 100))
print(numbers)
print(bubble_sort(numbers))


# Task 4

def common_elements(first, second):
    result = []
    for number in first:
        if number in second and number not in result:
            result.append(number)
    return sorted(result)


print(common_elements([1, 2, 3, 4, 2, 8, 7], [4, 2, 5, 7, 8]))


# Task 5

def only_in_first(first, second):
    result = []
    for number in first:
        if number not in second and number not in result:
            result.append(number)
    return result


print(only_in_first([1, 2, 3, 4, 2, 8, 7], [4, 2, 5, 7, 8]))
