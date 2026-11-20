# validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits

username = input('Enter your username: ')
if len(username) > 12:
    print('Sorry, your username is too long.')
elif not username.find(' ') == -1:
    print('Username must not contain spaces.')
elif any(char.isdigit() for char in username):
    print('Username must not contain digits.')
else:
    print(f'Registered successfully! Welcome {username}!')