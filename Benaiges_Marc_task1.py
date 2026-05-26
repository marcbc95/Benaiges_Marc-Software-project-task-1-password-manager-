# Complete Password Manager Implementation

import json
import random
import string

import json
import random
import string

# Caesar cipher encryption and decryption functions
SHIFT = 3

def caesar_encrypt(text, shift):
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            shifted = ord(char) + shift

            if char.islower():
                while shifted > ord('z'):
                    shifted -= 26
                while shifted < ord('a'):
                    shifted += 26

            elif char.isupper():
                while shifted > ord('Z'):
                    shifted -= 26
                while shifted < ord('A'):
                    shifted += 26

            encrypted_text += chr(shifted)
        else:
            encrypted_text += char

    return encrypted_text


# Caesar cipher decryption
def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


# Password strength checker
def is_strong_password(password):
    """
    Check whether a password is strong.

    Rules:
    - At least 8 characters
    - Contains uppercase letters
    - Contains lowercase letters
    - Contains digits
    - Contains special characters
    """

    if len(password) < 8:
        return False

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in string.punctuation for char in password)

    return has_upper and has_lower and has_digit and has_special


# Password generator function
def generate_password(length):
    """
    Generate a random strong password.
    """

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))

    return password


# Lists to store password information
encrypted_passwords = []
websites = []
usernames = []


# Function to add a new password
def add_password():
    """
    Add a new password to the password manager.
    """

    website = input("Enter website: ")
    username = input("Enter username: ")

    choice = input("Generate strong password? (y/n): ").lower()

    if choice == 'y':
        length = int(input("Enter password length: "))
        password = generate_password(length)
        print(f"Generated password: {password}")
    else:
        password = input("Enter password: ")

        if not is_strong_password(password):
            print("Warning: Password is weak.")
        else:
            print("Password strength is good.")

    # NOTE:
    # Using Caesar cipher encryption as required (educational purposes only).
    encrypted = caesar_encrypt(password, SHIFT)

    websites.append(website)
    usernames.append(username)
    encrypted_passwords.append(encrypted)

    print("Password added successfully!")


# Function to retrieve a password
def get_password():
    """
    Retrieve a password for a given website.
    """

    website = input("Enter website name: ")

    if website in websites:
        index = websites.index(website)

        username = usernames[index]
        encrypted_password = encrypted_passwords[index]
        decrypted_password = caesar_decrypt(encrypted_password, SHIFT)

        print("\nAccount Details")
        print(f"Website : {website}")
        print(f"Username: {username}")
        print(f"Password: {decrypted_password}")

    else:
        print("Website not found.")


# Function to save passwords to a JSON file
def save_passwords():
    """
    Save password vault to a JSON file.
    """

    vault = []

    for i in range(len(websites)):
        vault.append({
            "website": websites[i],
            "username": usernames[i],
            "password": encrypted_passwords[i]
        })

    with open("vault.txt", "w") as file:
        json.dump(vault, file, indent=4)

    print("Passwords saved successfully!")


# Function to load passwords from a JSON file
def load_passwords():
    """
    Load passwords from vault file.
    """

    global websites, usernames, encrypted_passwords

    try:
        with open("vault.txt", "r") as file:
            vault = json.load(file)

        websites.clear()
        usernames.clear()
        encrypted_passwords.clear()

        for entry in vault:
            websites.append(entry["website"])
            usernames.append(entry["username"])
            encrypted_passwords.append(entry["password"])

        print("Passwords loaded successfully!")

    except FileNotFoundError:
        print("No saved vault found.")

    except json.JSONDecodeError:
        print("Error reading vault file.")


# Main function
def main():
    """
    Main user interface.
    """

    while True:
        print("\nPassword Manager Menu")
        print("1. Add Password")
        print("2. Get Password")
        print("3. Save Passwords")
        print("4. Load Passwords")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_password()

        elif choice == "2":
            get_password()

        elif choice == "3":
            save_passwords()

        elif choice == "4":
            load_passwords()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


# Run program
if __name__ == "__main__":
    main()

