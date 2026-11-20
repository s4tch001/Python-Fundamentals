'''
ternary operator
one line shortcut for the if-else statement
Formula:
X if condition else Y
sample #1
'''

# sample #1
num = 5
result = "Even" if num % 2 == 0 else "Odd"
print(result)

# sample #2
a = 8
b = 7
max_num = a if a > b else b
min_num = a if a < b else b
print(min_num)

# sample #3
age = 32
status = 'Adult' if age >= 18 else 'Child'
print(status)

# sample #4
temperature = 30
weather = 'Hot' if temperature > 20 else 'Cold'
print(weather)

# sample #5
user_role = 'admin'
access_level = 'Full Access' if user_role == 'admin' else 'Limited Access'
print(access_level)