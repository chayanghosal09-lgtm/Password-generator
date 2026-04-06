import random
import string

def generate_password(length):
    # Define character sets
    letters = string.ascii_letters
    digits = string.digits
    special_chars = string.punctuation
# Combine all characters
    all_characters = letters + digits + special_chars

    # Generate random password
    password = ''.join(random.choice(all_characters) for i in range(length))

    return password


# User Input
try:
    length = int(input("Enter the desired password length: "))

    if length <= 0:
        print("Please enter a positive number.")
    else:
        password = generate_password(length)
        print("Generated Password:", password)

except ValueError:
    print("Invalid input! Please enter a number.")
