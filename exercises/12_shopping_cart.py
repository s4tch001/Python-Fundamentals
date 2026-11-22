# Shopping Cart Program

foods = []
prices = []
total = 0

while True:
    order = input("Enter a food to buy ([c] to checkout): ").lower()
    if order == "c":
        break
    else:
        price = float(input(f"Enter the price of {order}: $"))
        foods.append(order)
        prices.append(price)

print('------ YOUR CART ------')
for index, food in enumerate(foods):
    print(f'{food.upper()} -> ${prices[index]:.2f}')
    total += prices[index]
print('-----------------------')
print(f'TOTAL -> ${total:.2f}')
print('-----------------------')
