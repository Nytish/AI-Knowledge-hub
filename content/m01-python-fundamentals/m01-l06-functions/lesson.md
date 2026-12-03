---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M01-L06"
title: "Functions"
module: "M01"
objectives:
  - "You will be able to define a function with def, parameters and return, and call it with positional and keyword arguments."
  - "You will be able to explain the difference between returning and printing a value, and predict which variables a function can see (local versus global scope)."
  - "You will be able to give a parameter a default value, write a one-line docstring, and test a function with a few assert statements."
duration_minutes: 80
difficulty: beginner
prerequisites: ["M01-L05"]
outcomes: ["OUT-M01-04"]
context_example: {region: global, description: "Unit conversion: one km_to_miles function reused for many distances instead of repeating the formula."}
resources: ["RES-PYDOCS-TUTORIAL-CONTROLFLOW", "RES-PY4E-BOOK-CH04"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Functions

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m01-python-fundamentals/m01-l06-functions/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M01-L05 (conditionals and loops) and the lessons before it.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first two.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python, like this one. It needs no account and runs entirely in your browser. The first time you press Run, it downloads the Python runtime (the program that runs Python in your browser; several megabytes), so it may be slow on a weak connection.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python installed).

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to define a function with def, parameters and return, and call it with positional and keyword arguments.
2. You will be able to explain the difference between returning and printing a value, and predict which variables a function can see (local versus global scope).
3. You will be able to give a parameter a default value, write a one-line docstring, and test a function with a few assert statements.

## Why it matters
A running app shows distances in kilometres, but some users want miles. One mile is about 1.609 km, so one kilometre is 0.621371 miles. Here is a first attempt that converts three distances:

```python
run_km = 5
ride_km = 42
walk_km = 3
print(run_km * 0.621371)
print(ride_km * 0.621371)
print(walk_km * 0.62137)
```

```text
3.106855
26.097582
1.86411
```

Did you spot the bug? In the third line the number was typed as `0.62137`, without the final 1. The answer is slightly wrong (it should be 1.864113), and nothing warns you. With the formula copied in many places, every copy is a new chance for a typo, and a later change must be made in every copy.

A **function** solves this. You write the formula **once**, give it a name, and *use* the name as often as you like. If the formula needs to change, you change one place. Every data-cleaning step and model helper later in this course is a function, and from now on the check cells in these notebooks test your functions with assert, just as you will learn to do here.

## Intuition first
Think of a function as a small **machine**. You put something in (the *inputs*), the machine does its work (the *body*), and it hands something back (the *output*).

Some words you will use all the time:

- To **define** a function is to build the machine: you write `def`, a name, the inputs in brackets, and the body. Defining does **not** run the body.
- To **call** a function is to use the machine: you write its name followed by parentheses, such as `km_to_miles(5)`. Now the body runs.
- A **parameter** is the name of an input, written in the definition: `km` in `def km_to_miles(km):`.
- An **argument** is the value you give in the call: `5` in `km_to_miles(5)`. During the call, the parameter refers to the argument.
- The **return value** is what the machine hands back, with the word `return`. The caller can store it in a variable or use it in a calculation.

You have already called functions written by others: `print()`, `len()`, `type()` and `round()` are all functions. Now you will write your own.

![A function drawn as a machine: the call km_to_miles(5) sends the argument 5 in; inside, the parameter km refers to 5 and the body returns km * 0.621371; the return value 3.106855 comes out and is stored in miles.](function-machine.svg)

**Text description of the diagram.** On the left is the call `km_to_miles(5)`, which sends the argument 5 into the machine. In the middle is the machine, the function body: `def km_to_miles(km):` and `return km * 0.621371`; while the call runs, the parameter `km` refers to 5. On the right, the machine sends back the return value 3.106855, which the caller can store, for example in `miles`. Three notes below say: names created inside the body are *local* and do not exist outside the call; `return` hands the value back while `print` only shows it on the screen; and the body runs only when the function is called with parentheses.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed. (You will write `km_to_miles` yourself in the warm-up, so the examples use the opposite conversion and travel times.)

### Step 1 -- define and call a function
```python
def miles_to_km(miles):
    km = miles * 1.609344
    return km

print(miles_to_km(1))
print(miles_to_km(26.2))
marathon = miles_to_km(26.2)
print(round(marathon, 1))
```

```text
1.609344
42.1648128
42.2
```

How to read it:

- `def` starts the definition. `miles_to_km` is the function's name. `miles` in brackets is its parameter. The line ends with a colon `:`.
- The body is indented by 4 spaces, as in M01-L05.
- `return km` ends the call and hands the value of `km` back.
- `miles_to_km(1)` is a call: `miles` refers to 1, the body runs, and the call is replaced by the return value, 1.609344. That is why we can print it, or store it in `marathon` and round it.

The `def` block itself printed nothing: defining only builds the machine. The body ran three times, once per call.

### Step 2 -- positional and keyword arguments
A function can have several parameters, separated by commas. This one works out a travel time in minutes:

```python
def travel_minutes(km, speed_kmh):
    return km / speed_kmh * 60

print(travel_minutes(30, 60))
print(travel_minutes(60, 30))
print(travel_minutes(km=30, speed_kmh=60))
print(travel_minutes(speed_kmh=60, km=30))
```

```text
30.0
120.0
30.0
30.0
```

- **Positional arguments** are matched by position: the first value goes to the first parameter. So `travel_minutes(30, 60)` means 30 km at 60 km/h, but `travel_minutes(60, 30)` means 60 km at 30 km/h: a different trip.
- **Keyword arguments** name the parameter: `km=30`. Their order does not matter, and the call is easier to read.

### Step 3 -- return versus print
This function *prints* the result instead of returning it:

```python
def show_km(miles):
    print(miles * 1.609344)

result = show_km(2)
print("result is", result)
```

```text
3.218688
result is None
```

The call printed `3.218688` on the screen, but it handed back nothing. A function without `return` gives back the special value **`None`**, which means "no value". So `result` refers to `None`, and a calculation with it fails:

```python
result + 1
```

```text
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

(An *operand* is a value on one side of an operator such as `+`; `NoneType` is the type of `None`.) With the returning version from Step 1 the same calculation works: `miles_to_km(2) + 1` gives `4.218688`.

**Rule of thumb:** a function that *computes* something should `return` it. Let the caller decide whether to print it, store it or use it in more calculations.

### Step 4 -- return ends the function at once
`return` does not just skip one step of a loop: it ends the **whole** function immediately.

```python
def first_long_trip(trips, limit):
    for km in trips:
        if km > limit:
            return km
    return None

print(first_long_trip([3, 8, 25, 40], 20))
print(first_long_trip([3, 8], 20))
```

```text
25
None
```

As soon as the loop finds 25, `return km` ends the function; 40 is never looked at. If the loop ends without finding a long trip, the last line returns `None`.

### Step 5 -- scope: which variables can a function see?
The **scope** of a variable is the part of the program where its name exists.

- A variable created **inside** a function (including its parameters) is **local**: it exists only while that call runs.
- A variable created **outside** any function, at the top level of the notebook, is **global**. A function can read it.

This trace prints what happens, in order:

```python
km_per_mile = 1.609344

def to_km(miles):
    print("  entering to_km with miles =", miles)
    answer = miles * km_per_mile
    print("  returning", answer)
    return answer

print("before the call")
d = to_km(3)
print("after the call, d =", d)
```

```text
before the call
  entering to_km with miles = 3
  returning 4.828032
after the call, d = 4.828032
```

The function read the global `km_per_mile`. Its local variable `answer` disappeared after the call: outside the function, `print(answer)` stops with

```text
NameError: name 'answer' is not defined
```

The value is not lost: it was returned and stored in `d`. One more surprise: **assigning** to a name inside a function creates a *new local* variable, even if a global variable has the same name.

```python
count = 10

def reset_count():
    count = 0
    print("inside:", count)

reset_count()
print("outside:", count)
```

```text
inside: 0
outside: 10
```

The global `count` did not change. To get a value out of a function, return it.

### Step 6 -- default values and docstrings
A **default value** makes a parameter optional. A **docstring** is a short description in triple quotes (`"""..."""`) as the first line of the body. It tells readers what the function does, and `help()` shows it.

```python
def travel_minutes(km, speed_kmh=40):
    """Return the minutes needed to travel km kilometres at speed_kmh."""
    return km / speed_kmh * 60

print(travel_minutes(30))
print(travel_minutes(30, 60))
print(travel_minutes(30, speed_kmh=60))
print(travel_minutes.__doc__)
```

```text
45.0
30.0
30.0
Return the minutes needed to travel km kilometres at speed_kmh.
```

`travel_minutes(30)` gives no speed, so `speed_kmh` uses its default 40 (an example speed). When you do give a speed, it replaces the default. `travel_minutes.__doc__` is the docstring itself. `help(travel_minutes)` shows it too:

```text
Help on function travel_minutes in module __main__:

travel_minutes(km, speed_kmh=40)
    Return the minutes needed to travel km kilometres at speed_kmh.
```

Parameters with defaults must come **after** the ones without: `def f(a, b=1)` is fine, `def f(a=1, b)` is a SyntaxError.

*Going further (not needed now):* do not use a list or dictionary as a default value, as in `def add(item, items=[])`. The same list is reused by every call, which surprises almost everyone. Use `None` as the default instead.

### Step 7 -- test a function with assert
`assert condition` does nothing when the condition is True. When it is False, it stops with an `AssertionError`. You can add a message after a comma: `assert condition, "message"`. This is exactly how the check cells in these notebooks work.

A **test** calls the function with an input whose correct answer you know, and asserts the result:

```python
def miles_to_km(miles):
    """Convert a distance in miles to kilometres."""
    return miles * 1.609344

assert miles_to_km(0) == 0
assert abs(miles_to_km(1) - 1.609344) < 0.000001
assert abs(miles_to_km(10) - 16.09344) < 0.000001
print("All tests passed")
```

```text
All tests passed
```

Why `abs(... - ...) < 0.000001` instead of `==`? Decimal numbers are stored with tiny rounding errors: `0.1 + 0.2` gives `0.30000000000000004`, so `0.1 + 0.2 == 0.3` is False. For floats, test that the difference is very small. `abs()` gives the size of a number without its sign: `abs(-2)` is `2`.

Good tests cover a simple case (such as 0), a normal case and, if there is a default, a call with and without it.

## Exercises
Do these in the notebook (or in the in-browser runner). Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or the function name is spelled differently. When your answer is right, the check prints `Correct!`.

### Warm-up
**Kilometres to miles.** Define a function `km_to_miles(km)` that **returns** `km * 0.621371`. The starter calls it once with 5, so you can see the result. The check tests it with 0, 1 and 42.195 (a marathon) and checks that it returns a float.

### Practice
**Return, do not print.** A teammate wrote `price_with_tax(price, rate_percent)`, which adds a tax rate (in percent) to a price. It *prints* the result, so `total = price_with_tax(100, 18)` makes `total` equal to `None`. Fix the function so that it **returns** the price with tax, and `price_with_tax(100, 18)` gives `118.0`. (The rates 5, 12 and 18 percent are only example numbers, not tax advice.)

### Challenge
**Split a restaurant bill.** Define `split_bill(total, people, tip_percent=10)` that:

- has a one-line docstring;
- adds the tip (`tip_percent` percent of `total`) to the total;
- divides the result by `people`;
- returns each person's share rounded to 2 decimals with `round(..., 2)`.

Then write **two `assert` tests of your own** under the function, for example with `tip_percent=0`, where you can work out the answer in your head. The check tests `split_bill(1000, 4)` (default tip: 1100 shared by 4 is 275.0), `split_bill(1000, 4, tip_percent=0)` (250.0), a 20 percent tip, the rounding (`split_bill(100, 3, 0)` is 33.33), and that the docstring exists. Your own tests are not graded, but if one fails, your cell stops with an `AssertionError`: check whether the test or the function is wrong.

## Common mistakes

### Printing instead of returning
**What happens:** `total = price_with_tax(100, 18)` prints 118.0, but `total` is `None`, and `total + 5` stops with `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`. **Why:** `print()` only shows a value on the screen. A function without `return` gives back `None`. **Fix:** end the function with `return value`. Print the result outside, where you call the function.

### Thinking that defining a function runs it
**What happens:** you run the `def` cell and nothing appears. **Why:** the `def` block only builds the function and attaches its name. **Fix:** call it with parentheses and arguments: `km_to_miles(5)`. If you change the `def`, run that cell again before calling it, or Python still uses the old version.

### Using a local variable outside its function
**What happens:** `print(answer)` after the call stops with `NameError: name 'answer' is not defined`. **Why:** variables created inside a function are local; they disappear when the call ends. **Fix:** `return` the value and store the result in a variable outside: `answer = to_km(3)`.

### Forgetting the parentheses
**What happens:** `print(km_to_miles)` shows something like `<function km_to_miles at 0x...>` (the number after `0x` differs on every computer), and `km_to_miles + 1` stops with a `TypeError`. **Why:** without parentheses you refer to the function itself, the machine, instead of calling it. **Fix:** always call with parentheses: `km_to_miles(5)`. A function with no parameters still needs empty ones: `f()`.

### Putting return inside a loop by accident
**What happens:** a function that should add up a whole list returns only the first item. **Why:** `return` ends the whole function immediately, not just one round of the loop. **Fix:** indent `return` at the level of the `for` line (after the loop), not inside the loop body, unless you really want to stop at the first match, as in Step 4.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
def f():
    print(3)

x = f()
print(x)
```

<details><summary>Show answer</summary>

**Answer:**

```text
3
None
```

The call `f()` runs the body, which *prints* 3. But the function has no `return`, so it gives back `None`, and `x` refers to `None`. The second `print` shows `None`. Printing shows a value on the screen; only `return` hands a value back to the caller.

</details>

**Question 2.** After `def g():` with the body `y = 5`, you call `g()` and then run `print(y)` outside the function. What happens?

- **A.** it prints 5
- **B.** it prints None
- **C.** it stops with a NameError
- **D.** it prints 0

<details><summary>Show answer</summary>

**Answer:** C. it stops with a NameError

`y` is a *local* variable: it is created inside the call and disappears when the call ends. Outside the function the name `y` does not exist, so Python stops with `NameError: name 'y' is not defined`. To use the value outside, `return y` and store the result: `y = g()`.

</details>

**Question 3.** Which call uses a keyword argument?

- **A.** `km_to_miles(5)`
- **B.** `km_to_miles(km=5)`
- **C.** `km_to_miles("km")`
- **D.** `km = 5` and then `km_to_miles(km)`

<details><summary>Show answer</summary>

**Answer:** B. `km_to_miles(km=5)`

A keyword argument names the parameter in the call: `km=5`. In A and D the value is passed by position (D only uses a variable that happens to be called `km`). C passes the text "km" by position, which would not even work in the calculation.

</details>

**Question 4.** When does the body of a function run?

- **A.** when the `def` block runs
- **B.** each time the function is called with parentheses
- **C.** only the first time the function is called
- **D.** never; the body is only a description

<details><summary>Show answer</summary>

**Answer:** B. each time the function is called with parentheses

Running the `def` block only *creates* the function and attaches its name; nothing in the body runs yet. The body runs each time you call the function with parentheses, for example `km_to_miles(5)`, as many times as you call it.

</details>

**Question 5.** Given `def area(w, h=2):` with the body `return w * h`, what is `area(3)`?

- **A.** 6
- **B.** 3
- **C.** an error, because h is missing
- **D.** 5

<details><summary>Show answer</summary>

**Answer:** A. 6

`h=2` gives the parameter `h` a default value. `area(3)` passes only `w`, so `h` uses its default 2, and the result is `3 * 2 = 6`. Without the default, `area(3)` would stop with a TypeError about a missing argument.

</details>


## Go deeper
- [The Python Tutorial: More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. Read the sections "Defining Functions" and "More on Defining Functions" (default values and keyword arguments). It also covers `*args`, `**kwargs` and `lambda`, which this course does not need yet. Its examples start with `>>>`: type only the code after `>>>`.
- [Python for Everybody, Chapter 4: Functions](https://www.py4e.com/html3/04-functions) -- a free online book by Charles R. Severance (py4e.com); free to read, no account needed. Free to read is not the same as open for reuse: the book's source states a CC BY-NC-SA 3.0 licence (non-commercial), so we only link to it. A slower explanation of calling, defining and returning. It uses `import random` and `import math`, which you will meet properly in M01-L08; you can read those parts now as a preview.
