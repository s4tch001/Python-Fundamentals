
import random
import time


# Game Configuration
SYMBOLS = ('🍒', '🍉', '🍋', '🍎', '✨')

PAYOUTS = {
    '🍒': 5,
    '🍉': 7,
    '🍋':10,
    '🍎': 13,
    '✨': 15
}

SLOT_COUNT = 3


def spin_row():
    """Generate a random row of slot symbols."""
    return [random.choice(SYMBOLS) for _ in range(SLOT_COUNT)]


def print_row(spin_result):
    """Display the slot machine result."""
    print(' | '.join(spin_result))


def get_payout(spin_result, bet):
    """Calculate the player's winnings."""
    if len(set(spin_result)) == 1:
        symbol = spin_result[0]
        multiplier = PAYOUTS.get(symbol, 0)

        return bet * multiplier

    return 0


def spin(bet):
    """Play one round and return the winnings."""
    print('\nSpinning...')
    time.sleep(1)

    spin_result = spin_row()
    print_row(spin_result)

    prize = get_payout(spin_result, bet)

    if prize > 0:
        print(f'\nCongratulations! You won {prize:,.2f} coins!')
    else:
        print('\nSorry, you did not win.')

    return prize



def main():
    print('******************************')
    print('     Welcome to Slot Machine  ')
    print('******************************')
    print(f'Symbols: {" ".join(SYMBOLS)}')
    print('\nPayouts:')

    for symbol, multiplier in PAYOUTS.items():
        print(f'{symbol}: {multiplier}x')

    print('\nEnter Q to quit.')

    # Main game loop
    while True:

        # Get bet amount
        while True:
            bet_input = input('\nEnter your bet (coins) or Q to quit: ').strip()

            if bet_input.lower() == 'q':
                print('\nThanks for playing!')
                return

            try:
                bet = float(bet_input)

                if bet <= 0:
                    print('Bet must be greater than zero.')
                else:
                    break

            except ValueError:
                print('Invalid bet. Please enter a valid number.')

        # Play
        spin(bet)


if __name__ == '__main__':
    main()
