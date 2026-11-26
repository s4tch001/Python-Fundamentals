import random

computer_score = 0
user_score = 0
is_playing = True
rd_count = 1
round_history = {
    'User': [],
    'Computer': []
}
moves = ('rock', 'paper', 'scissors')

print('------------------------------------------------')
print('-------------- Rock Paper Scissors -------------')
print('------------------- Race to 5 ------------------')
print('------------------------------------------------')

def show_statistics():
    print('\n------------------------------ GAME STATISTICS ------------------------------')

    print(f'{"":<12}', end='')

    for i in range(len(round_history['User'])):
        print(f'R{i + 1:<3}', end='')

    print(f'{"Total":>7}')

    for player in round_history:
        print(f'{player:<12}', end='')

        for result in round_history[player]:
            print(f'{result:<4}', end='')

        score = user_score if player == 'User' else computer_score
        print(f'{score:>7}')

    print('------------------------------------------------------------------------------')

while is_playing:
    computer_move = random.choice(moves)

    print(f'\nROUND {rd_count}:')
    user_move = input('Enter your move: ').lower().strip()

    if user_move not in moves:
        print('Invalid Move! Try again.')
        continue

    print()

    if (user_move == 'rock' and computer_move == 'scissors') or \
            (user_move == 'scissors' and computer_move == 'paper') or \
            (user_move == 'paper' and computer_move == 'rock'):

        print('You won the round!')
        user_score += 1
        round_history['User'].append('O')
        round_history['Computer'].append('X')

    elif user_move == computer_move:
        print('Draw!')
        round_history['User'].append('-')
        round_history['Computer'].append('-')

    else:
        print('Computer won the round!')
        computer_score += 1
        round_history['User'].append('X')
        round_history['Computer'].append('O')

    print(f'User move: {user_move} - Computer move: {computer_move}')
    print(f'User Score: {user_score} - Computer Score: {computer_score}')

    if user_score >= 5:
        is_playing = False
        print('\nGame Over! You Won!')
        show_statistics()

    elif computer_score >= 5:
        is_playing = False
        print('\nGame Over! Computer Won!')
        show_statistics()

    else:
        rd_count += 1

