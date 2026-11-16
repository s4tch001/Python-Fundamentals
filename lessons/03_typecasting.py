### Typecasting ###
## the process of converting a variable from one data type to another ##
# str(), int(), float() & bool()

name = 'Pau'
age = 36
gpa = 3.2
is_student = True

print(type(gpa)) # get the data type of the variable

gpa = int(gpa) # converts float to int
print(type(gpa))
print(gpa)

age = float(age) # converts int to float
print(type(age))
print(age)

age = str(age) # converts int to str
print(type(age))
print(age)

name = bool(name)
print(type(name))
print(name)
