# Task 9 

# 1 2 3 4 5 +1
# 2 4 6 8 10 +2
# 3 6 9 12 15 +3
# 4 8 12 16 20 +4
# 5 10 15 20 25 +5

# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j, end=' ')
#     print()

# Task 10

# 1 1 2 1 3 1
# 1 2 2 2 3 2
# 1 3 2 3 3 3
# 1 4 2 4 3 4
# 1 5 2 5 3 5

# for i in range(1,6):
#     for j in range(1,4):
#         print(f"{j} {i}", end=' ')
#     print()

# Task 11

# 1 1 1 2 1 3
# 2 1 2 2 2 3
# 3 1 3 2 3 3
# 4 1 4 2 4 3
# 5 1 5 2 5 3

# for i in range(1,6):
#     for j in range(1,4):
#         print(f"{i} {j}", end=' ')
#     print()


# for i in range(1,6):
#     print(i)

# number = 1

# while number <= 5:
#     print(number)


# password = ""

# while password != "python123":
#     password = input("Enter the password: ")

# print("Access granted!")


# while True:
#     number = int(input("Enter a number: "))

#     if number == 0:
#         break

#     print("You entered:", number)

# print("Program finished.")

# number = 121

# while number > 0:
#     digit = number % 10
#     print(digit) # 2
#     number = number // 10 # 1


# number = int(input("Enter a number: ")) # 20
# a = 2
# isPrime = True

# while a < number:
#     if number % a == 0:
#         isPrime = False
#         break
#     a+=1

# if isPrime:
#     print("It is a prime number")
# else:
#     print("It is not a prime number")


# number = int(input("Enter the number: "))

# total = 0 # sum of the series
# current_sum = 0 # sum of the inside series
# i = 1

# while i <= number:
#     current_sum += i
#     total += current_sum

#     i+=1

# print(total)


# number = int(input("Enter the number: "))

# total = 0
# current = 0

# i=1
# while i <= number:
#     current = current * 10 + 1
#     total += current

#     i+=1

# print(total)


# number = int(input("Enter the number: "))

# total = 0

# i = 1

# while i <= number:
#     total += i * i
#     i += 1

# print(total)
