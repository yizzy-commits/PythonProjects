name = input("What's your name? ")

while True: # Infinite loop until break is reached 
    try:
        age = int(input("What's your age? "))
        if age < 0 or age > 120:
            print("Tell me your actual age.")
            continue # Replay loop to prompt for age again
        break # Valid ages don't trigger if statement and can exit to final print
    except ValueError: # int() raises ValueError on non-numbers; catch it and re-prompt
        print("That's not a number. Try again with digits, like 67")

print(f"Hey, {name}. Next year you'll be {age + 1}. Welcome to the dark side of the keyboard.")
