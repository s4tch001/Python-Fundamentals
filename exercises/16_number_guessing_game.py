import random

low = 1
high = 100
number = random.randint(low, high)
guesses = 0
is_running = True

while is_running:
    guess = input(f'Guess a number (between {low} and {high} | q to quit): ').lower()
    if guess == 'q':
        print('Goodbye!')
        is_running = False
    elif guess.isdigit():
        guess = int(guess)
        if guess < low or guess > high:
            print(f'Out of range! Try again!')
        else:
            guesses += 1
            if guess > number:
                print('Too high!')
            elif guess < number:
                print('Too low!')
            else:
                print('Correct!')
                print(f'You\'ve won! Guess Attempts: {guesses}')
                is_running = False
    else:
        print('Incorrect input!')
