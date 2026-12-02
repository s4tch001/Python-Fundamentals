# Iterables = An object/collection that can return its elements one at a time, allowing it to be iterated over in a loop.
from urllib.request import ProxyBasicAuthHandler

# list
numbers = [1, 2, 3, 4, 5]

for num in numbers:
    print(num)

# tuple
numbers = (1, 2, 3, 4, 5)

for num in reversed(numbers):
    print(num)

# set
fruit = {'apple', 'banana', 'cherry'}

for item in fruit:
    print(item, end = ' ')
print()

# string
name = 'Pau'
for char in name:
    print(char)

# dictionary
my_dictionary = {"A": 1, "B": 2, "C": 3}

for key, value in my_dictionary.items():
    print(key, value)

