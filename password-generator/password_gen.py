import random

def pass_gen(plen):
    charset = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()"
    password = ""

    for i in range(plen):
        password += random.choice(charset)

    return password


while True:
    length = input("Enter password length (or 'q' to quit): ")

    if length.lower() == "q":
        print("Goodbye!")
        break

    if not length.isdigit():
        print("Please enter a valid number.")
        continue

    plen = int(length) # type casting plen after in string convert into integer

    if plen < 8:
        print("Password must be at least 8 characters long.")
        continue

    # Generate 10 passwords
    for i in range(1, 17):
        print(f"{i}. Generated Password: {pass_gen(plen)}")

    print()  # Blank line before asking again