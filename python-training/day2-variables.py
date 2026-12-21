# Rule 1: A variable name must start with a letter or underscore

# Valid
name = "Brahma"
_age = 23
age = 25
print(name)
print(_age)
print(age)

# Invalid
# 1name = "Brahma"

# Rule 2: A variable name cannot start with a number
age1 = 23
# 1age = 25
print(age1)

# Rule 3: A variables can contain letters, numbers and underscores.
student_name = "Brahma"
student1 = "Mvk"
total_marks = 90

print(student_name)
print(student1)
print(total_marks)

# Invalid
# student-name = "Brahma"
# student@name = "Mvk"
# total marks = 87

# Rule 4: Spaces are not allowed.
first_name = "Brahma"
firstname = "Mvk"

print(first_name)
print(firstname)

# Invalid
# first name = "Brahma"

# Rule 5: Python keywords cannot be used as variable names.

# if = 10
# class = 15
# for = 20

# Rule 6: Variable names are case-sensitive - Python treats uppercase and lowercase letters differently.
name = "mvk"
Name = "Brahma"
NAME = "naidu"

print(name)
print(Name)
print(NAME)

# Rule 7: Avoid using built-in functions as variable names.
sum = 10
max = 20
min = 30

print(sum)
print(max)
print(min)