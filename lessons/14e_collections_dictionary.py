# dictionary = a collection of {key:value} pairs ordered and changeable. No duplicates.

capitals = { "USA" : "Washington D.C.",
             "India" : "New Delhi",
             "China" : "Beijing",
             "Russia" : "Moscow" }

# print(dir(capitals)) # available methods in dictionary
# print(help(capitals)) # documentation about dictionary

print(capitals.get("USA")) # print Washington D.C.
print(capitals.get("Japan")) # return "None"

# to check if a key exist in dictionary
if capitals.get("Japan"):
    print("That capital exists")
else:
    print("That capital does not exist")

# update
capitals.update({"Germany" : "Berlin"})
print(capitals)

# pop -> to remove
capitals.pop("Germany")
print(capitals)

# popitem -> removing the last key
capitals.popitem()
print(capitals)

# clear
capitals.clear()
print(capitals)

# iterate
capitals = { "USA" : "Washington D.C.",
             "India" : "New Delhi",
             "China" : "Beijing",
             "Russia" : "Moscow" }
for capital in capitals:
    print(f'{capital} -> {capitals[capital]}')

# get all the keys (not the value)
keys = capitals.keys()
print(keys) # dict_keys(['USA', 'India', 'China', 'Russia'])

values = capitals.values()
print(values) # dict_values(['Washington D.C.', 'New Delhi', 'Beijing', 'Moscow'])

# iterate keys
for key in capitals.keys():
    print(key)

# iterate capitals
for value in capitals.values():
    print(value)

# items
capitals = { "USA" : "Washington D.C.",
             "India" : "New Delhi",
             "China" : "Beijing",
             "Russia" : "Moscow" }
items = capitals.items()
print(items)

# iterate items

for key, value in capitals.items():
    print('Country -> Capital')
    print(f'{key} -> {value}')
