# collection = single "variable" used to store multiple values
# List = [] ordered and changeable. Duplicated = OK

# list
fruits = ['apple','banana','mango', 'orange']
print(fruits)
print(len(fruits)) # 4 because it contains 4 values
print(fruits[1]) # banana
# print values of the list one by one
for fruit in fruits:
    print(fruit)
# find value within the list
print('apple' in fruits) # true
# change the value of the list
fruits[0] =  'pineapple'
print(fruits)
# add grapes at the end of the list
fruits.append('grapes')
print(fruits)
# removing an element in the list
fruits.remove('grapes')
print(fruits)
# insert
fruits.insert(0, 'grapes')
print(fruits) # ['grapes', 'pineapple', 'banana', 'mango', 'orange']
# sort
fruits.sort()
print(fruits) # ['banana', 'grapes', 'mango', 'orange', 'pineapple']
print(fruits[1]) # grapes
# reverse sort
fruits.sort(reverse=True)
print(fruits)
# clear
fruits.clear()
print(fruits) # []
# return an index of an element
fruits = ['grapes', 'pineapple', 'banana', 'mango', 'orange', 'banana']
print(fruits.index("banana"))
# count
print(fruits.count("banana"))