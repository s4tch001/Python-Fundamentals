# return = statement used to end a function and send a result back to the caller

# sample #1
def add(x, y):
    z = x + y
    return z
print(add(1, 2))

def subtract(x, y):
    z = x - y
    return z
print(subtract(1, 2))

def multiply(x, y):
    z = x * y
    return z
print(multiply(1, 2))

def divide(x, y):
    z = x / y
    return z
print(divide(1, 2))

# sample #2
def create_name(first, last):
    full_name = first.capitalize() + ' ' + last.capitalize()
    return full_name
retrieve_name = create_name('john', 'smith')
print(retrieve_name)