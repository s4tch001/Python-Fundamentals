
import random
import string


# Encryption Configuration
CHARS = list(string.ascii_letters + string.digits + string.punctuation + ' ')
KEY = CHARS.copy()

random.shuffle(KEY)


def encrypt(plain_text):
    """Encrypt a message using the substitution cipher."""
    cipher_text = ''

    for char in plain_text:
        index = CHARS.index(char)
        cipher_text += KEY[index]

    return cipher_text


def decrypt(cipher_text):
    """Decrypt a message using the substitution cipher."""
    plain_text = ''

    for char in cipher_text:
        index = KEY.index(char)
        plain_text += CHARS[index]

    return plain_text


def main():
    print('*******************************')
    print(' Welcome to Cipher Decipher! ')
    print('*******************************')

    while True:
        choice = input('\nE - Encrypt | D - Decrypt | Q - Quit: ').strip().lower()

        if choice == 'q':
            print('Thanks for using the program!')
            break

        elif choice == 'e':
            plain_text = input('\nEnter a message to encrypt: ')
            cipher_text = encrypt(plain_text)

            print(f'\nEncrypted message: {cipher_text}')

        elif choice == 'd':
            cipher_text = input('\nEnter a message to decrypt: ')
            plain_text = decrypt(cipher_text)

            print(f'\nDecrypted message: {plain_text}')

        else:
            print('Invalid choice. Please select E, D, or Q.')


if __name__ == '__main__':
    main()
