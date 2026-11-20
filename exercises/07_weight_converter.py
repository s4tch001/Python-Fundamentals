import sys

mode = input('[1] Pounds to Kilograms | [2] Kilograms to Pounds\nSelect an option: ')

if mode == "1":
    pounds = float(input('Enter a number in pounds: '))
    kilograms = pounds * 0.453592
    print(f'{pounds:.2f}lbs = {kilograms:.1f}kg')
elif mode == "2":
    kilograms = float(input('Enter a number in kilograms: '))
    pounds = kilograms * 2.20462
    print(f'{kilograms:.2f}kg = {pounds:.1f}lbs')
else:
    print('Invalid option')
    sys.exit(0)