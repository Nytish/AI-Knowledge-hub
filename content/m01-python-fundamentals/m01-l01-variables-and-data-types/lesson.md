---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M01-L01"
title: "Variables and data types"
module: "M01"
objectives:
  - "You will be able to create variables with clear names and explain that a variable is a name that refers to a value."
  - "You will be able to identify the type of a value (int, float, str, bool) with type() and predict the type of simple expressions."
  - "You will be able to convert values between types with int(), float() and str(), and fix the error caused by mixing text and numbers."
duration_minutes: 75
difficulty: beginner
prerequisites: []
outcomes: ["OUT-M01-01"]
context_example: {region: global, description: "A weather station's daily reading: city name (text), temperature in degrees Celsius (decimal number), number of rainy days this month (whole number) and whether it is raining now (true/false)."}
resources: ["RES-PYDOCS-TUTORIAL-INTRO", "RES-PY4E-BOOK-CH02"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Variables and data types

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m01-python-fundamentals/m01-l01-variables-and-data-types/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: none. Recommended first: M00-L01 (how programs run), if it is available.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python, like this one. It needs no account and runs entirely in your browser. The first time you press Run, it downloads the Python runtime (the program that runs Python in your browser; several megabytes), so it may be slow on a weak connection. It does not work in the offline copy of the course; there, use option 1 or 3.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python installed).

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

### How a notebook works
A notebook is a page made of *cells*. A *code cell* contains Python code. To run it, click inside it and press *Shift + Enter* (or the Run button next to it). The result appears in the *output area* directly below the cell. Run the cells in order, from top to bottom, because later cells use names created in earlier ones. If things get confusing, restart and run everything again from the top: in Colab use the *Runtime* menu; in Jupyter (free notebook software you install on your own computer) use the *Kernel* menu.

## Learning goals
By the end of this lesson:
1. You will be able to create variables with clear names and explain that a variable is a name that refers to a value.
2. You will be able to identify the type of a value (int, float, str, bool) with type() and predict the type of simple expressions.
3. You will be able to convert values between types with int(), float() and str(), and fix the error caused by mixing text and numbers.

## Why it matters
Imagine a small weather station. Every day it records four facts:

- the city: Nairobi
- the temperature: 24.5 degrees Celsius
- the number of rainy days this month: 3
- whether it is raining right now: yes

A person reads this list easily. A computer needs two things before it can work with it. First, each fact needs a *name*, so the program can find it again later. Second, the computer must know what *kind* of fact each one is. The city is text. The temperature is a decimal number. The rainy days are a whole number. "Raining now" is a yes/no answer.

Nearly every program you will write, including every machine-learning program, starts like this. It stores values under names and changes them step by step. If a value has the wrong kind, for example a number stored as text, the program stops with an error or gives a wrong answer. This lesson shows you how to avoid both.

## Intuition first
A **value** is a piece of data, such as `24.5` or `"Nairobi"`. A **variable** is a *name that refers to a value*.

Think of a variable as a **name tag** with an arrow that points to a value. The tag is not a box that holds the value inside it. The tag only points at the value.

When you write

```python
temperature = 24.5
```

read it as "**temperature now refers to 24.5**". The `=` sign is called *assignment*. It does not mean "is equal to", as it does in maths. It means: work out the value on the right, then attach the name on the left to it.

Later you can move the tag. If the station counts one more rainy day, `rainy_days = rainy_days + 1` takes the value the tag points to now (3), adds 1, and moves the tag to the new value (4). The old value is not changed. The tag simply points somewhere else. (Numbers and text can never be changed, only replaced. In M01-L03 you will meet values that *can* be changed, and then the tag picture really helps.)

Every value also has a **type**. The type says what kind of value it is and what you can do with it. In this lesson you meet four types:

| Type | Kind of value | Weather example |
|---|---|---|
| `str` (string) | text, written inside quotes | `"Nairobi"` |
| `float` | a number with a decimal point | `24.5` |
| `int` (integer) | a whole number | `3` |
| `bool` (Boolean) | `True` or `False` | `True` |

![Four name tags (city, temperature, rainy_days, is_raining), each with an arrow to one value: "Nairobi" (str), 24.5 (float), 4 (int, previously 3) and True (bool).](name-tags.svg)

**Text description of the diagram.** On the left are four name tags: `city`, `temperature`, `rainy_days` and `is_raining`. An arrow goes from each tag to one value on the right. `city` points to the text `"Nairobi"`, of type `str`. `temperature` points to `24.5`, of type `float`. `rainy_days` points to `4`, of type `int`. A dashed arrow labelled "before" shows that `rainy_days` used to point to `3`; after the assignment `rainy_days = rainy_days + 1`, the solid arrow labelled "now" points to `4`. `is_raining` points to `True`, of type `bool`. The names do not contain the values; they refer to them.

Why a name tag and not a box? Later (lesson M01-L03) you will see that two names can point at the *same* value. With tags that is easy to picture: two tags pointing at one value. With boxes it is confusing, because one thing cannot be inside two boxes.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- create four variables
Each line attaches a name to a value. Text after a `#` sign is a *comment*: a note for people. Python ignores it.

```python
city = "Nairobi"        # text
temperature = 24.5      # degrees Celsius, a decimal number
rainy_days = 3          # rainy days this month, a whole number
is_raining = True       # raining right now? True or False
print(city, temperature, rainy_days, is_raining)
```

```text
Nairobi 24.5 3 True
```

`print()` shows values in the output area. When you give `print()` several values, separated by commas, it prints them on one line with a space between them. Notice that the quotes around `"Nairobi"` are not printed. The quotes only tell Python "this is text".

### Choosing names
Good names say what the value means: `rainy_days` is better than `r` or `x`. Python has a few rules and habits for names:

- A name can contain letters, digits and the underscore `_`, but it **cannot start with a digit**. `3rainy = 1` is a `SyntaxError`.
- A name **cannot contain spaces**. Use an underscore instead: `rainy_days`, not `rainy days`.
- **Case matters.** `Total` and `total` are two different names.
- **Do not reuse built-in names** such as `str`, `int`, `float` or `type`. These are names Python already gives to its own functions (*built-in functions*). After `str = "hello"`, the function `str()` no longer works in your program, because the name `str` now points to your text.

Quick check: which of these names is allowed: `2nd_city`, `city two`, `city_2`?

<details><summary>Show answer</summary>

Only `city_2`. `2nd_city` starts with a digit, and `city two` contains a space.

</details>

### Step 2 -- ask each value for its type
The built-in function `type()` tells you the type of a value. The code prints a small table: each name, the value it refers to, and the value's type. The extra spaces inside the quotes only line up the columns.

```python
print("name        -> value       type")
print("city        ->", city, "    ", type(city))
print("temperature ->", temperature, "       ", type(temperature))
print("rainy_days  ->", rainy_days, "          ", type(rainy_days))
print("is_raining  ->", is_raining, "       ", type(is_raining))
```

```text
name        -> value       type
city        -> Nairobi      <class 'str'>
temperature -> 24.5         <class 'float'>
rainy_days  -> 3            <class 'int'>
is_raining  -> True         <class 'bool'>
```

Python writes "class" where we say "type". For now, treat the two words as the same.

### Step 3 -- move a name tag
One more rainy day is recorded:

```python
rainy_days = rainy_days + 1
print(rainy_days)
```

```text
4
```

In maths, "x = x + 1" is impossible. In Python it is normal. Python first works out the right side (`3 + 1` is `4`), then moves the tag `rainy_days` to `4`.

### Step 4 -- types in expressions
An *expression* is code that produces a value, such as `7 / 2`. Signs such as `+`, `*`, `/` and `//` are called *operators*: they do something with the values on each side. Try to predict each type before you look at the output.

```python
print(7 / 2, type(7 / 2))
print(7 // 2, type(7 // 2))
print(7.0 // 2, type(7.0 // 2))
print(2 * 3.0, type(2 * 3.0))
print("5" + "3", type("5" + "3"))
```

```text
3.5 <class 'float'>
3 <class 'int'>
3.0 <class 'float'>
6.0 <class 'float'>
53 <class 'str'>
```

What to notice:

- `/` is division. Its result is **always a float**, even when both numbers are whole: `7 / 2` is `3.5`.
- `//` is *floor division*: it divides and then rounds **down** to a whole number, so `7 // 2` is `3`. The result is an `int` only when both values are `int`s: `7.0 // 2` gives the float `3.0`.
- When you mix an `int` and a `float`, as in `2 * 3.0`, the result is a `float`.
- `+` joins two pieces of text. `"5" + "3"` is the text `"53"`, not the number 8.

*Note on negative numbers:* "rounds down" means towards the smaller number, so `-7 // 2` is `-4`, not `-3`. You will rarely need this in this course.

### Step 5 -- convert between types
The functions `int()`, `float()` and `str()` *convert* a value: they make a new value of another type.

```python
print(int("42") + 1)
print(float("24.5"))
print(str(24.5), type(str(24.5)))
print(int(3.9))
print(round(3.9))       # use round() if you want rounding
```

```text
43
24.5
24.5 <class 'str'>
3
4
```

`int("42")` turns the text `"42"` into the number 42, so we can add 1. `str(24.5)` turns the number 24.5 into the text `"24.5"`: it looks the same when printed, but `type()` shows that it is now a `str`. And `int(3.9)` gives `3`: `int()` **cuts off** the decimal part. It does not round. If you want rounding, use `round()`.

### Step 6 -- read the error calmly
Mixing text and a number with `+` does not work. Python prints several lines. The last line is the important one:

```python
"Temperature: " + temperature
```

```text
TypeError: can only concatenate str (not "float") to str
```

Read the message slowly. A `TypeError` means "this operation does not work with values of these types". *Concatenate* means "join together". So the message says: you can only join text to text, and you gave it a number (a `float`). The fix is to convert the number to text first: `"Temperature: " + str(temperature)` gives `"Temperature: 24.5"`.

A second error to recognise. Again, Python prints several lines. The last line is the important one:

```python
int("3.9")
```

```text
ValueError: invalid literal for int() with base 10: '3.9'
```

*invalid literal ... with base 10* means: this text is not a whole number written with the digits 0 to 9. A `ValueError` means the type is acceptable, but this particular value is not. `int()` can read text such as `"42"`, but not text that contains a decimal point. Convert in two steps instead: `int(float("3.9"))` gives `3`.

In the notebook, these two error lines are written as comments (lines starting with `#`), so the notebook still runs from top to bottom. The same cell then runs the fixed versions, `"Temperature: " + str(temperature)` and `int(float("3.9"))`, which print `Temperature: 24.5` and `3`. Remove the `#` from one error line if you want to see the error yourself, then put it back.

## Exercises
Do these in the notebook. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (for example, you used `print(...)` instead of `summary = ...`). When your answer is right, the check prints `Correct!`.

### Warm-up
**Record a new weather reading.** Write four lines of your own. Each line creates one variable. Use exactly these names, values and types:

- the city, with the name `city`: the text `"Lisbon"`
- the temperature, with the name `temperature`: the decimal number `18.5`
- the number of rainy days this month, with the name `rainy_days`: the whole number `7`
- whether it is raining now, with the name `is_raining`: `False`

Type the names exactly: lower case, with `_` instead of a space. The check tests the name, the value and the type of each variable.

### Practice

#### Practice 1 -- total cost on a shopping receipt
An online form gives you a price and a quantity, but both arrive as text: `price_text = "249.50"` and `quantity_text = "3"`. Convert them to numbers and calculate `total_cost`, the price times the quantity. `total_cost` must be a `float`. Use `price_text` and `quantity_text` in your code; do not type 748.5 yourself. (Python shows the answer as `748.5`; it does not print a final zero.)

#### Practice 2 -- teams of two
Seven players want to play in teams of 2. The starter has `players = 7` and `team_size = 2`. Create two variables, using the variables (do not type the numbers):

- `full_teams`: how many *full* teams of 2 you can make. One player is left over. It must be an `int`.
- `share`: the exact result of dividing the players by the team size, with the decimal part kept. It must be a `float`.

Before you run the check, predict the type of each result. Step 4 shows the two division operators.

### Challenge
**Build a scorecard line.** A cricket scorecard program has two values: `runs = 45`, a whole number (an `int`), and `strike_rate_text = "112.5"`, text that arrived from a scoreboard feed (a `str`). Build `summary` so that it is exactly the text:

```text
Runs: 45, strike rate: 112.5
```

Task rule: use the variables `runs` and `strike_rate_text`; do not type the numbers. Keep `runs` an `int` and `strike_rate_text` a `str`. Think first: which of the two values can already be joined to text, and which one cannot?

## Common mistakes

### Reading `=` as "is equal to"
**What happens:** `x = x + 1` looks impossible, so assignment feels confusing. **Why:** in maths, `=` states that two sides are equal. In Python, `=` is an instruction: work out the right side, then attach the name on the left to that value. **Fix:** read `x = x + 1` aloud as "x now refers to the old x plus 1". (Python uses `==` to *compare* two values. You will see it in the exercise checks and use it in later lessons.)

### Treating `"5"` and `5` as the same thing
**What happens:** `"5" + "3"` gives `"53"`, and `"5" + 3` stops with `TypeError: can only concatenate str (not "int") to str`. **Why:** `"5"` is text (`str`) and `5` is a number (`int`). Text that you read from a form, a file or a user is usually a `str`, even when it looks like a number. **Fix:** check with `type()`, then convert: `int("5") + 3` is `8`, and `"Temperature: " + str(24.5)` is `"Temperature: 24.5"`.

### Expecting `int()` to round
**What happens:** `int(3.9)` gives `3`, not `4`, and `int("3.9")` stops with a `ValueError`. **Why:** `int()` cuts off the decimal part (it truncates). It also cannot read text that contains a decimal point. **Fix:** if you want rounding, use `round(3.9)`, which gives `4`. To turn the text `"3.9"` into a whole number, use `int(float("3.9"))`, which gives `3`.

### Expecting `7 / 2` to be `3`
**What happens:** `7 / 2` gives `3.5`, a `float`, when you wanted a whole number. **Why:** `/` always gives a float in Python. **Fix:** if you need a whole number, for example how many full teams of 2 you can make from 7 people, use floor division: `7 // 2` is `3`. Remember that `//` gives an `int` only when both values are `int`s: `7.0 // 2` is `3.0`.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What type is the result of 7 / 2?

- **A.** int
- **B.** float
- **C.** str
- **D.** int or float, depending on the numbers

<details><summary>Show answer</summary>

**Answer:** B. float

7 / 2 is 3.5. The / sign (the division operator) always gives a float, even when both numbers are whole, so int is wrong. It does not depend on the numbers either: 8 / 2 is 4.0, still a float. It is a number, not text, so str is wrong. For whole-number division use //: 7 // 2 is 3.

</details>

**Question 2.** What does this code print?

```python
print(type("42"))
```

<details><summary>Show answer</summary>

**Answer:** `<class 'str'>`

The quotes make "42" text (a str), even though it looks like a number. int("42") would turn it into the number 42.

</details>

**Question 3.** True or false: int(3.9) gives 4.

<details><summary>Show answer</summary>

**Answer:** False

int() cuts off (truncates) the decimal part, so int(3.9) is 3. It does not round. Use round(3.9) if you want 4.

</details>

**Question 4.** What does this code print?

```python
a = 5
b = a
a = 6
print(b)
```

<details><summary>Show answer</summary>

**Answer:** `5`

b = a ties the name b to the value that a refers to at that moment, 5. Then a = 6 moves only the name a to a new value. The name b still refers to 5. A variable is a name that refers to a value, not a link to another name.

</details>

**Question 5.** What is the result of "5" + "3"?

- **A.** the number 8
- **B.** the text "53"
- **C.** a TypeError
- **D.** the text "8"

<details><summary>Show answer</summary>

**Answer:** B. the text "53"

Both values are text, so + joins them into "53". It does not add them as numbers: for 8, convert first with int("5") + int("3"). You would get a TypeError if you mixed text and a number, as in "5" + 3.

</details>


## Go deeper
- [The Python Tutorial: An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. The official tutorial's first steps with numbers and text, with more examples of `/`, `//` and joining strings. It moves faster than this lesson, and also introduces lists and a first loop. Its examples start with `>>>`: type only the code after `>>>`.
- [Python for Everybody, Chapter 2: Variables, expressions, and statements](https://www.py4e.com/html3/02-variables) -- a free online book by Charles R. Severance (py4e.com); free to read, no account needed. Free to read is not the same as open for reuse: the book's source states a CC BY-NC-SA 3.0 licence (non-commercial), so we only link to it. A slower, beginner-friendly chapter on values, types, variable names and expressions.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
