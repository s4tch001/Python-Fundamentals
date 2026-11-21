# nested loop = a loop within another loop

# sample #1: multiplication table

for i in range(1, 11):
    for j in range(1, 11):
        print(f'{i} * {j} = {i * j}')

# sample #2: count 1 to 9 three times
for j in range(3):
    for i in range(1, 10):
        print(i, end=' ')
    print()

# sample #3: make a square or rectangle using a symbol
rows = int(input('Enter the number of rows: '))
columns = int(input('Enter the number of columns: '))
symbol = input('Enter a symbol to use: ')

for j in range(rows):
    for i in range(columns):
        print(symbol, end='')
    print()