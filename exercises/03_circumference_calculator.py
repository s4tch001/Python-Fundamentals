import math

calc_method = input('Calculate using [d]iameter, using [r]adius: ')

if calc_method == 'd':
    diameter = float(input('Enter diameter: '))
    circumference = math.pi * diameter
elif calc_method == 'r':
    radius = float(input('Enter radius: '))
    circumference = 2 * math.pi * radius

print(f'The circumference is {round(circumference, 2)}')