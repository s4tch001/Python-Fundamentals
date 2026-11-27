import random

# Initialize variables and dice patterns
total = 0
dice_art = {
    1: (
        "+-----------+",
        "|           |",
        "|     ●     |",
        "|           |",
        "+-----------+"
    ),
    2: (
        "+-----------+",
        "| ●         |",
        "|           |",
        "|         ● |",
        "+-----------+"
    ),
    3: (
        "+-----------+",
        "| ●         |",
        "|     ●     |",
        "|         ● |",
        "+-----------+"
    ),
    4: (
        "+-----------+",
        "| ●       ● |",
        "|           |",
        "| ●       ● |",
        "+-----------+"
    ),
    5: (
        "+-----------+",
        "| ●       ● |",
        "|     ●     |",
        "| ●       ● |",
        "+-----------+"
    ),
    6: (
        "+-----------+",
        "| ●       ● |",
        "| ●       ● |",
        "| ●       ● |",
        "+-----------+"
    )
}

# Main game loop
while True:

    # Prompt the user for the number of dice to roll
    num_of_draw = input("Enter number of draw: ").lower()

    # Exit the game if the user enters 'q'
    if num_of_draw == 'q':
        break

    # Validate user input
    elif not num_of_draw.isdigit():
        print("Invalid input")
        continue

    # Process valid input
    else:

        # Randomly select dice and calculate the total
        dice_draw = [random.choice(list(dice_art.items())) for _ in range(int(num_of_draw))]
        total = sum(key for key, value in dice_draw)

        # Display all dice horizontally
        print()
        for lines in zip(*(value for key, value in dice_draw)):
            print("  ".join(lines))

        # Display the total dice value
        print()
        print(f"Total: {total}")
        print()

        # Ask the user if they want to play again
        if input('Try again? Y/N: ').lower() == 'y':
            continue
        else:
            print('Thank you for playing!')
            break