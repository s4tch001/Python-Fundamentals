"""
name = input('Enter your full name: ')

# length
print(len(name))

# find - will return the index of the first occurrence of the requested character
print(name.find("P"))

# rfind - will return the index of the last occurrence of the requested character
print(name.rfind("o"))

# capitalizing the first letter
print(name.capitalize())

# upper - will convert the whole string to uppercase
print(name.upper())

# lower - will convert the whole string to lowercase
print(name.lower())

# isdigit will return either true or false if the string contains only digits
print(name.isdigit())

# isalpha will return either true or false if the string contains only alphabets
print(name.isalpha())

phone_number = input('Enter your phone number: ')

# count - will return the number of occurrence of the requested character in a string
print(phone_number.count('-'))

# replace - will replace occurrence with other character

print(phone_number.replace('-', ' '))

# help - will return the whole documentation about strings
print(help(str))
"""

# indexing
credit_number = '1234-5678-9012-3456'
print(credit_number[0]) # will print the first digit

# print by index
# print 1234
print(credit_number[0:4]) # var[start:end:step]
print(credit_number[:4]) # same as the above code.

# print 5678
print(credit_number[5:9])

# print 9012
print(credit_number[10:14])

# print 3456
print(credit_number[15:19])

# print 5678-9012-3456
print(credit_number[5:]) # if the end is not specified, python will assume up to end of a string

# negative index
print(credit_number[-1]) # it will print the last character of a string
print(f'XXXX-XXXX-XXXX-{credit_number[-4:]}') # it will print the last 4 characters and hide the other characters

# reverse a string
reversed_credit_number = credit_number[::-1]
print(reversed_credit_number)
