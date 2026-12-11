import string

while True:
    password = input("Enter a password: ")
    problems = []

    if len(password) < 8:
        problems.append("Password must be at least 8 characters long.")

    has_digit = False
    for char in password:
        if char.isdigit():
            has_digit = True

    if not has_digit:
        problems.append("Password must contain at least one digit.")

    has_uppercase = False
    for char in password:
        if char.isupper():
            has_uppercase = True

    if not has_uppercase:
        problems.append("Password must contain at least one uppercase letter.")

    has_lowercase = False
    for char in password:
        if char.islower():
            has_lowercase = True

    if not has_lowercase:
        problems.append("Password must contain at least one lowercase letter.")

    has_special = False
    for char in password:
        if char in string.punctuation:
            has_special = True

    if problems:
        print("Not strong enough yet:")
        for problem in problems:
            print(f"  - {problem}")
    else:
        print("Strong password.")
        break