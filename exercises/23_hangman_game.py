
import random
from wordlist import words # import words from wordlist.py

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
