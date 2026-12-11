<h1>password checker</h1>
<b>What it does:</b> asks for a password, checks it against a few rules, and tells you exactly what's missing. Loops until the password passes.

<b>Rules to check:</b>

At least 8 characters

Has an uppercase letter

Has a lowercase letter

Has a digit

Has a special character (!@#$% etc.)

<b>New concepts:</b>

len() for length

for loops, to look at a string one character at a time

String methods: .isupper(), .islower(), .isdigit()

import string and string.punctuation 

Lists, to collect the problems and print them all at once

<h2>import string</h2>
This is a new concept for me. Import is how we bring in modules which are ready-made toolkits. The module we want is the string module. That's because it has premade text like string.punctuation, which is just a string holding every special character (!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~). We are going to check if one of those symbols is in the password. Instead of typing them all out yourself, you can use the premade list. So we start by typing...

```python
import string
```

<h2>problems = []</h2>
Now that our string toolkit is with us we can get started. We'll first use the input statement to make our password variable. password = input() Then we will use the new concept of empty lists. As the password checker goes through the requirements we want to list the issues. These issues will go in the problems = [] list.

```python
import string

password = input("Enter a password: ")
problems = []
```

<h2>problems.append</h2>
Now that we have our structure we will make the different requirements and if they don't pass then add it to the problems list via problems.append.

<h3>len(password)</h3>
Our length requirement will check for a length of at least 8 characters. We will write an if statement with len(password) < 8: . If it's true then the append statement will run, adding it to the list of problems.

```python
if len(password) < 8:
    problems.append("Password must be at least 8 characters long.")
```

<h3>has_digit</h3>
We create our has_digit variable set as False and if it stays false after checking with the for loop then it adds to the problem list. Repeat this logic.

```python
has_digit = False
for char in password:
    if char.isdigit():
        has_digit = True

if not has_digit:
    problems.append("Password must contain at least one digit.")
```

<h3>has_uppercase</h3>

```python
has_uppercase = False
for char in password:
    if char.isupper():
        has_uppercase = True

if not has_uppercase:
    problems.append("Password must contain at least one uppercase letter.")
```

<h3>has_lowercase</h3>

```python
has_lowercase = False
for char in password:
    if char.islower():
        has_lowercase = True

if not has_lowercase:
    problems.append("Password must contain at least one lowercase letter.")
```

<h3>has_special</h3>

```python
has_special = False
for char in password:
    if char in string.punctuation:
        has_special = True

if not has_special:
    problems.append("Password must contain at least one special character.")
```

<h2>if problems</h2>
We need to print out all the messages we have prepared when the password doesn't abide by the rules. We will do that by an if problems statement and else statement.

```python
if problems:
        print("Not strong enough yet:")
        for problem in problems:
            print(f"  - {problem}")
    else:
        print("Strong password.")
        break
```

<h2>while True</h2>
Our final touch to make this work is having the while True statement with everything except import string indented underneath. This means python will ask for a password and display the problems infinitly until we reach that else statement we just visited which has the break.

```python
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
```
