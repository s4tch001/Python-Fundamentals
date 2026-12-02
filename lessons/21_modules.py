# Module = a file containing code you want to include in your program. Use 'import' to include a module (built-in or your own). It is useful to break up a large program reusable separate files.

# help function
# print(help("modules"))

# sample #1
import math as m
from math import sqrt

print(m.pi)
print(sqrt(100))

# sample #2
# i've created example_module_21.py
import example_module_21 as module21

result = module21.pi
print(result)

result = module21.square(10)
print(result)

result = module21.cube(10)
print(result)

result = module21.circumference(10)
print(result)

result = module21.area(10)
print(result)