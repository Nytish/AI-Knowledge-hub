---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M01-L08"
title: "Modules and reading others' code"
module: "M01"
objectives:
  - "You will be able to import standard-library modules with import, from ... import and as, and find out what a module offers with help() and dir()."
  - "You will be able to put functions in your own .py module, import them into a notebook, and explain what the if __name__ == '__main__': guard does."
  - "You will be able to read a short unfamiliar program systematically (find its inputs, outputs and function calls, read docstrings, trace it with print), predict its output and fix a small bug in it."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M01-L07"]
outcomes: ["OUT-M01-07", "OUT-M01-08"]
context_example: {region: global, description: "Summarising simulated dice-game scores with the statistics and random modules (seeded) instead of writing mean and median by hand."}
resources: ["RES-PYDOCS-TUTORIAL-MODULES", "RES-PYDOCS-TUTORIAL-STDLIB"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Modules and reading others' code

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m01-python-fundamentals/m01-l08-modules-and-reading-others-code/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M01-L07 (files, errors and exceptions) and M01-L06 (functions).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first two.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python, like this one. It needs no account and runs entirely in your browser. The first time you press Run, it downloads the Python runtime (the program that runs Python in your browser; several megabytes), so it may be slow on a weak connection. The module file that the practice exercise writes is kept only in the browser's memory.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python installed). The notebook writes two small `.py` files next to itself and deletes them in its last cell.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to import standard-library modules with import, from ... import and as, and find out what a module offers with help() and dir().
2. You will be able to put functions in your own .py module, import them into a notebook, and explain what the if __name__ == '__main__': guard does.
3. You will be able to read a short unfamiliar program systematically (find its inputs, outputs and function calls, read docstrings, trace it with print), predict its output and fix a small bug in it.

## Why it matters
Friends play a dice game: each turn, a player rolls two dice and scores their total. After ten turns you want the average score and the middle score (the *median*). You could write the median yourself: sort the scores, find the middle position, and handle the case of an even number of scores separately. Or you could write one line, `statistics.median(scores)`, using code that comes with Python and has been tested by many people.

Professional programmers rarely write everything themselves. They **reuse** code: from Python's *standard library*, from their teammates, and later from big libraries such as NumPy and pandas (M02), where nearly every program starts with an `import` line. Two skills make this work:

- **Using modules:** importing code and finding out what it offers.
- **Reading code you did not write:** understanding a teammate's function well enough to predict what it does and to fix it.

This lesson closes M01 and prepares you for the M01 project.

## Intuition first
A **module** is a file of Python code (a `.py` file) with functions and variables that other programs can use. `import` loads a module and gives you access to its names.

The **standard library** is the large set of modules that comes with every Python installation: `math` for mathematics, `random` for random numbers, `statistics` for averages, `datetime` for dates, and many more. You do **not** install these. *pip* is a separate tool for installing **third-party packages**, written by other people and not included with Python; this course needs it only from M02 onwards (and Colab already has the common ones).

Think of a module as a **toolbox with a label**. `import statistics` puts the whole toolbox on your desk: you take a tool out by writing its label first, `statistics.median`. `from statistics import median` takes just one tool out and puts it on the desk by itself.

When you write `import something`, Python looks for it in a fixed order and uses the **first** match:

![A list of four places Python checks, in order, for import fare_tools: modules already imported, your own folder, the standard library, and installed third-party packages; the first match wins, and if none matches Python raises ModuleNotFoundError.](import-search.svg)

**Text description of the diagram.** When Python runs `import fare_tools`, it checks these places in order and stops at the first match:

1. Has a module with this name **already been imported** in this session? Then Python reuses it and does not read the file again.
2. Is there a file `fare_tools.py` in **your own folder** (the folder of your notebook or program)?
3. Is it a module of the **standard library**, such as `math`, `random` or `statistics`?
4. Is it a **third-party package** installed with pip?

If none matches, Python stops with `ModuleNotFoundError`. Because your own folder comes before the standard library, a file of yours called `random.py` would hide the real `random` module. (A few core modules that are built into Python itself, such as `sys`, are found even before your folder.)

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- a median by hand, and with a module
Five dice-game scores. By hand, for an *odd* number of scores, the median is the middle item of the sorted list (`sorted()` is from M01-L03, `//` from M01-L01):

```python
scores = [7, 11, 4, 9, 8]
ordered = sorted(scores)
middle = len(ordered) // 2
my_median = ordered[middle]
print("By hand:", my_median)

import statistics
print("statistics.median:", statistics.median(scores))
```

```text
By hand: 8
statistics.median: 8
```

Our version only works for an odd number of scores. `statistics.median` also handles an even number, and it is already tested. That is the point of a module.

### Step 2 -- three ways to import
```python
import statistics
print(statistics.mean([7, 11, 4, 9, 8]))

from statistics import median
print(median([7, 11, 4, 9, 8]))

import statistics as st
print(st.mean([7, 11, 4, 9, 8]))
```

```text
7.8
8
7.8
```

| Style | How you call it | When to use it |
|---|---|---|
| `import statistics` | `statistics.mean(...)` | the default: every call shows where the name comes from |
| `from statistics import median` | `median(...)` | you use one or two names very often |
| `import statistics as st` | `st.mean(...)` | the module name is long; in M02 you will see `import numpy as np` and `import pandas as pd` |

You may also see `from statistics import *`, which copies **all** names of the module into your program. Avoid it: you can no longer tell where a name comes from, and it can silently replace names of your own.

### Step 3 -- find out what a module offers: dir() and help()
`dir(module)` returns a list of all the names in a module. The full list is long, so we loop over it (M01-L05) and keep only the names that contain "mean" and do not start with `_`. (Names that start with `_` are meant for the module's own internal use.)

```python
names = []
for name in dir(statistics):
    if "mean" in name and not name.startswith("_"):
        names.append(name)
print(names)
```

```text
['fmean', 'geometric_mean', 'harmonic_mean', 'mean']
```

`help()` shows the docstring (M01-L06) of a module or function:

```python
help(statistics.median)
```

```text
Help on function median in module statistics:

median(data)
    Return the median (middle value) of numeric data.

    When the number of data points is odd, return the middle data point.
    When the number of data points is even, the median is interpolated by
    taking the average of the two middle values:

    >>> median([1, 3, 5])
    3
    >>> median([1, 3, 5, 7])
    4.0
```

The lines with `>>>` are examples: the code, and below it what it returns. This output is from Python 3.13; other versions may list slightly different names or wording.

### Step 4 -- a short tour: math, random, statistics, datetime
```python
import math
print(math.sqrt(16), math.pi, math.floor(7.8))

import random
random.seed(7)
game_scores = []
for turn in range(10):
    roll = random.randint(1, 6) + random.randint(1, 6)
    game_scores.append(roll)
print("Scores:", game_scores)
print("Mean:", statistics.mean(game_scores))
print("Median:", statistics.median(game_scores))
print("Most common:", statistics.mode(game_scores))

from datetime import date
deadline = date(2026, 12, 31)
today = date(2026, 11, 20)
print("Days left:", (deadline - today).days)
```

```text
4.0 3.141592653589793 7
Scores: [5, 10, 2, 6, 8, 6, 3, 5, 5, 3]
Mean: 5.3
Median: 5.0
Most common: 5
Days left: 41
```

- `math.sqrt` is the square root, `math.pi` the number pi, `math.floor` rounds down.
- `random.randint(1, 6)` gives a random whole number from 1 to 6, **including** 6 (unlike `range`). `random.seed(7)` fixes the starting point of the random numbers, so you get exactly the same "random" scores every time you run the cell. Change the seed and you get other scores.
- `statistics.mode` gives the most common value.
- `date(2026, 12, 31)` is a date; subtracting two dates gives the time between them, and `.days` the number of days.

### Step 5 -- your own module
You can write your own module: save functions in a `.py` file and import it. Here the notebook writes the file itself from a string, using file writing from M01-L07. Text in **triple quotes** (`'''...'''`) can span several lines.

```python
module_code = '''"""Dice tools: small helpers for a dice game."""

print("dice_tools is being loaded")


def total_score(rolls):
    """Return the sum of a list of dice rolls."""
    return sum(rolls)


if __name__ == "__main__":
    print("Running dice_tools as a program: total_score([3, 4]) =", total_score([3, 4]))
'''
with open("dice_tools.py", "w") as f:
    f.write(module_code)
print("Wrote dice_tools.py")

import importlib
importlib.invalidate_caches()
import dice_tools
print(dice_tools.total_score([6, 2, 5]))
import dice_tools
print("Imported again; the loading message did not appear a second time.")
```

```text
Wrote dice_tools.py
dice_tools is being loaded
13
Imported again; the loading message did not appear a second time.
```

What happened:

- `importlib.invalidate_caches()` tells Python to look at the folder again, so that it notices a file created a moment ago. You only need it when a program creates a module file and imports it straight away, as here.
- `import dice_tools` **ran the module's top-level code once**: that is why "dice_tools is being loaded" appeared. Importing is not just "making the names available": the file is executed.
- The second `import dice_tools` printed nothing: the module was already loaded (place 1 in the diagram), so Python reused it.
- The line under `if __name__ == "__main__":` did **not** run.

### Step 6 -- the `__name__ == "__main__"` guard
Every module has a variable `__name__` (two underscores on each side).

```python
print("In the notebook, __name__ is", repr(__name__))
print("In the module, __name__ is", repr(dice_tools.__name__))
```

```text
In the notebook, __name__ is '__main__'
In the module, __name__ is 'dice_tools'
```

- When a file is **run directly as a program** (for example `python dice_tools.py` in a terminal), Python sets its `__name__` to `"__main__"`. The guard's condition is True, so the block runs. Run that way, `dice_tools.py` prints its loading line and then `Running dice_tools as a program: total_score([3, 4]) = 7`.
- When the file is **imported**, its `__name__` is the module's name, `"dice_tools"`. The condition is False, so the block is skipped.

So the guard is the place for quick tests or a demo that should run only when you run the file itself, not every time someone imports it.

### Step 7 -- editing a module: the old version stays loaded
Now we change the function in the file (it multiplies by 10) and import again:

```python
with open("dice_tools.py", "w") as f:
    f.write(module_code.replace("return sum(rolls)", "return sum(rolls) * 10"))
import dice_tools
print("After editing, plain import:", dice_tools.total_score([6, 2, 5]))
importlib.reload(dice_tools)
print("After reload:", dice_tools.total_score([6, 2, 5]))
```

```text
After editing, plain import: 13
dice_tools is being loaded
After reload: 130
```

The plain `import` reused the old, already loaded module, so the change had no effect. `importlib.reload(dice_tools)` reads the file again. The other way is to restart the notebook (*Runtime* menu in Colab, *Kernel* menu in Jupyter) and run it from the top.

**Shadowing.** Never name your own file like a standard-library module, such as `random.py` or `statistics.py`. Because your folder is searched first, `import random` would then load *your* file, and `random.randint` would stop with an `AttributeError`. (This notebook does not create such a file, on purpose.)

### Step 8 -- reading code you did not write
A teammate sends you this function:

```python
def count_late(delays, limit):
    """Count how many delays (in minutes) are longer than limit."""
    late = 0
    for minutes in delays:
        if minutes > limit:
            late = late + 1
    return late

bus_delays = [0, 4, 12, 7, 15]
print(count_late(bus_delays, 5))
```

Do not read it from the first line to the last like a story. Use this **five-step checklist**:

1. **Find the entry point:** where is the code *called*? Here: the last line, `count_late(bus_delays, 5)`. Start there and follow the data.
2. **Inputs:** what goes in? `delays` is the list `[0, 4, 12, 7, 15]` and `limit` is 5.
3. **Outputs:** what comes out? Look for `return` (and `print`). Here: the number `late`.
4. **Docstrings and names:** what does the author say it does? "Count how many delays are longer than limit." Good names (`late`, `limit`) help too.
5. **Trace with print:** predict, then check. Add a temporary `print` inside the loop to watch the values change:

```python
def count_late(delays, limit):
    """Count how many delays (in minutes) are longer than limit."""
    late = 0
    for minutes in delays:
        if minutes > limit:
            late = late + 1
        print("  minutes:", minutes, "late so far:", late)
    return late

print("result:", count_late(bus_delays, 5))
```

```text
  minutes: 0 late so far: 0
  minutes: 4 late so far: 0
  minutes: 12 late so far: 1
  minutes: 7 late so far: 2
  minutes: 15 late so far: 3
result: 3
```

The trace confirms the prediction: 12, 7 and 15 are longer than 5, so the answer is 3. Remove the tracing `print` when you are done. If the code crashes instead, read the traceback from the bottom up (M01-L07): it tells you which call and which line to look at first.

## Exercises
Do these in the notebook (or in the in-browser runner). Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create or import that name. When your answer is right, the check prints `Correct!`.

### Warm-up
**Mean and median with the statistics module.** The starter has `scores = [12, 7, 9, 15, 7, 10, 11, 9]`. Import the `statistics` module in any of the three styles, and set `mean_score` and `median_score` using its functions. Use the module; do not type the numbers. (There is an even number of scores: predict how the median is found before you run it.)

### Practice
**Your own fare_tools module.** The starter cell holds the text of a module, `fare_tools.py`, for a city bus fare (synthetic rates): 20 for the first 5 km, plus 3 for each km after that. Complete the function `fare(km)` **inside the text**, run the cell (it writes the file and imports it), and then run the check. The check tests `fare_tools.fare(12)` (which should be `20 + 7 * 3 = 41`), two shorter trips, and `fare_tools.__name__`.

The starter ends with two pre-written lines, `importlib.invalidate_caches()` and `importlib.reload(fare_tools)`, so that every time you run the cell Python reads your newest version of the file (Step 7). Keep them. If the cell stops with `IndentationError` or `SyntaxError` on the import line, the problem is in the text of your module.

### Challenge
**Fix a teammate's journey time.** A teammate wrote `journey_minutes(departure, arrival)` for train journeys, with times as text `"HH:MM"`. It works for `"08:05"` to `"11:50"`, but a night train from `"22:30"` to `"01:15"` (the next day) gets a negative number. Use the checklist from Step 8:

1. Read the two functions, trace `journey_minutes("22:30", "01:15")` by hand, and set `predicted` to the number it returns **now**, before your fix. (You may check your prediction by running it, but predict first.)
2. Then fix `journey_minutes` so that a journey that passes midnight is counted correctly. A day has `24 * 60` minutes. The check expects 165 for the night train and correct values for two same-day journeys.

## Common mistakes

### Naming your file like a standard-library module
**What happens:** after you save `random.py` or `statistics.py` in your folder, `import random` loads your file, and `random.randint(1, 6)` stops with an `AttributeError`. **Why:** Python searches your own folder before the standard library. **Fix:** give your files distinctive names, such as `dice_tools.py`. Rename the file, then restart the notebook.

### Thinking the standard library needs pip
**What happens:** you try to install `math` or `statistics` with pip, and it fails or installs something unrelated. **Why:** the standard library already comes with Python. **Fix:** just `import` it. Use pip only for third-party packages, and only when a lesson asks you to.

### Using `from module import *`
**What happens:** a name in your program is silently replaced, or a reader cannot tell where `mean` came from. **Why:** `*` copies every name of the module into your program. **Fix:** use `import module` (and `module.name`), or import only the names you need: `from statistics import mean, median`.

### Expecting import to pick up your edits
**What happens:** you change a function in your `.py` file, run `import` again, and the old behaviour remains. **Why:** a module is loaded once per session; later imports reuse it. Remember also that importing *runs* the module's top-level code, once. **Fix:** use `importlib.reload(module)`, or restart the notebook and run it from the top.

### Reading unfamiliar code from top to bottom
**What happens:** you read every line of a long file carefully and still do not know what it does. **Why:** the order of lines in a file is not the order in which they run. **Fix:** start where the code is called, follow the data (inputs, outputs), read the docstrings, and trace with `print`.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Which import lets you write `sqrt(16)` without a prefix such as `math.`?

- **A.** `import math`
- **B.** `from math import sqrt`
- **C.** `import math as m`
- **D.** `import sqrt`

<details><summary>Show answer</summary>

**Answer:** B. `from math import sqrt`

`from math import sqrt` puts the name `sqrt` itself into your program, so `sqrt(16)` works. With `import math` you write `math.sqrt(16)`, and with `import math as m` you write `m.sqrt(16)`. `import sqrt` fails with `ModuleNotFoundError`, because `sqrt` is a function inside the module `math`, not a module.

</details>

**Question 2.** True or false: you must install the `statistics` module with pip before you can import it.

<details><summary>Show answer</summary>

**Answer:** False

`statistics` is part of the **standard library**, which comes with every Python installation, like `math`, `random` and `datetime`. pip is only for third-party packages that are not part of Python itself, such as the libraries used in M02.

</details>

**Question 3.** You saved a file called `random.py` in the same folder as your notebook. Then you restart and run `import random`. What happens?

- **A.** Python imports the standard `random` module as usual
- **B.** Python imports your `random.py` instead, so `random.randint` may not exist
- **C.** Python refuses to save a file with that name
- **D.** Python joins both files into one module

<details><summary>Show answer</summary>

**Answer:** B. Python imports your `random.py` instead, so `random.randint` may not exist

Python looks in your own folder before the standard library, and the first match wins. Your `random.py` *shadows* (hides) the real module, so `random.randint(1, 6)` fails with an `AttributeError` if your file does not define it. Never give your files the names of standard-library modules.

</details>

**Question 4.** A module file ends with `if __name__ == "__main__":` and an indented block. When does that block run?

- **A.** every time the file is imported
- **B.** only when the file is run directly as a program, not when it is imported
- **C.** never; it is a comment
- **D.** only the second time the file is imported

<details><summary>Show answer</summary>

**Answer:** B. only when the file is run directly as a program, not when it is imported

When a file is run as a program, Python sets its `__name__` to `"__main__"`, so the condition is True. When the file is imported, `__name__` is the module's name (such as `"fare_tools"`), so the block is skipped. This guard is the usual place for quick tests or a demo of the module.

</details>

**Question 5.** Trace this code by hand. What does it print?

```python
def tag(word, times=2):
    result = ""
    for i in range(times):
        result = result + word[i]
    return result.upper()

print(tag("train", 3))
```

<details><summary>Show answer</summary>

**Answer:** `TRA`

Start where the code is called: `tag("train", 3)`, so `word` is "train" and `times` is 3 (the default 2 is not used). The loop runs for `i` = 0, 1, 2 and adds `word[0]`, `word[1]`, `word[2]`: "t", "r", "a". `result` is "tra", and `upper()` returns "TRA".

</details>


## Go deeper
- [The Python Tutorial: Modules](https://docs.python.org/3/tutorial/modules.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. Covers `import`, `from ... import`, `as`, `__name__ == "__main__"`, the module search path, `dir()`, and reloading. The section on *packages* (folders of modules) goes beyond this course for now. Its examples start with `>>>`: type only the code after `>>>`.
- [The Python Tutorial: Brief Tour of the Standard Library](https://docs.python.org/3/tutorial/stdlib.html) -- same provider and licence. A quick look at many more standard-library modules, including `math`, `random`, `statistics` and dates. Several modules there (internet access, data compression, performance measurement) are not used in this course; skim them to see what exists.
