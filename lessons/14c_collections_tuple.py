# Tuple = () ordered and unchangeable. Duplicates OK. Faster

# tuple
fruits = ('apple', 'banana', 'mango', 'orange')
print(fruits)
# length
print(len(fruits))
# in operator
print('apple' in fruits) # True
# index
print(fruits.index('apple'))
# count
print(fruits.count('apple'))
# print values of the tuple one by one
for fruit in fruits:
    print(fruit)