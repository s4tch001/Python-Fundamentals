# Set = {} unordered and immutable, but Add/Remove OK. No duplicates

# set
fruits = {'apple', 'banana', 'mango', 'orange'}
print(fruits)
# length
print(len(fruits))
# print values of the set one by one
for fruit in fruits:
    print(fruit)
# in operator
print('apple' in fruits) # True
# add
fruits.add('pineapple')
print(fruits)
# remove
fruits.remove('pineapple')
print(fruits)
# pop - it will remove what the element is first, so it's random because set is unordered
fruits.pop()
print(fruits)
# clear
fruits.clear()
print(fruits)