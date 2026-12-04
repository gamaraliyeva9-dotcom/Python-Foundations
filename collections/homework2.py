# Task 1

phones = ["Samsung S5", "Samsung S6", "Samsung S7", "Samsung S8"]
print(phones)


# Task 2

print(len(phones))


# Task 3

print(phones[0])
print(phones[-1])


# Task 4

phones[phones.index("Samsung S5")] = "Samsung S9"
print(phones)


# Task 5

print("Samsung S6" in phones)


# Task 6

print(phones[:2])


# Task 7

phones[-2:] = ["Samsung S9", "Samsung S10"]
print(phones)


# Task 8

phones.extend(["IPhone X", "IPhone XR"])
print(phones)


# Task 9

phones.pop()
print(phones)


# Task 10

print(phones[::-1])
