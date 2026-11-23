
# 2D List:
# list = [list], [list], [list]

fruits = ["apple", "orange", "banana", "coconut"]
vegetables = ["celery", "carrots", "potatoes"]
meat = ["chicken", "fish", "turkey"]

groceries = [fruits, vegetables, meat]

# iterate all of the elements inside the list within a list.
for collection in groceries:
    for item in collection:
        print(item, end=" ")
    print()

print(groceries[0][3]) # groceries[0] = fruits, then fruits[3] = "coconut"