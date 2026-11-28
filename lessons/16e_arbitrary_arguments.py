# *args = allows you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword-arguments
# unpacking operator

# args
# sample #1
def add(*args):
    total = 0
    for number in args:
        total += number
    return total

print(add(1,2,3))

# sample #2
def display_name(*args):
    for name in args:
        print(name, end=' ')

display_name('Spongebob', 'Squarepants')

# kwargs
# sample
print()
def print_address(**kwargs):
    for key, value in kwargs.items():

        print(f'{key.title()}: {value.title()}')

print_address(city='Taguig',
              region='Metro Manila',
              country='Philippines',
              zip='1639')

# args + kwargs
# sample

def shipping_label(*args, **kwargs):
    for arg in args:
        print(f'{arg}', end=' ')
    print()

    # check if apt is in kwargs
    if 'apt' in kwargs:
        # if true, include apt in printing
        print(f'{kwargs.get('apt')}, {kwargs.get('city')}, {kwargs.get('region')}')
    else:
        # else, print without apt to avoid error
        print(f'{kwargs.get('city')}, {kwargs.get('region')}')

    print(f'{kwargs.get('country')}, {kwargs.get('zip')}')
shipping_label('Dr.',
               'Spongebob',
               'Squarepants',
               'III',
               apt='APT #1',
               city='Taguig',
               region='Metro Manila',
               country='Philippines',
               zip='1639'
               )