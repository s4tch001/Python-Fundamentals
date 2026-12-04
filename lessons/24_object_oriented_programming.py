# Object = A "bundle" of related attributes (variables) and methods (functions). You need a "class" to create many objects.
# Class = (blueprint) used to design the structure and layout of an object

# the car python file named car.py

# import 'car' module and 'Car' class
from car import Car

car1 = Car('Mustang', '2026', 'red', False)
car2 = Car('GTR', '2026', 'blue', True)
print(car1)
print(car1.model)
print(car1.year)
print(car1.color)
print(car1.for_sale)
car1.drive()
car1.description()

print(car2)
print(car2.model)
print(car2.year)
print(car2.color)
print(car2.for_sale)
car2.stop()
car2.description()