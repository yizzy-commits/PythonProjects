<h1>greeting</h1>

For this script we will have Python ask our name and age and then give a greeting. 

<h2>Variable and String/f-string</h2>

To do that we will be dealing with a variable, basically a labeled box that holds a value. Our variable is going to be <<b>name</b>>.

That variable is going to hold the <<b>input("...")</b>> function which shows that text as a prompt, waits for you to type something, and hands back whatever you typed as text.

```python
name = input("What's your name? ")
```

Then using the <<b>print</b>> function we can have Python print text with the name value in-between. We use plus signs to glue the strings together.

```python
name = input("What's your name? ")
print("Hey, " + name + ". Welcome to the dark side of the keyboard.")
```


Our terminal output is as follows...

<img width="806" height="342" alt="image" src="https://github.com/user-attachments/assets/691c5430-4495-4766-b298-36305ce9a47a" />

<img width="825" height="167" alt="image" src="https://github.com/user-attachments/assets/ff12177a-2144-4dee-bb75-7a6feb2e3f18" />

To add on to this we are going to ask for the user's age and do a f-string instead of +. After a little bit of playing with it this was the code I got...

```python
name = input("What's your name? ")
age = input("What's your age? ")
print(f"Hey, {name}. Being {age} is awesome. Welcome to the dark side of the keyboard.")
```

Our terminal output was...

<img width="821" height="157" alt="image" src="https://github.com/user-attachments/assets/5315646a-12cb-46ae-81ea-0120a9ec7a43" />

<h2>Adding Integer</h2>

However, we can make this better by having our age variable stored as an actual integer and not merely symbols by using the <b>int()</b> function. For example, if we do <b>print(age +1)</b> with our current code we get an error because Python simply sees 1 and 9, not the integer 19 so it can't add. The fix is adjusting the age line to be: age = <b>int</b>(input("What's your age? ")). Then we can utlize this by changing line 3 to: print(f"Hey, {name}. <b>Next year you'll be {age + 1}.</b> Welcome to the dark side of the keyboard.")

Therefore our code now looks like...

```python
name = input("What's your name? ")
age = int(input("What's your age? "))
print(f"Hey, {name}. Next year you'll be {age +1}. Welcome to the dark side of the keyboard.")
```

Which leads to the terminal output of...

<img width="817" height="175" alt="image" src="https://github.com/user-attachments/assets/0c2aebb4-318e-499d-ad3f-98f4f0e3209a" />

<h2>Try and Except</h2>

But let's say the user types a name instead of a number when Python asks their age. Well now that our age variable is in integer form we get an error if that happens. Specifically <b>ValueError</b>. So we can use try and except to counteract this by giving python another road to take if the user messes up.

We do this by putting <b>try:</b> between our name variable and age variable lines. Then below it we make our except statement. At the bottom of our code we will write <b>except ValueError:</b> and beneath that will be our print string it'll give when the ValueError happens. In practice it looks like this...

```python
name = input("What's your name? ")

try:
    age = int(input("What's your age? "))
    print(f"Hey, {name}. Next year you'll be {age +1}. Welcome to the dark side of the keyboard.")
except ValueError:
    print("That's not a number. Try again with digits, like 67")
```

Also, what is good to keep in mind is that we should only attach except to an error we assume we might get. If we leave the except open as just "<b>except:</b>" then it'll let everything that breaks the script slide through. We want to know the bugs. 

<h2>While Loop</h2>

But the thing is the program ends instead of staying open and awaiting a valid response. Let's fix that. This introduces the while and break statements. We are going to make our try and except fall under a <b>"while True"</b>(which will be an infinite loop) statement until we get to the break (which will only run once we stop receiving a ValueError). And we will move the print function out to the bottom as it is the final output that will end the program.

```python
name = input("What's your name? ")

while True:
    try:
        age = int(input("What's your age? "))
        break
    except ValueError:
        print("That's not a number. Try again with digits, like 67")

print(f"Hey, {name}. Next year you'll be {age +1}. Welcome to the dark side of the keyboard.")
```
Now we can see it asks for a number again when we don't respond with an integer. 

<img width="697" height="225" alt="image" src="https://github.com/user-attachments/assets/4a9cb02e-1ca0-4c14-8b4e-e079c10f1f40" />

<h2>Continue and If</h2>

Now what if the user enters a fake age? Our current program would accept a negative age or absurd age. So we will add an if statement. If they put an age that is below 0 and above 120 then a message will say "Tell me your actual age" then prompt then again for a number. The continue statement is doing the heavy lifting as we can keep our while True loop and have it go back to the top until a valid age is sent.

```python
name = input("What's your name? ")

while True:
    try:
        age = int(input("What's your age? "))
        if age < 0 or age > 120:
            print(f"Tell me your actual age")
            continue
        break
    except ValueError:
        print("That's not a number. Try again with digits, like 67")

print(f"Hey, {name}. Next year you'll be {age +1}. Welcome to the dark side of the keyboard.")
```

<img width="705" height="222" alt="image" src="https://github.com/user-attachments/assets/0d24cd61-9918-43b0-bb98-a84dcc9fa4e4" />





<b>Sick!</b>
