# function = A block of reusable code
# place () after the function name to invoke it
import datetime


# sample #1
def happy_birthday():
    print('Happy birthday to you!')
    print('You are old!')
    print('Happy birthday to you!')
    print()

happy_birthday()
happy_birthday()
happy_birthday()

# sample #2 -> with argument
def happy_birthday(name, age):
    print(f'Happy birthday to {name}!')
    print(f'You are {age} years old!')
    print(f'Happy birthday to {name}!')
    print()

happy_birthday("Pau", 36)
happy_birthday("Bro", 28)
happy_birthday("Steve", 42)

# sample #3
def display_invoice(username, amount, due_date):
    print(f'Hello {username}, \nYour bill of ${amount:.2f} is due: {due_date}')

display_invoice("Pau", 36, datetime.date.today())