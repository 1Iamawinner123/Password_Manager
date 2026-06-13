import random
import string

passwords = {}

# Load saved passwords
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            site, pwd = line.strip().split(":", 1)
            passwords[site] = pwd
except FileNotFoundError:
    pass


def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%&"
    password = "".join(random.choice(chars) for _ in range(8))
    return password


while True:
    print("\n----- PERSONAL PASSWORD MANAGER -----")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Generate Password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        site = input("Enter website: ")
        pwd = input("Enter password: ")

        passwords[site] = pwd  # Update dictionary

        with open("passwords.txt", "a") as file:
            file.write(f"{site}:{pwd}\n")

        print("Password Saved Successfully!")

    elif choice == "2":
        if not passwords:
            print("No passwords stored.")
        else:
            print("\nSaved Passwords:")
            for site, pwd in passwords.items():
                print(f"{site}: {pwd}")

    elif choice == "3":
        print("Generated Password:", generate_password())

    elif choice == "4":
        print("Okay, Bye!")
        break

    else:
        print("Invalid Input! Please try again.")