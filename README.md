# Learn Python - From Beginner to Advanced

A structured, practical Python course that starts with your first program and gradually moves into professional software development.

**Language:** Python 3  
**Level:** Beginner → Intermediate → Advanced  
**Audience:** Anyone learning Python, including developers who already know another language  
**Approach:** Python-first explanations, runnable examples, exercises, and projects

---

# How to use this course

This course teaches Python itself. It does not assume you already know Python or that you need to learn it through another language.

A few comparisons with JavaScript may appear when they genuinely clarify a concept, but Python remains the focus.

For each topic:

1. Read the explanation.
2. Type and run the examples.
3. Change the examples and observe what happens.
4. Complete the exercises without copying the examples.
5. Move forward only when you understand the main idea.

Do not try to memorize every function. Learn how to understand the problem, use the documentation, and write clear code.

## Course roadmap

| Stage | Topics |
|---|---|
| 1. Foundations | First program, `print()`, comments, variables, data types, input, conversion |
| 2. Basic logic | Operators, conditions, loops, strings |
| 3. Collections | Lists, tuples, dictionaries, sets, slicing, comprehensions |
| 4. Functions | Parameters, return values, scope, arguments, lambda, recursion |
| 5. Code organization | Modules, packages, imports, virtual environments, pip |
| 6. Working with data | Files, paths, JSON, CSV, dates, regular expressions |
| 7. Errors and debugging | Exceptions, custom exceptions, debugging, logging |
| 8. Object-oriented Python | Classes, objects, inheritance, composition, properties, dataclasses |
| 9. Python internals | Iterables, iterators, generators, decorators, context managers |
| 10. Modern Python | Type hints, protocols, generics, structural pattern matching |
| 11. Concurrency | Threads, processes, `asyncio`, `async` and `await` |
| 12. Backend development | HTTP, APIs, FastAPI, validation, authentication |
| 13. Databases | SQL, drivers, transactions, SQLAlchemy, migrations |
| 14. Quality and security | pytest, linting, typing checks, secure coding |
| 15. Production | Configuration, deployment, Docker, monitoring |
| 16. Projects | CLI tools, automation, APIs, database applications |

---

# Stage 0 - Prepare your environment

## 0.1 Install Python

Install a current Python 3 version from:

<https://www.python.org/downloads/>

On Ubuntu or many Linux distributions, check the installed version with:

```bash
python3 --version
```

Check whether `python` is also available:

```bash
python --version
```

Throughout this course, examples use `python`. If your machine uses `python3`, replace the command accordingly.

## 0.2 Create a learning directory

```bash
mkdir learn-python
cd learn-python
```

Create a file:

```bash
touch hello.py
```

Open the directory in your code editor.

## 0.3 Run a Python file

```bash
python hello.py
```

Python source files normally use the `.py` extension.

## 0.4 Use the interactive interpreter

Run:

```bash
python
```

You can now type Python expressions directly:

```python
>>> 2 + 3
5
>>> print("Hello")
Hello
```

Exit with:

```python
exit()
```

The interactive interpreter is useful for experimenting with small expressions. For programs you want to keep, use `.py` files.

---

# Stage 1 - Python Fundamentals

## 1. Your first Python program

Create `hello.py`:

```python
print("Hello, World!")
```

Run:

```bash
python hello.py
```

Output:

```text
Hello, World!
```

You have just written and executed a Python program.

### 1.1 What is `print()`?

`print()` is a built-in function that writes information to the standard output, usually your terminal.

```python
print("Hello")
print("Welcome to Python")
print(2026)
print(10 + 5)
```

Output:

```text
Hello
Welcome to Python
2026
15
```

You can print text, numbers, variables, and expressions.

### 1.2 Printing multiple values

```python
name = "Claudio"
age = 17

print("Name:", name)
print("Age:", age)
```

You can pass several arguments to one call:

```python
print("Name:", name, "| Age:", age)
```

The default separator between arguments is a space.

Change it with `sep`:

```python
print("Python", "is", "fun", sep="-")
```

Output:

```text
Python-is-fun
```

Change the ending with `end`:

```python
print("Hello", end=" ")
print("World")
```

Output:

```text
Hello World
```

By default, `print()` ends with a newline.

### 1.3 Comments

Comments are notes for developers. Python does not execute them.

```python
# This is a comment
print("Hello")
```

A comment can also appear after a statement:

```python
name = "Claudio"  # Store the developer's name
```

Use comments to explain why something is done when the reason is not obvious. Avoid comments that merely repeat what the code already says.

Python uses `#` for comments. Triple-quoted strings are not comments; they are strings and are often used as docstrings.

### 1.4 Basic indentation

Python uses indentation to identify code blocks.

```python
if True:
    print("This line belongs to the if block")

print("This line is outside the block")
```

Use four spaces for each indentation level. Indentation is part of Python syntax.

---

## 2. Variables

A variable is a name that refers to a value.

```python
name = "Claudio"
age = 17
country = "Angola"

print(name)
print(age)
print(country)
```

You do not need to declare a variable with a keyword. Assignment creates the name.

### 2.1 Assigning and changing values

```python
language = "JavaScript"
print(language)

language = "Python"
print(language)
```

A variable can be assigned a new value.

Python does not have built-in `let` and `const` declarations. Uppercase names are conventionally used for values that should be treated as constants:

```python
MAX_USERS = 100
PI = 3.14159
```

This is a convention, not an enforced constant declaration.

### 2.2 Naming rules

Good names:

```python
first_name = "Ana"
total_price = 1500
is_active = True
user_count = 20
```

Rules:

- Names may contain letters, numbers, and underscores.
- Names cannot start with a number.
- Names are case-sensitive.
- Reserved Python keywords cannot be used as variable names.

Python conventionally uses `snake_case` for variables and functions.

```python
user_name = "Ana"
```

### 2.3 Multiple assignment

```python
name, age, active = "Ana", 20, True

print(name)
print(age)
print(active)
```

Assign the same value to multiple names:

```python
x = y = z = 0
```

Use multiple assignment when it makes the code clearer, not merely to shorten it.

---

## 3. Data types

A data type describes the kind of value an object represents.

Python is dynamically typed. You do not normally specify a variable's type when assigning it.

### 3.1 Strings - `str`

Strings represent text.

```python
name = "Ana"
message = 'Welcome to Python'

print(name)
print(message)
print(type(name))
```

Both single and double quotes can create strings.

For text spanning multiple lines:

```python
message = """This is a
multiline string."""

print(message)
```

### 3.2 Integers - `int`

Integers are whole numbers:

```python
age = 17
year = 2026
temperature = -5

print(type(age))
```

Python integers can represent very large values, limited by available memory.

### 3.3 Floating-point numbers - `float`

Floats represent numbers with a decimal component:

```python
price = 19.99
height = 1.75
temperature = -2.5

print(type(price))
```

Floating-point arithmetic is approximate. For example:

```python
print(0.1 + 0.2)
```

The result may display as `0.30000000000000004`. This is normal binary floating-point behaviour, not a Python bug.

For financial calculations requiring decimal precision, investigate the `decimal` module.

### 3.4 Booleans - `bool`

A boolean represents truth:

```python
is_logged_in = True
has_permission = False

print(is_logged_in)
print(type(is_logged_in))
```

Python boolean values are exactly `True` and `False`, with capital letters.

### 3.5 None - `NoneType`

`None` represents the absence of a value:

```python
user = None

print(user)
print(type(user))
```

Check it with:

```python
if user is None:
    print("No user is available")
```

Use `is None`, rather than `== None`, as the normal Python style.

### 3.6 Inspect a type with `type()`

```python
name = "Ana"
age = 20
price = 10.5
active = True
nothing = None

print(type(name))
print(type(age))
print(type(price))
print(type(active))
print(type(nothing))
```

### 3.7 Check a type with `isinstance()`

```python
age = 20

print(isinstance(age, int))  # True
print(isinstance(age, str))  # False
```

`isinstance()` is generally the preferred way to check whether an object belongs to a type or its subclasses.

### 3.8 Dynamic typing in practice

A name can refer to values of different types at different times:

```python
value = 10
print(type(value))

value = "ten"
print(type(value))
```

This is allowed. It does not mean that changing types everywhere is a good design. Clear and predictable values make programs easier to maintain.

---

## 4. Type conversion

Type conversion changes a value from one type to another.

Common built-in conversion functions:

| Function | Purpose |
|---|---|
| `str()` | Convert to string |
| `int()` | Convert to integer |
| `float()` | Convert to float |
| `bool()` | Convert to boolean |
| `list()` | Create a list |
| `tuple()` | Create a tuple |
| `set()` | Create a set |

Examples:

```python
age_text = "17"
age = int(age_text)

price_text = "19.99"
price = float(price_text)

number = 100
number_text = str(number)

print(age + 1)
print(price)
print(number_text)
```

### 4.1 Conversion errors

```python
number = int("hello")
```

This raises a `ValueError`, because `"hello"` is not a valid integer representation.

You will learn to handle this safely in the exceptions stage.

### 4.2 Boolean conversion

Some values are considered false:

```python
print(bool(0))
print(bool(""))
print(bool(None))
print(bool([]))
print(bool({}))
```

Non-empty strings and collections, and non-zero numbers, are generally true:

```python
print(bool(1))
print(bool("Python"))
print(bool([1, 2]))
```

This behaviour is called truth-value testing.

---

## 5. Strings in detail

Strings are one of the most frequently used types in Python.

### 5.1 Concatenation

Join strings with `+`:

```python
first_name = "Ana"
last_name = "Silva"

full_name = first_name + " " + last_name
print(full_name)
```

Do not concatenate a string and an integer directly:

```python
age = 20
# print("Age: " + age)  # TypeError
```

Convert the number or use an f-string.

### 5.2 f-strings

f-strings are the recommended everyday way to insert values into strings:

```python
name = "Ana"
age = 20

message = f"My name is {name} and I am {age}."
print(message)
```

Expressions can appear inside braces:

```python
price = 100
quantity = 3

print(f"Total: {price * quantity}")
```

Format a number:

```python
price = 19.999
print(f"Price: {price:.2f}")
```

### 5.3 Useful string methods

```python
text = "  learn python  "

print(text.upper())
print(text.lower())
print(text.title())
print(text.strip())
print(text.replace("python", "programming"))
```

Other useful methods:

```python
message = "Python is powerful"

print(message.startswith("Python"))
print(message.endswith("powerful"))
print(message.find("powerful"))
print(message.count("o"))
```

Strings are immutable. A string method returns a new string rather than modifying the original string.

### 5.4 Splitting and joining

```python
csv_line = "Ana,Bruno,Carla"

names = csv_line.split(",")
print(names)
```

Join a list of strings:

```python
names = ["Ana", "Bruno", "Carla"]

result = ", ".join(names)
print(result)
```

### 5.5 String indexing and slicing

```python
language = "Python"

print(language[0])   # P
print(language[1])   # y
print(language[-1])  # n
```

Slicing:

```python
print(language[0:3])  # Pyt
print(language[:2])   # Py
print(language[2:])   # thon
print(language[::-1]) # nohtyP
```

The ending index is excluded.

---

## 6. Getting input

Use `input()` to read text from the terminal:

```python
name = input("What is your name? ")

print(f"Hello, {name}!")
```

`input()` returns a string.

```python
age = input("Enter your age: ")
print(type(age))
```

Convert it when a numeric value is needed:

```python
age = int(input("Enter your age: "))

print(f"Next year you will be {age + 1}.")
```

Input can be invalid. Later, use exception handling to prevent a program from crashing when conversion fails.

---

## Stage 1 - Exercises

Complete these before moving on.

1. Create a program that prints `Hello, World!`.
2. Print your name, age, and favourite programming language.
3. Create one variable for each basic type: `str`, `int`, `float`, `bool`, and `None`.
4. Print each variable and its type.
5. Ask the user for two numbers and print their sum.
6. Ask for a user's name and age, then print a formatted introduction.
7. Ask for a sentence and print it in uppercase, lowercase, and title case.
8. Create a program that converts a temperature value from a string to a float and displays it.

### Mini-project: Personal introduction

Build a terminal program that asks for:

- Name.
- Age.
- Favourite programming language.
- Years of programming experience.

Display a formatted profile using f-strings.

---

# Stage 2 - Operators and Decisions

## 7. Arithmetic operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition | `10 + 3` | `13` |
| `-` | Subtraction | `10 - 3` | `7` |
| `*` | Multiplication | `10 * 3` | `30` |
| `/` | Division | `10 / 2` | `5.0` |
| `//` | Floor division | `10 // 3` | `3` |
| `%` | Remainder | `10 % 3` | `1` |
| `**` | Exponentiation | `2 ** 3` | `8` |

```python
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)
```

`/` returns a float, even when the division is exact.

## 8. Assignment operators

```python
count = 10

count += 5
print(count)

count -= 2
count *= 3
count /= 2
```

Other forms include `//=`, `%=`, and `**=`.

## 9. Comparison operators

```python
age = 18

print(age == 18)
print(age != 18)
print(age > 16)
print(age < 21)
print(age >= 18)
print(age <= 17)
```

Comparison expressions return booleans.

Python also supports chained comparisons:

```python
age = 20

if 18 <= age <= 65:
    print("Age is in the expected range")
```

## 10. Logical operators

Python uses:

- `and`
- `or`
- `not`

```python
age = 20
has_id = True

if age >= 18 and has_id:
    print("Access allowed")
```

```python
is_admin = False
is_owner = True

if is_admin or is_owner:
    print("Can manage this resource")
```

```python
is_banned = False

if not is_banned:
    print("User is not banned")
```

Logical operators short-circuit: Python does not evaluate the right-hand side when the left-hand side already determines the result.

## 11. Conditions

### 11.1 `if`

```python
age = 20

if age >= 18:
    print("Adult")
```

### 11.2 `if` and `else`

```python
age = 16

if age >= 18:
    print("Adult")
else:
    print("Under 18")
```

### 11.3 `elif`

```python
score = 75

if score >= 90:
    print("Excellent")
elif score >= 70:
    print("Good")
elif score >= 50:
    print("Passed")
else:
    print("Failed")
```

### 11.4 Nested conditions

```python
username = "admin"
password_correct = True

if username == "admin":
    if password_correct:
        print("Login successful")
    else:
        print("Incorrect password")
else:
    print("Unknown user")
```

Avoid unnecessary nesting. Sometimes combining conditions makes the logic easier to understand.

### 11.5 Truth-value testing

```python
items = []

if items:
    print("There are items")
else:
    print("The list is empty")
```

An empty list, empty dictionary, empty set, empty string, `None`, and numeric zero are false in conditions.

### 11.6 `match`

Python 3.10 and later support structural pattern matching:

```python
status = 404

match status:
    case 200:
        print("OK")
    case 404:
        print("Not found")
    case 500:
        print("Server error")
    case _:
        print("Unknown status")
```

`_` is a catch-all pattern in this example.

Use `match` when it makes the cases clearer. Ordinary `if` statements are still appropriate for many decisions.

---

# Stage 3 - Loops

## 12. The `while` loop

A `while` loop repeats as long as its condition is true:

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

Make sure the condition eventually becomes false, or you may create an infinite loop.

## 13. The `for` loop

A Python `for` loop iterates over an iterable:

```python
languages = ["Python", "JavaScript", "Go"]

for language in languages:
    print(language)
```

### 13.1 `range()`

```python
for number in range(5):
    print(number)
```

This produces 0 through 4. The stop value is excluded.

```python
for number in range(1, 6):
    print(number)
```

With a step:

```python
for number in range(0, 11, 2):
    print(number)
```

### 13.2 `break`

Exit a loop:

```python
for number in range(10):
    if number == 5:
        break

    print(number)
```

### 13.3 `continue`

Skip the current iteration:

```python
for number in range(5):
    if number == 2:
        continue

    print(number)
```

### 13.4 `enumerate()`

Get an index and value while iterating:

```python
languages = ["Python", "JavaScript", "Go"]

for index, language in enumerate(languages):
    print(index, language)
```

Start from 1:

```python
for index, language in enumerate(languages, start=1):
    print(index, language)
```

### 13.5 `zip()`

Iterate over multiple collections together:

```python
names = ["Ana", "Bruno", "Carla"]
roles = ["Developer", "Designer", "Tester"]

for name, role in zip(names, roles):
    print(f"{name}: {role}")
```

By default, `zip()` stops when the shortest iterable is exhausted.

### 13.6 Loop `else`

Python loops can have an `else` clause. It runs if the loop finishes normally, not if it exits with `break`.

```python
for number in range(3):
    print(number)
else:
    print("Loop completed without break")
```

This feature is useful in some search patterns, but do not use it if it makes the code confusing.

## Stage 3 - Exercises

1. Print numbers from 1 to 100.
2. Print only even numbers from 1 to 100.
3. Ask the user for a number and print its multiplication table.
4. Calculate the sum of numbers from 1 to `n`.
5. Build a simple number guessing game.
6. Given a list of names, print each name with its position.
7. Given two lists, combine their corresponding values using `zip()`.

### Mini-project: Terminal calculator

Create a calculator that:

- Asks for two numbers.
- Asks for an operation.
- Supports addition, subtraction, multiplication, and division.
- Displays the result.
- Prevents division by zero.
- Allows the user to perform another calculation.

---

# Stage 4 - Collections and Data Structures

## 14. Lists

Lists are ordered and mutable collections.

```python
languages = ["Python", "JavaScript", "TypeScript"]

print(languages)
print(languages[0])
print(languages[-1])
```

### 14.1 Modify a list

```python
languages[1] = "Go"
```

### 14.2 Add values

```python
languages.append("Rust")
languages.insert(1, "Java")
languages.extend(["C", "C++"])
```

- `append()` adds one value.
- `insert()` adds at an index.
- `extend()` adds values from another iterable.

### 14.3 Remove values

```python
languages.remove("Java")
last_value = languages.pop()
del languages[0]
```

- `remove(value)` removes the first matching value.
- `pop()` removes and returns an item.
- `del` removes an item or slice.

### 14.4 List length and membership

```python
print(len(languages))
print("Python" in languages)
```

### 14.5 Sorting

```python
numbers = [5, 2, 9, 1]

numbers.sort()
print(numbers)

numbers.sort(reverse=True)
print(numbers)
```

`sort()` changes the existing list. `sorted()` returns a new sorted list:

```python
numbers = [5, 2, 9, 1]

result = sorted(numbers)
print(result)
print(numbers)
```

### 14.6 Slicing

```python
numbers = [0, 1, 2, 3, 4, 5]

print(numbers[1:4])
print(numbers[:3])
print(numbers[3:])
print(numbers[::2])
print(numbers[::-1])
```

### 14.7 List comprehensions

A list comprehension creates a list from an iterable:

```python
numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]
print(squares)
```

With a condition:

```python
evens = [number for number in numbers if number % 2 == 0]
print(evens)
```

Use comprehensions for clear transformations. If the expression becomes complicated, use a normal loop.

## 15. Tuples

Tuples are ordered, immutable collections:

```python
coordinates = (10, 20)

print(coordinates[0])
print(coordinates[1])
```

You cannot replace an item:

```python
# coordinates[0] = 50  # TypeError
```

A one-item tuple needs a comma:

```python
single_item = ("Python",)
```

### 15.1 Tuple unpacking

```python
user = ("Ana", 25)

name, age = user

print(name)
print(age)
```

Tuples are useful for fixed groups of values, though a named structure may be clearer when the values have meaningful names.

## 16. Dictionaries

A dictionary stores key-value pairs:

```python
user = {
    "name": "Ana",
    "age": 25,
    "active": True
}

print(user["name"])
print(user["age"])
```

### 16.1 Access values

```python
print(user.get("email"))
print(user.get("email", "Not provided"))
```

Square-bracket access raises `KeyError` if the key does not exist. `get()` provides a default instead.

### 16.2 Add and update

```python
user["email"] = "ana@example.com"
user["age"] = 26
```

### 16.3 Remove values

```python
user.pop("active")
del user["email"]
```

### 16.4 Iterate

```python
for key in user:
    print(key)

for value in user.values():
    print(value)

for key, value in user.items():
    print(key, value)
```

### 16.5 Dictionary comprehensions

```python
numbers = [1, 2, 3, 4]

squares = {number: number ** 2 for number in numbers}
print(squares)
```

Dictionaries preserve insertion order in modern Python.

## 17. Sets

Sets store unique elements:

```python
languages = {"Python", "JavaScript", "Python"}

print(languages)
```

The duplicate is removed.

```python
languages.add("Go")
languages.discard("Java")
```

An empty set is created with `set()`:

```python
empty_set = set()
empty_dictionary = {}
```

### 17.1 Set operations

```python
frontend = {"JavaScript", "TypeScript", "HTML"}
backend = {"Python", "JavaScript", "Go"}

print(frontend | backend)  # Union
print(frontend & backend)  # Intersection
print(frontend - backend)  # Difference
```

Sets are useful for removing duplicates and checking membership efficiently.

## 18. References and copying

Lists and dictionaries are mutable objects. Assigning one variable to another does not copy the collection:

```python
first = [1, 2, 3]
second = first

second.append(4)

print(first)
print(second)
```

Both names refer to the same list.

Make a shallow copy:

```python
first = [1, 2, 3]
second = first.copy()

second.append(4)

print(first)
print(second)
```

For nested collections, a shallow copy still shares nested objects. Use `copy.deepcopy()` when a recursive copy is genuinely needed:

```python
import copy

original = [{"name": "Ana"}]
duplicate = copy.deepcopy(original)
```

## Stage 4 - Exercises

1. Create a list of five programming languages.
2. Add and remove items from the list.
3. Print the first and last elements.
4. Create a new list containing the squares of numbers from 1 to 10.
5. Create a dictionary representing a user.
6. Add an email field and update the user's age.
7. Count how many times each word appears in a sentence using a dictionary.
8. Use sets to find common values between two collections.
9. Demonstrate the difference between assigning a list and copying it.

### Mini-project: Contact book

Build a terminal contact book with features to:

- Add a contact.
- List contacts.
- Search by name.
- Update a contact.
- Delete a contact.

Store contacts in a list of dictionaries first. Later, improve the project by saving the data to a JSON file.

---

# Stage 5 - Functions

## 19. Define and call functions

Use `def`:

```python
def greet():
    print("Hello!")

greet()
```

A function is reusable code that performs a task.

## 20. Parameters and return values

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Ana")
```

Return a value:

```python
def add(a, b):
    return a + b

result = add(10, 5)
print(result)
```

A function that reaches its end without returning a value returns `None`.

## 21. Default parameters

```python
def greet(name="Developer"):
    print(f"Hello, {name}!")

greet()
greet("Ana")
```

Avoid mutable default values such as `items=[]`. The same object may be reused across calls.

Prefer:

```python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

## 22. Positional and keyword arguments

```python
def create_user(name, age, active=True):
    return {
        "name": name,
        "age": age,
        "active": active
    }

user = create_user("Ana", 25, active=False)
```

Keyword arguments make calls more descriptive.

## 23. `*args` and `**kwargs`

`*args` collects extra positional arguments into a tuple:

```python
def total(*numbers):
    return sum(numbers)

print(total(1, 2, 3, 4))
```

`**kwargs` collects extra keyword arguments into a dictionary:

```python
def show_details(**details):
    for key, value in details.items():
        print(key, value)

show_details(name="Ana", age=25, active=True)
```

## 24. Scope

A variable created inside a function is normally local:

```python
name = "Global"

def greet():
    name = "Local"
    print(name)

greet()
print(name)
```

Python resolves names using the LEGB rule:

1. Local.
2. Enclosing.
3. Global.
4. Built-in.

Avoid using `global` as a substitute for good function design. Passing values into functions and returning results is usually clearer.

## 25. Lambda functions

A lambda is a small anonymous function with one expression:

```python
double = lambda number: number * 2

print(double(5))
```

For normal functions, prefer `def`. Lambdas are most useful for short operations passed to another function.

## 26. `map()`, `filter()`, and `sorted()`

```python
numbers = [1, 2, 3, 4, 5]

doubled = list(map(lambda n: n * 2, numbers))
evens = list(filter(lambda n: n % 2 == 0, numbers))
ordered = sorted(numbers, reverse=True)
```

Often, comprehensions are more readable:

```python
doubled = [n * 2 for n in numbers]
evens = [n for n in numbers if n % 2 == 0]
```

## 27. Recursion

A recursive function calls itself:

```python
def factorial(number):
    if number < 0:
        raise ValueError("Number must not be negative")

    if number == 0:
        return 1

    return number * factorial(number - 1)

print(factorial(5))
```

A recursive function needs a base case to stop recursion. Python has a recursion limit, so recursion is not always the best solution for large inputs.

## 28. Docstrings

```python
def calculate_total(price, quantity):
    """Return the total price for the requested quantity."""
    return price * quantity
```

Docstrings document the purpose and usage of functions, classes, and modules.

## 29. Type hints

Type hints describe expected types:

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

A function may return an optional value:

```python
def find_user(user_id: int) -> dict | None:
    if user_id == 1:
        return {"id": 1, "name": "Ana"}

    return None
```

Type hints are not automatically enforced at runtime. Static analysis tools such as mypy and Pyright can check many type-related mistakes.

## Stage 5 - Exercises

1. Write a function that calculates the area of a rectangle.
2. Write a function that checks whether a number is even.
3. Write a function that receives a list and returns its largest value.
4. Write a function with a default parameter.
5. Write a function that accepts any number of numeric arguments.
6. Write a recursive factorial function.
7. Add type hints and docstrings to your functions.

---

# Stage 6 - Modules, Packages, and Project Structure

## 30. Modules

A module is a Python file that can be imported by another file.

```text
project/
├── main.py
└── math_utils.py
```

`math_utils.py`:

```python
def add(a, b):
    return a + b
```

`main.py`:

```python
from math_utils import add

print(add(10, 5))
```

Run:

```bash
python main.py
```

## 31. Import styles

```python
import math

print(math.sqrt(25))
```

Import a specific name:

```python
from math import sqrt

print(sqrt(25))
```

Use an alias:

```python
import datetime as dt

print(dt.date.today())
```

Avoid wildcard imports in application code:

```python
# Avoid:
# from math import *
```

## 32. Packages

A package groups modules in a directory:

```text
shop/
├── __init__.py
├── products.py
└── orders.py
```

Import:

```python
from shop.products import get_product
```

`__init__.py` is commonly used to mark a regular package and can also define package-level behaviour.

## 33. The `if __name__ == "__main__"` pattern

A Python file can be run directly or imported by another file.

```python
def main():
    print("Application started")


if __name__ == "__main__":
    main()
```

The condition is true when the file is executed as the program's entry point. It is generally false when the file is imported as a module.

This pattern keeps reusable code separate from code that should run when the file is executed directly.

## 34. Virtual environments

A virtual environment isolates a project's installed packages.

Create one:

```bash
python -m venv .venv
```

Activate on Linux/macOS:

```bash
source .venv/bin/activate
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Deactivate:

```bash
deactivate
```

Add `.venv/` to `.gitignore`.

## 35. pip

Install a package:

```bash
python -m pip install requests
```

Uninstall:

```bash
python -m pip uninstall requests
```

List installed packages:

```bash
python -m pip list
```

Export installed packages:

```bash
python -m pip freeze > requirements.txt
```

Install from the file:

```bash
python -m pip install -r requirements.txt
```

Use `python -m pip` so pip runs under the Python interpreter you intend to use.

## 36. `pyproject.toml`

Modern Python projects commonly use `pyproject.toml` for project metadata and tool configuration.

You may encounter tools such as:

- `uv`
- Poetry
- Hatch
- PDM
- setuptools

These tools provide different project and dependency workflows. Learn virtual environments, packages, and dependency concepts before choosing one.

## 37. Useful standard-library modules

Python includes a substantial standard library:

```python
import math
import random
import json
import os
import statistics
from pathlib import Path
from datetime import datetime
```

Examples:

```python
import math

print(math.sqrt(81))
print(math.pi)
```

```python
import random

print(random.randint(1, 10))
```

```python
from datetime import datetime

print(datetime.now())
```

---

# Stage 7 - Files and Data

## 38. Reading and writing text files

Use `open()` to work with files. Prefer a `with` statement because it closes the file automatically.

Write:

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Learning Python\n")
    file.write("Working with files\n")
```

Read:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

Read line by line:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.rstrip())
```

Common modes:

| Mode | Meaning |
|---|---|
| `"r"` | Read |
| `"w"` | Write, replacing existing content |
| `"a"` | Append |
| `"x"` | Create, failing if the file exists |
| `"b"` | Binary mode modifier |
| `"+"` | Reading and writing modifier |

## 39. Working with paths

Use `pathlib` for filesystem paths:

```python
from pathlib import Path

path = Path("data") / "users.txt"

print(path)
print(path.exists())
print(path.name)
print(path.suffix)
```

Create directories:

```python
Path("data/logs").mkdir(parents=True, exist_ok=True)
```

Read and write text:

```python
path = Path("data/message.txt")

path.write_text("Hello from pathlib", encoding="utf-8")

content = path.read_text(encoding="utf-8")
print(content)
```

`pathlib` is generally clearer and more portable than manually concatenating path strings.

## 40. JSON

JSON is widely used to exchange structured data.

```python
import json

user = {
    "name": "Ana",
    "age": 25,
    "active": True
}

json_text = json.dumps(user, indent=4)
print(json_text)
```

Convert JSON text into Python values:

```python
data = json.loads(json_text)
print(data["name"])
```

Save JSON to a file:

```python
with open("user.json", "w", encoding="utf-8") as file:
    json.dump(user, file, indent=4)
```

Read JSON from a file:

```python
with open("user.json", "r", encoding="utf-8") as file:
    user_data = json.load(file)
```

JSON values map to Python dictionaries, lists, strings, numbers, booleans, and `None`.

## 41. CSV

Use the built-in `csv` module:

```python
import csv

users = [
    ["name", "age"],
    ["Ana", 25],
    ["Bruno", 28]
]

with open("users.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(users)
```

Read:

```python
with open("users.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

For more complex data workflows, you may later use pandas.

## 42. Dates and times

```python
from datetime import date, datetime, timedelta

today = date.today()
now = datetime.now()

tomorrow = today + timedelta(days=1)

print(today)
print(now)
print(tomorrow)
```

Format a date:

```python
now = datetime.now()

print(now.strftime("%Y-%m-%d %H:%M:%S"))
```

Parse a date:

```python
date_text = "2026-12-29"
parsed = datetime.strptime(date_text, "%Y-%m-%d")

print(parsed)
```

For real applications involving multiple time zones, learn timezone-aware datetimes and UTC handling.

---

# Stage 8 - Exceptions, Debugging, and Logging

## 43. What is an exception?

An exception is an event that interrupts the normal flow of a program.

Example:

```python
number = int("hello")
```

This raises `ValueError`.

## 44. `try` and `except`

Handle errors:

```python
try:
    age = int(input("Enter your age: "))
    print(age)
except ValueError:
    print("Please enter a valid integer.")
```

### 44.1 Multiple exception types

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
except ValueError:
    print("That was not an integer.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
```

Catch specific exceptions whenever possible. Avoid catching every exception without a reason.

### 44.2 `else` and `finally`

```python
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Invalid number")
else:
    print(f"You entered {number}")
finally:
    print("Finished")
```

- `else` runs when the `try` block completes without an exception.
- `finally` runs whether an exception occurred or not, subject to process termination.

## 45. Raise an exception

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")

    if amount > balance:
        raise ValueError("Insufficient funds")

    return balance - amount
```

Use `raise` to signal invalid operations.

## 46. Custom exceptions

```python
class InsufficientFundsError(Exception):
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError("Not enough balance")

    return balance - amount
```

Custom exception classes help communicate application-specific failures.

## 47. Debugging

Debugging means finding and fixing problems in a program.

Useful techniques:

- Read the full traceback.
- Identify the file and line where the error occurred.
- Inspect variable values.
- Reproduce the issue with a small example.
- Use your editor's debugger and breakpoints.
- Write tests for bugs you have fixed.

A traceback is not just noise. It is a structured explanation of where an error occurred and how execution reached it.

## 48. Logging

Use the `logging` module instead of relying on `print()` for application diagnostics:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logging.debug("Detailed diagnostic information")
logging.info("Application started")
logging.warning("Unexpected situation")
logging.error("Operation failed")
```

Levels include `DEBUG`, `INFO`, `WARNING`, `ERROR`, and `CRITICAL`.

For larger applications, configure logging centrally rather than calling `basicConfig()` in every module.

---

# Stage 9 - Object-Oriented Programming

## 49. Classes and objects

A class defines a type. An object is an instance of a class.

```python
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def introduce(self):
        return f"I am {self.name}"


user = User("Ana", "ana@example.com")

print(user.name)
print(user.introduce())
```

### 49.1 `self`

`self` refers to the current instance. It is explicitly written as the first parameter of ordinary instance methods.

### 49.2 `__init__`

`__init__` initializes a newly created instance. It is commonly called the constructor in everyday explanations, although object creation itself involves `__new__`.

## 50. Class and instance attributes

```python
class User:
    account_type = "standard"

    def __init__(self, name):
        self.name = name
```

`account_type` is a class attribute. `name` is an instance attribute.

Be careful with mutable class attributes: they are shared by instances unless shadowed.

## 51. Inheritance

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"


class Dog(Animal):
    def speak(self):
        return "Woof!"


dog = Dog("Rex")

print(dog.name)
print(dog.speak())
```

Use `super()` to call a method from the parent class:

```python
class Employee:
    def __init__(self, name):
        self.name = name


class Developer(Employee):
    def __init__(self, name, language):
        super().__init__(name)
        self.language = language
```

## 52. Composition

Composition means building an object from other objects:

```python
class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        self.engine.start()
        print("Car started")
```

Composition is often more flexible than deep inheritance hierarchies.

## 53. Properties

Properties allow attribute-style access with controlled behaviour:

```python
class User:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")

        self._name = value
```

Usage:

```python
user = User("Ana")
print(user.name)

user.name = "Bruno"
```

## 54. Class methods and static methods

```python
class User:
    count = 0

    def __init__(self, name):
        self.name = name
        User.count += 1

    @classmethod
    def total_users(cls):
        return cls.count

    @staticmethod
    def is_valid_name(name):
        return bool(name.strip())
```

- Instance methods receive `self`.
- Class methods receive `cls`.
- Static methods receive neither automatically.

## 55. Dataclasses

Dataclasses reduce boilerplate for classes that mainly store data:

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int
    active: bool = True


user = User("Ana", 25)
print(user)
```

Dataclasses can generate methods such as `__init__` and `__repr__`. They do not automatically validate every runtime value against type annotations.

---

# Stage 10 - Python's Data Model and Advanced Features

## 56. Iterables and iterators

An iterable is an object you can iterate over, such as a list, tuple, string, or dictionary.

An iterator produces values one at a time.

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

Calling `next()` after exhaustion raises `StopIteration`.

Python's `for` loop handles the iterator protocol automatically.

## 57. Generators

Generators produce values lazily, rather than creating an entire result immediately.

```python
def count_up_to(limit):
    number = 1

    while number <= limit:
        yield number
        number += 1


for value in count_up_to(5):
    print(value)
```

`yield` pauses the function and preserves its state for the next iteration.

Generators are useful for processing large sequences and streams.

Generator expression:

```python
squares = (number ** 2 for number in range(1, 6))

for square in squares:
    print(square)
```

## 58. Decorators

A decorator wraps or modifies a function's behaviour.

```python
def announce(func):
    def wrapper():
        print("Starting function")
        func()
        print("Function finished")

    return wrapper


@announce
def greet():
    print("Hello")


greet()
```

The `@announce` syntax applies the decorator to the function.

A more general decorator should preserve metadata and accept arbitrary arguments:

```python
from functools import wraps

def announce(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting function")
        result = func(*args, **kwargs)
        print("Function finished")
        return result

    return wrapper
```

Decorators are used in frameworks, logging, caching, authentication checks, and other cross-cutting behaviours.

## 59. Context managers

Context managers manage setup and cleanup around a block of code.

The `with` statement is commonly used for files:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

The file is closed when the block exits.

You can create a context manager with a class implementing `__enter__` and `__exit__`, or with `contextlib`.

## 60. Descriptors

Descriptors customize attribute access. A descriptor defines one or more of:

- `__get__`
- `__set__`
- `__delete__`

Properties are built on the descriptor protocol.

Descriptors are useful in frameworks and advanced object models. Learn classes, properties, and methods well before using them directly.

## 61. Metaclasses

A metaclass controls how classes themselves are created. The default metaclass is `type`.

Metaclasses are an advanced feature used by some frameworks and libraries. Most application developers rarely need to write one.

Understand normal classes, inheritance, decorators, and descriptors before studying metaclasses.

---

# Stage 11 - Modern Python and Type System

## 62. Type annotations

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity
```

For collections:

```python
names: list[str] = ["Ana", "Bruno"]
scores: dict[str, int] = {"Ana": 90}
```

For optional values:

```python
def find_name(user_id: int) -> str | None:
    if user_id == 1:
        return "Ana"

    return None
```

## 63. `TypedDict`

Use `TypedDict` to describe dictionary-shaped data:

```python
from typing import TypedDict

class UserData(TypedDict):
    name: str
    age: int


user: UserData = {
    "name": "Ana",
    "age": 25
}
```

This provides static typing information. It does not validate untrusted data at runtime.

## 64. Protocols

Protocols describe behaviour that an object supports:

```python
from typing import Protocol

class Drawable(Protocol):
    def draw(self) -> None:
        ...


def render(item: Drawable) -> None:
    item.draw()
```

This supports structural typing: a type can satisfy a protocol by implementing the required behaviour.

## 65. Generics

Generics allow reusable code to work with multiple types while retaining type information.

```python
from typing import TypeVar

T = TypeVar("T")

def first_item(items: list[T]) -> T:
    return items[0]
```

Modern Python also supports generic syntax directly in supported versions. Learn the version-specific syntax from the official typing documentation.

## 66. Structural pattern matching

Pattern matching can inspect structures, not just literal values:

```python
def describe_user(user):
    match user:
        case {"name": name, "age": age}:
            return f"{name} is {age}"

        case _:
            return "Unknown user"


print(describe_user({"name": "Ana", "age": 25}))
```

Use it when matching structured data makes the code clearer.

---

# Stage 12 - Concurrency and Asynchronous Programming

## 67. What is concurrency?

Concurrency means making progress on multiple tasks during overlapping periods.

Different problems benefit from different approaches:

- **Threads:** useful for many blocking I/O tasks.
- **Processes:** useful for CPU-heavy work that can be parallelized.
- **Asyncio:** useful for many cooperative I/O tasks.

Concurrency is not automatically faster. Choose based on the workload.

## 68. Threading

```python
import threading
import time

def task(name):
    print(f"{name} started")
    time.sleep(1)
    print(f"{name} finished")


thread = threading.Thread(target=task, args=("Task A",))
thread.start()
thread.join()
```

`join()` waits for the thread to finish.

## 69. Multiprocessing

Processes have separate memory spaces and can execute CPU-bound work in parallel.

```python
from multiprocessing import Process

def task():
    print("Running in another process")


if __name__ == "__main__":
    process = Process(target=task)
    process.start()
    process.join()
```

The `if __name__ == "__main__"` guard is particularly important for portable multiprocessing programs.

## 70. Asyncio

`asyncio` supports asynchronous I/O using coroutines.

```python
import asyncio

async def greet():
    print("Hello")
    await asyncio.sleep(1)
    print("Finished")


asyncio.run(greet())
```

`async def` defines a coroutine function. `await` suspends the coroutine while waiting for an awaitable result.

## 71. Run tasks concurrently

```python
import asyncio

async def task(name, delay):
    print(f"{name} started")
    await asyncio.sleep(delay)
    print(f"{name} finished")


async def main():
    await asyncio.gather(
        task("A", 2),
        task("B", 1)
    )


asyncio.run(main())
```

This is useful when tasks spend time waiting for I/O.

Do not use `asyncio.sleep()` as a replacement for blocking work in real applications. Use asynchronous libraries for the operations that need to be non-blocking.

---

# Stage 13 - HTTP and Backend Development

## 72. HTTP fundamentals

Before building APIs, understand:

- Request and response.
- HTTP methods: GET, POST, PUT, PATCH, DELETE.
- Status codes.
- Headers.
- Query parameters.
- Request bodies.
- JSON.
- Authentication and authorization.
- CORS.
- Cookies and sessions.

A backend API receives requests, performs application logic, and returns responses.

## 73. Make HTTP requests

Install Requests:

```bash
python -m pip install requests
```

Example:

```python
import requests

response = requests.get("https://httpbin.org/get", timeout=10)

print(response.status_code)
print(response.json())
```

Use timeouts. Network operations can otherwise wait longer than expected.

## 74. Build an API with FastAPI

Install:

```bash
python -m pip install fastapi uvicorn
```

Create `main.py`:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello, Python API"}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "id": user_id,
        "name": "Ana"
    }
```

Run the development server:

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

Interactive API documentation is normally available at:

```text
http://127.0.0.1:8000/docs
```

### 74.1 Request validation

FastAPI uses type annotations and Pydantic models for request validation.

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class UserCreate(BaseModel):
    name: str
    email: str
    age: int


@app.post("/users")
def create_user(user: UserCreate):
    return {
        "message": "User received",
        "user": user
    }
```

### 74.2 Organize a backend

A larger application should separate responsibilities.

Example:

```text
app/
├── main.py
├── api/
│   └── routes/
│       └── users.py
├── schemas/
│   └── user.py
├── services/
│   └── user_service.py
├── repositories/
│   └── user_repository.py
├── models/
│   └── user.py
└── core/
    └── config.py
```

The exact structure depends on the application. Avoid creating layers that add no value, but keep HTTP handling, business rules, and data access understandable.

---

# Stage 14 - Databases

## 75. Database fundamentals

Learn these concepts before choosing a Python database library:

- Tables, rows, and columns.
- Primary and foreign keys.
- Relationships.
- Constraints.
- Indexes.
- Joins.
- Transactions.
- Normalization.
- SQL injection prevention.
- Connection management.

## 76. SQLite

SQLite is included with Python and is useful for learning and small local applications.

```python
import sqlite3

connection = sqlite3.connect("app.db")

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    )
""")

cursor.execute(
    "INSERT INTO users (name) VALUES (?)",
    ("Ana",)
)

connection.commit()

cursor.execute("SELECT id, name FROM users")

for row in cursor.fetchall():
    print(row)

connection.close()
```

Use parameterized queries. Never build SQL by inserting untrusted input into query strings.

## 77. MySQL and PostgreSQL

For production applications, you may connect to MySQL or PostgreSQL using a database driver.

Learn the driver's:

- Connection API.
- Cursor or query execution interface.
- Parameter binding.
- Transaction handling.
- Connection pooling support.
- Error handling.

The exact API depends on the selected driver.

## 78. SQLAlchemy

SQLAlchemy provides SQL toolkit and ORM functionality.

Install:

```bash
python -m pip install sqlalchemy
```

A minimal model example:

```python
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
```

This is only a model definition. A real application also needs an engine, session management, migrations, configuration, and error handling.

Learn SQL itself. An ORM does not remove the need to understand queries and database behaviour.

---

# Stage 15 - Testing and Code Quality

## 79. Why testing matters

Tests check that code behaves as expected. They help prevent regressions when you change an application.

## 80. pytest

Install:

```bash
python -m pip install pytest
```

Create `calculator.py`:

```python
def add(a, b):
    return a + b
```

Create `test_calculator.py`:

```python
from calculator import add


def test_add():
    assert add(2, 3) == 5
```

Run:

```bash
pytest
```

### 80.1 Test more cases

```python
import pytest

from calculator import add


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (1, 2, 3),
        (-1, 1, 0),
        (0, 0, 0),
    ]
)
def test_add(a, b, expected):
    assert add(a, b) == expected
```

### 80.2 Test exceptions

```python
import pytest


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
```

## 81. Code quality tools

Common tools include:

- Ruff - linting and formatting.
- Black - code formatting.
- mypy - static type checking.
- Pyright - static type checking.
- pytest - testing.
- coverage.py - measuring test coverage.

Choose a consistent toolchain for each project. Do not add tools just to make the configuration look sophisticated.

## 82. Python style

Follow PEP 8, Python's widely used style guide:

<https://peps.python.org/pep-0008/>

Useful habits:

- Use meaningful names.
- Keep functions focused.
- Prefer readable code over clever code.
- Keep imports organized.
- Use four spaces for indentation.
- Add type hints where they improve clarity.
- Handle errors deliberately.
- Avoid unnecessary global state.
- Write tests for important behaviour.

---

# Stage 16 - Security and Production Practices

## 83. Secure coding fundamentals

Learn to:

- Validate untrusted input.
- Use parameterized database queries.
- Store passwords with a suitable password-hashing algorithm.
- Keep secrets out of source control.
- Apply authentication and authorization correctly.
- Restrict file access.
- Set network timeouts.
- Avoid unsafe deserialization.
- Keep dependencies updated.
- Return safe error messages to clients.
- Log useful information without exposing secrets.

## 84. Environment variables

Configuration and secrets should not be hardcoded.

Python can read environment variables:

```python
import os

database_url = os.getenv("DATABASE_URL")

if database_url is None:
    raise RuntimeError("DATABASE_URL is not configured")
```

A `.env` file is commonly used in local development with an appropriate library. Do not commit real secrets.

## 85. Production configuration

A production application should consider:

- Environment-specific configuration.
- Structured logging.
- Health checks.
- Database migrations.
- Secure secret management.
- Dependency pinning and updates.
- Process management.
- Reverse proxies and TLS.
- Backups and recovery.
- Monitoring and alerting.
- Resource limits.

## 86. Docker

A basic Python Dockerfile:

```dockerfile
FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]
```

Choose a Python image version supported by your application and dependencies. Production Dockerfiles should also consider non-root users, build caching, health checks, and dependency security.

---

# Stage 17 - Practical Projects

Build these in order. Each project should use the concepts from earlier stages.

## Project 1: Personal introduction CLI

**Concepts:** output, variables, strings, input, conversion.

Requirements:

- Ask for the user's details.
- Validate basic input.
- Print a formatted profile.

## Project 2: Calculator

**Concepts:** functions, conditions, loops, exceptions.

Requirements:

- Support basic arithmetic.
- Handle division by zero.
- Allow repeated calculations.
- Separate operations into functions.

## Project 3: Contact manager

**Concepts:** lists, dictionaries, functions, JSON, files.

Requirements:

- Add, list, search, update, and delete contacts.
- Save contacts to JSON.
- Load contacts when the program starts.
- Handle missing or invalid files.

## Project 4: File organizer

**Concepts:** `pathlib`, files, loops, exceptions.

Requirements:

- Scan a directory.
- Group files by extension.
- Move files into appropriate directories.
- Avoid overwriting existing files.
- Provide a preview mode before moving files.

## Project 5: REST API

**Concepts:** FastAPI, HTTP, validation, schemas, testing.

Requirements:

- Create CRUD endpoints for a resource.
- Validate request bodies.
- Return suitable HTTP status codes.
- Add automated tests.
- Organize routes and business logic.

## Project 6: Database-backed application

**Concepts:** SQL, SQLAlchemy, migrations, authentication, configuration.

Requirements:

- Store users and application records.
- Use proper relationships and constraints.
- Use parameterized database access.
- Add authentication and authorization.
- Write tests for important operations.

## Project 7: Async API client

**Concepts:** `asyncio`, asynchronous HTTP, error handling.

Requirements:

- Request data from multiple endpoints.
- Run independent requests concurrently.
- Handle timeouts and failures.
- Process and summarize the results.

---

# Recommended learning order

Do not jump directly to FastAPI or AI libraries. Build a foundation first.

### Beginner

- [ ] Stage 1 - Fundamentals
- [ ] Stage 2 - Operators and decisions
- [ ] Stage 3 - Loops
- [ ] Stage 4 - Collections
- [ ] Stage 5 - Functions

At this point, build the calculator and contact manager.

### Intermediate

- [ ] Stage 6 - Modules and packages
- [ ] Stage 7 - Files and data
- [ ] Stage 8 - Exceptions and debugging
- [ ] Stage 9 - Object-oriented programming
- [ ] Stage 10 - Iterators, generators, decorators
- [ ] Stage 11 - Type system

At this point, build the file organizer and a more structured CLI application.

### Advanced and professional

- [ ] Stage 12 - Concurrency
- [ ] Stage 13 - HTTP and backend development
- [ ] Stage 14 - Databases
- [ ] Stage 15 - Testing and quality
- [ ] Stage 16 - Security and production

At this point, build and deploy a database-backed API.

---

# Quick reference

## Common Python syntax

```python
# Output
print("Hello")

# Variables
name = "Ana"
age = 20

# Conditions
if age >= 18:
    print("Adult")
else:
    print("Minor")

# For loop
for number in range(5):
    print(number)

# While loop
count = 0
while count < 3:
    print(count)
    count += 1

# Function
def add(a, b):
    return a + b

# List
items = [1, 2, 3]

# Dictionary
user = {"name": "Ana"}

# Set
unique_numbers = {1, 2, 3}

# Exception handling
try:
    number = int("10")
except ValueError:
    print("Invalid number")

# Import
import math

# File
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

## Official documentation

Use official documentation as your primary reference:

- Python tutorial: <https://docs.python.org/3/tutorial/>
- Python standard library: <https://docs.python.org/3/library/>
- Built-in functions: <https://docs.python.org/3/library/functions.html>
- Python language reference: <https://docs.python.org/3/reference/>
- Python packaging: <https://packaging.python.org/>
- PEP 8: <https://peps.python.org/pep-0008/>
- FastAPI: <https://fastapi.tiangolo.com/>
- pytest: <https://docs.pytest.org/>
- SQLAlchemy: <https://docs.sqlalchemy.org/>

---

# Final advice

Learn the language before depending on frameworks.

Understand variables, collections, functions, modules, exceptions, classes, and Python's object model. Practise with small programs. Then learn APIs, databases, testing, security, and deployment.

The objective is not to write the shortest Python code. It is to write code that is correct, readable, maintainable, and appropriate for the problem.
