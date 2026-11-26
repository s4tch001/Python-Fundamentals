import random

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
while True:

    numOfDraw = input("Enter number of draw: ").lower()

    if numOfDraw == 'q':
        break
    elif not numOfDraw.isdigit() and numOfDraw != 'q':
        print("Invalid input")
        continue
    else:

        dice_draw = [random.choice(list(dice_art.items())) for _ in range(int(numOfDraw))]
        total = sum(key for key, value in dice_draw)
        print()
        for lines in zip(*(value for key, value in dice_draw)):
            print("  ".join(lines))
        print()
        print(f"Total: {total}")
        print()
        if input('Try again? Y/N: ').lower() == 'y':
            continue
        else:
            print('Thank you for playing!')
            break

# for dice in dice_art.values():
#     print("\n".join(dice))