import random

# help
# print(help(random))

low = 1
high = 100
# random int
number = random.randint(low, high)
print(number)

# random float between zero and one
options = ('rock', 'paper', 'scissors')
number = random.random()
if number < 0.33:
    option = 'rock'
elif 0.34 <= number < 0.66:
    option = 'paper'
else:
    option = 'scissors'
print(f'{number} -> {option}')

# random choice
options = ('rock', 'paper', 'scissors')
option = random.choice(options)
print(option)

# shuffle the sequence
cards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
random.shuffle(cards)
print(cards)