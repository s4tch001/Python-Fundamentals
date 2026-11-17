# IF STATEMENT

# Sample #1
"""
age = int(input('What is your age? '))

if age >= 18:
    print('You are old enough to vote!')
elif 18 > age > 0:
    print('You are not old enough to vote!')
else:
    print('Are you kidding me?')
"""

# Sample #2
"""
response = input('Would you like food? (Y/N): ').lower()

if response == 'y':
    print('You like food!')
elif response == 'n':
    print('You don\'t like food.')
else:
    print('Go f*ck with yourself.')
"""

# Sample #3
"""
name = input('What is your name? ')

if name == '':
    print('You did not enter a name!')
elif not name.isalpha():
    print('You did not enter a valid name!')
else:
    print(f'Hello, {name}!')
"""

# Sample #4
"""
for_sale = False

if for_sale:
    print('It is for sale!')
elif not for_sale: # not for_sale to check if the value is false
    print('It is not for sale!')
"""