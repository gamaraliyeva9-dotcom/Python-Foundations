website = 'http://www.google.com'
course = 'Our course is best in the World'


# Task 1

text = 'Hello programmers'
print(text.replace('p', 'P'))


# Task 2

s = 'qwertyuiqwopzercdscgnvxbhgmjlma'

repeated = ''
for letter in s:
    if s.count(letter) > 1 and letter not in repeated:
        repeated += letter

print(repeated)


# Task 3

text = ' Hello World '
print(text.strip())


# Task 4

print(course.lower())


# Task 5

print(website.startswith('www'))
print(website.endswith('com'))
