# Match-case Statement (switch): An alternative to using many elif statements. Execute some code if a value matches a 'case'. Benefits: cleaner and syntax is more readable.

# if version
# def day_of_week(day):
#     if day == 1:
#         return 'Monday'
#     elif day == 2:
#         return 'Tuesday'
#     elif day == 3:
#         return 'Wednesday'
#     elif day == 4:
#         return 'Thursday'
#     elif day == 5:
#         return 'Friday'
#     elif day == 6:
#         return 'Saturday'
#     else:
#         return 'Not a valid day'



# match case statement version
# sample #1
def day_of_week(day):
    match day:
        case 1:
            return 'Monday'
        case 2:
            return 'Tuesday'
        case 3:
            return 'Wednesday'
        case 4:
            return 'Thursday'
        case 5:
            return 'Friday'
        case 6:
            return 'Saturday'
        case 7:
            return 'Sunday'
        case _:
            return 'Not a valid day'

print(day_of_week(1))

# sample #2
def is_weekend(day):
    match day:
        case 'Sunday' | 'Saturday':
            return True
        case 'Monday' | 'Tuesday' | 'Wednesday' | 'Thursday' | 'Friday':
            return False
        case _:
            return 'Not a valid input'

print(is_weekend('Sunday'))