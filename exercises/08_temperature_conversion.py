unit = float(input("Enter temperature: "))
conversion_method = (input("[C] Celcius to Farenheit | [F] Farenheit to Celcius\nEnter conversion method: ")).lower()

if conversion_method == "c":
    result = round((unit * 1.8) + 32, 1)
    print(f'{result}°F')
elif conversion_method == "f":
    result = round((unit - 32) / 1.8, 1)
    print(f'{result}°C')
else:
    print('Invalid option')