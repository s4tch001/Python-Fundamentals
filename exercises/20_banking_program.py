
def show_balance(balance):
    print('\n--------------------------------------------')
    print('-----------------Your Balance---------------')
    print('--------------------------------------------')
    print(f'Balance: ${balance:,.2f}')
    print()


def get_valid_amount(prompt, max_amount=None):
    while True:
        user_input = input(prompt).strip()

        try:
            amount = float(user_input)

            if amount <= 0:
                print('Amount must be greater than zero!')
                continue

            if max_amount is not None and amount > max_amount:
                print(f'Insufficient funds! Maximum allowed: ${max_amount:,.2f}')
                continue

            return amount

        except ValueError:
            print('Invalid input! Please enter a whole number.')


def deposit(balance):
    print(f'\nCurrent balance: ${balance:,.2f}')

    deposit_amount = get_valid_amount(
        'Enter deposit amount: $'
    )

    balance += deposit_amount

    print(f'\nSuccessfully deposited ${deposit_amount:,.2f}!')
    print(f'New balance: ${balance:,.2f}\n')

    return balance


def withdraw(balance):
    print(f'\nCurrent balance: ${balance:,.2f}')

    withdraw_amount = get_valid_amount(
        'Enter withdrawal amount: $',
        max_amount=balance
    )

    balance -= withdraw_amount

    print(f'\nSuccessfully withdrawn ${withdraw_amount:,.2f}!')
    print(f'New balance: ${balance:,.2f}\n')

    return balance


def display_menu():
    print('---------------------------------------------')
    print('----------------Banking Program--------------')
    print('---------------------------------------------')
    print('1: Show Balance')
    print('2: Deposit')
    print('3: Withdraw')
    print('4: Exit')
    print('---------------------------------------------')

    return input('Enter your choice (1-4): ').strip()


def main():
    balance = 10000
    is_running = True
    while is_running:
        user_input = display_menu()

        match user_input:
            case '1':
                show_balance(balance)

            case '2':
                balance = deposit(balance)

            case '3':
                balance = withdraw(balance)

            case '4':
                print('\nThank you for using our banking program!')
                is_running = False

            case _:
                print('\nInvalid choice! Please select 1-4.\n')


if __name__ == '__main__':
    main()
