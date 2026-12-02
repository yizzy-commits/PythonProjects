name = input("What's your name? ")

while True:
    try:
        age = int(input("What's your age? "))
        break
    except ValueError:
        print("That's not a number. Try again with digits, like 67")

print(f"Hey, {name}. Next year you'll be {age +1}. Welcome to the dark side of the keyboard.")
