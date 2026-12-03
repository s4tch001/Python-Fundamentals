
import random

words = (
    # Animals
    'dog', 'cat', 'bird', 'fish', 'horse',
    'cow', 'pig', 'sheep', 'goat', 'chicken',
    'duck', 'rabbit', 'monkey', 'lion', 'tiger',
    'elephant', 'snake', 'frog', 'turtle', 'bear',

    # Food and Drinks
    'apple', 'orange', 'banana', 'mango', 'grape',
    'lemon', 'pizza', 'burger', 'sandwich', 'bread',
    'rice', 'noodles', 'pasta', 'cheese', 'milk',
    'coffee', 'juice', 'water', 'cake', 'cookie',
    'chocolate', 'potato', 'carrot', 'tomato', 'egg',

    # Everyday Objects
    'phone', 'computer', 'laptop', 'keyboard', 'mouse',
    'camera', 'television', 'radio', 'clock', 'watch',
    'table', 'chair', 'desk', 'bed', 'pillow',
    'blanket', 'mirror', 'window', 'door', 'key',
    'wallet', 'bag', 'bottle', 'glass', 'plate',
    'spoon', 'fork', 'knife', 'pencil', 'paper',

    # Nature
    'sun', 'moon', 'star', 'cloud', 'rain',
    'wind', 'snow', 'tree', 'flower', 'grass',
    'forest', 'river', 'ocean', 'beach', 'mountain',
    'island', 'rainbow', 'fire', 'stone', 'water',

    # Places
    'house', 'home', 'school', 'hospital', 'church',
    'office', 'store', 'market', 'mall', 'hotel',
    'restaurant', 'park', 'garden', 'beach', 'airport',
    'kitchen', 'bedroom', 'bathroom', 'garage', 'library',

    # People and Family
    'mother', 'father', 'brother', 'sister', 'baby',
    'friend', 'teacher', 'student', 'doctor', 'nurse',
    'driver', 'police', 'farmer', 'worker', 'neighbor',

    # Clothing
    'shirt', 'pants', 'dress', 'skirt', 'shoes',
    'socks', 'hat', 'jacket', 'coat', 'gloves',
    'belt', 'ring', 'necklace', 'glasses', 'uniform',

    # Sports and Entertainment
    'football', 'basketball', 'soccer', 'tennis', 'baseball',
    'game', 'ball', 'music', 'movie', 'book',
    'song', 'dance', 'picture', 'photo', 'toy',

    # Miscellaneous
    'money', 'house', 'family', 'birthday', 'holiday',
    'schoolbag', 'car', 'bus', 'train', 'airplane',
    'bicycle', 'road', 'street', 'city', 'country'
)

max_guesses = 6

welcome_message = ('**************************************************\n'
                   '            Welcome to Hangman Game!\n'
                   '**************************************************\n'
                   '    Guess the hidden word one letter at a time.\n'
                   'You have 6 incorrect guesses before the game ends.\n'
                   '    Each wrong guess adds a part to the hangman.\n'
                   '      Guess all the letters correctly to win!\n'
                   '**************************************************'
                   )

game_over = 'Game over! You lose!'

hangman_art = {
    0: ("   ", "   ", "   "),
    1: (" o ", "   ", "   "),
    2: (" o ", " | ", "   "),
    3: (" o ", "/| ", "   "),
    4: (" o ", "/|\\", "   "),
    5: (" o ", "/|\\", "/  "),
    6: (" o ", "/|\\", "/ \\")
}


def display_man(wrong_guesses):
    print('The hangman:')
    for line in hangman_art[wrong_guesses]:
        print(line)
    print('**************************************************')


def display_hint(hint):
    print(' '.join(hint))


def display_answer(answer):
    print(' '.join(answer))


def main():
    print(welcome_message)

    while True:
        answer = random.choice(words)
        hint = ["_"] * len(answer)
        wrong_guesses = 0
        guessed_letters = set()

        while True:
            print()
            display_man(wrong_guesses)
            print()
            display_hint(hint)

            guess = input('\nEnter a letter: ').strip().lower()

            if len(guess) != 1 or guess not in 'abcdefghijklmnopqrstuvwxyz':
                print('Please enter a single English letter.')
                continue

            if guess in guessed_letters:
                print('You already guessed that letter.')
                continue

            guessed_letters.add(guess)

            if guess in answer:
                for index, letter in enumerate(answer):
                    if letter == guess:
                        hint[index] = guess
            else:
                wrong_guesses += 1

            if "_" not in hint:
                print('\nCongratulations! You win!')
                display_answer(answer)
                break

            if wrong_guesses >= max_guesses:
                display_man(wrong_guesses)
                print(game_over)
                print(f'The correct answer is: {answer}')
                break

        while True:
            play_again = input('\nDo you want to play again? (Y/N): ').strip().lower()

            if play_again == 'y':
                break
            elif play_again == 'n':
                print('\nThanks for playing Hangman!')
                return
            else:
                print('Invalid input! Please enter Y or N.')


if __name__ == '__main__':
    main()
