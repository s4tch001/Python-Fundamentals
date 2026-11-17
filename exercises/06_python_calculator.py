import sys

# user inputs
operator = input("[+] Addition | [-] Subtraction | [*] Multiplication | [/] Division\nSelect operator: ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# check if the number is decimal
# returns true if the number is not a whole number
def check_decimal(num):
    return num % 1 != 0

# main calculations
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero")
        sys.exit()
    result = num1 / num2
else:
    print("Invalid operator")
    sys.exit() # end the program

# number formatting
# if the number is a whole number, it will remove decimal places.
# else if the number is not a whole number, it will format it to two decimal places.
def format_number(num):
    if check_decimal(num):
        return f"{num:.2f}"
    return f"{num:.0f}"

# print the calculation
print(f"{format_number(num1)} {operator} {format_number(num2)} = {format_number(result)}")

