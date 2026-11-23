# Concession Stand

menu = { 'POPCORN' : 1.00,
         'HOT DOG' : 2.00,
         'GIANT PRETZEL' : 2.00,
         'ASST CANDY' : 1.00,
         'SODA' : 1.00,
         'BOTTLED WATER' : 1.00 }
cart = []
total = 0

print('----------------------------------')
print('---------------MENU---------------')
print('----------------------------------')
print()

items = menu.items()
for key, value in menu.items():
    print(f'{key.upper():.<29}${value:>3.2f}')
print()

print('----------------------------------')
print('--------------TASTY---------------')
print('--------------TREATS--------------')
print('----------------------------------')

while True:
    order = input('Enter your order (c to checkout): ').upper()
    if order == 'C':
        break
    elif menu.get(order) is None:
        print('That order does not exist')
    else:
        cart.append(order)
        continue
print()
print('----------------------------------')
print('--------------RECEIPT-------------')
print('----------------------------------')
print()
for item in cart:
    price = menu[item]
    total += price
    print(f'{item:.<29}${price:>3.2f}')
print()
print(f'TOTAL{".":.<24}${total:>3.2f}')
print()
print('----------------------------------')
print('------------THANK YOU!------------')
print('----------------------------------')