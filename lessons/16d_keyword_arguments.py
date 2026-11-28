# keyword_arguments = an argument preceded by an identifier. It helps with readability. Order of arguments doesn't matter.

# sample #1
def hello(greeting, title, first_name, last_name):
    print(f'{greeting}, {title} {first_name} {last_name}.')

hello(first_name='Spongebob', last_name='Squarepants', greeting='Hello', title='Mr.')

# sample #2
def get_phone(country, area, first, last):
    return f'{country}-{area}-{first}-{last}'

phone_num = get_phone(country='+63', area='123', first='456', last='7890')
print(phone_num)