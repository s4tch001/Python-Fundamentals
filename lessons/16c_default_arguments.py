# default arguments = A default value for certain parameters. Default is used when that argument is omitted. Make your functions more flexible, reduces # of arguments. 1. positional, 2. default, 3. keyword, 4. arbitrary

# sample #1
def net_price(list_price: float, discount: float = 0, tax: float = 0.05) -> float:
    return list_price * (1 - discount) * (1 + tax)

print(f'${net_price(500):,.2f}')
print(f'${net_price(500, 0.1):,.2f}')
print(f'${net_price(500, 0.1, 0):,.2f}')