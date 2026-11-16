### Variables

## Strings
first_name = 'Pau'
food = 'Pizza'
email = 'pau@pauuu.dev'

print(f"Hello, {first_name}!") # f means format
print(f"You like {food}.")
print(f"Your email address is {email}")

## Integers
age = 36
quantity = 3
num_of_students = 30

print(f"You are {age} years old.")
print(f"You are buying {quantity} items.")
print(f"Your class has {num_of_students} students.")

## Float
price = 599.00
gpa = 3.2
distance = 5.5

print(f"The price is ₱{price}.")
print(f"The GPA is {gpa}.")
print(f"You ran {distance}km.")

## Boolean
is_student = False
for_sale = True
is_online = True

if is_student:
    print(f"You are a student.")
else:
    print(f"You are not a student.")

if for_sale:
    print("That item is for sale.")
else:
    print("That item is not available.")

if is_online:
    print("You are online.")
else:
    print("You are offline.")