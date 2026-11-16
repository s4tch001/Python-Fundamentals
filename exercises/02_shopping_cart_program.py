



apple_price = 3.50
banana_price = 4.20

item = input('Enter item: ')
quantity = int(input('Enter quantity: '))

if item == 'apple':
    price = apple_price
    total_price = apple_price * quantity
elif item == 'banana':
    price = banana_price
    total_price = banana_price * quantity

print()
print(f'{item} price is ${price:.2f}')
print(f'{item} x {quantity} = {total_price:.2f}')
print()
print(f'The total price is: ${total_price:.2f}')