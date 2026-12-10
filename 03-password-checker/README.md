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

