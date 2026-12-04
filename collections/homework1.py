names = ['Tural', 'Cavid', 'Mehriban', 'Rufet']
ages = [1992, 1997, 1998, 1999]


# Task 1

names.append("Tehmine")
print(names)


# Task 2

names.insert(0, "Zaur")
print(names)


# Task 3

names.remove("Mehriban")
print(names)


# Task 4

print(names.index("Rufet"))


# Task 5

print("Oktay" in names)


# Task 6

names.reverse()
print(names)


# Task 7

names.sort()
print(names)


# Task 8

ages.sort()
print(ages)


# Task 9

s = "IPhone X,IPhone XR"
phones = s.split(",")
print(phones)


# Task 10

print(max(ages))
print(min(ages))


# Task 11

print(ages.count(1998))


# Task 12

ages.clear()
print(ages)


# Task 13

brands = []
for i in range(3):
    brand = input(f"Enter brand {i + 1}: ")
    brands.append(brand)
print(brands)


# Task 14

matrix = []
for i in range(5):
    row = []
    for j in range(5):
        if j % 2 == 0:
            row.append(1)
        else:
            row.append(0)
    matrix.append(row)

for row in matrix:
    for value in row:
        print(value, end="")
    print()


# Task 15

matrix = []
for i in range(5):
    row = []
    for j in range(5):
        if i == j or i + j == 4:
            row.append(1)
        else:
            row.append(0)
    matrix.append(row)

for row in matrix:
    for value in row:
        print(value, end="")
    print()
