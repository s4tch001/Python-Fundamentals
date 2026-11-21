
# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many space
# :9 = allocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ = center align
# :+ = use a plus sign to indicate positive value
# := = place sign to leftmost position
# : = insert a space before positive numbers
# :, = comma separator

price1 = 3.14159
price2 = -987.65
price3 = 1200.34

# round to 2 decimal places
print('\nround to 2 decimal places')
print(f'Price 1 is ${price1:.2f}')
print(f'Price 2 is ${price2:.2f}')
print(f'Price 3 is ${price3:.2f}')

# allocate spaces
print('\nallocate spaces')
print(f'Price 1 is ${price1:.10}')
print(f'Price 2 is ${price2:.10}')
print(f'Price 3 is ${price3:.10}')

# left justify
print('\nleft justify')
print(f'Price 1 is ${price1:<10}')
print(f'Price 2 is ${price2:<10}')
print(f'Price 3 is ${price3:<10}')

# right justify
print('\nright justify')
print(f'Price 1 is ${price1:>10}')
print(f'Price 2 is ${price2:>10}')
print(f'Price 3 is ${price3:>10}')

# center align
print('\ncenter align')
print(f'Price 1 is ${price1:^10}')
print(f'Price 2 is ${price2:^10}')
print(f'Price 3 is ${price3:^10}')

# plus sign
print('\nplus sign')
print(f'Price 1 is ${price1:+}')
print(f'Price 2 is ${price2:+}')
print(f'Price 3 is ${price3:+}')
# or space for positive number
print('\nspace instead of positive sign')
print(f'Price 1 is ${price1: }')
print(f'Price 2 is ${price2: }')
print(f'Price 3 is ${price3: }')

# comma separator
print('\ncomma separator')
print(f'Price 1 is ${price1:,}')
print(f'Price 2 is ${price2:,}')
print(f'Price 3 is ${price3:,}')

# combined format
print('\ncombined format +,.2f')
print(f'Price 1 is ${price1:+,.2f}')
print(f'Price 2 is ${price2:+,.2f}')
print(f'Price 3 is ${price3:+,.2f}')