---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M01-L07"
title: "Files, errors and exceptions"
module: "M01"
objectives:
  - "You will be able to write and read a text file with open() inside a with block, choosing the mode 'w', 'a' or 'r', and process its lines one by one with strip()."
  - "You will be able to read a traceback from the bottom up to find the exception type, the message and the line that failed, and name the exception raised by common mistakes (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError, FileNotFoundError)."
  - "You will be able to handle an expected error with try / except (plus else and finally where useful) around the smallest possible block, and raise a ValueError with a clear message for invalid input."
duration_minutes: 85
difficulty: intermediate
prerequisites: ["M01-L06"]
outcomes: ["OUT-M01-05", "OUT-M01-06"]
context_example: {region: global, description: "A temperature sensor's log file (synthetic, written by the notebook): one reading per line, with one corrupted line that must be skipped and counted."}
resources: ["RES-PYDOCS-TUTORIAL-ERRORS", "RES-PYDOCS-TUTORIAL-INPUTOUTPUT", "RES-PY4E-BOOK-CH07"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Files, errors and exceptions

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m01-python-fundamentals/m01-l07-files-errors-and-exceptions/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 85 minutes (less if you only read). Prerequisites: M01-L06 (functions) and M01-L05 (loops).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first two.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the important lines of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python, like this one. It needs no account and runs entirely in your browser. The first time you press Run, it downloads the Python runtime (the program that runs Python in your browser; several megabytes), so it may be slow on a weak connection. Files that your code writes there are kept only in the browser's memory, not on your computer, and they disappear when you close the page.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python installed). The notebook writes a few small text files next to itself and deletes them in its last cell.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to write and read a text file with open() inside a with block, choosing the mode 'w', 'a' or 'r', and process its lines one by one with strip().
2. You will be able to read a traceback from the bottom up to find the exception type, the message and the line that failed, and name the exception raised by common mistakes (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError, FileNotFoundError).
3. You will be able to handle an expected error with try / except (plus else and finally where useful) around the smallest possible block, and raise a ValueError with a clear message for invalid input.

## Why it matters
A temperature sensor in a classroom writes one reading per line into a text file, every hour. You want the average temperature for the day. Your program reads line 1, line 2, ... and then, on line 5, it stops with a long red error message. The sensor had a short fault and wrote `ERR` instead of a number. Nine good readings are lost because of one bad line.

Real data is messy. Files contain typing mistakes, empty lines and words where numbers should be. A useful program must do three things: **save and load** data from files, **read error messages calmly** to find out what went wrong, and **handle the problems it expects**, such as one bad line, instead of crashing. Skipping and counting bad lines is the first data-cleaning skill you will use in M02.

## Intuition first
**A file** is text saved on a disk under a name, such as `sensor_log.txt`. A program *opens* a file, reads or writes it, and *closes* it again. You choose a **mode** when you open it:

| Mode | Meaning | If the file already exists | If it does not exist |
|---|---|---|---|
| `"r"` | read (the default) | read from the start | `FileNotFoundError` |
| `"w"` | write | **erase it**, then write | create it |
| `"a"` | append (add at the end) | keep it, write after the old text | create it |

Each line in a text file ends with an invisible **newline character**, written `"\n"` in Python. When you read a line, the `"\n"` comes with it. `strip()` (M01-L02) removes it.

**An exception** is Python's way of saying "I cannot do this". When it happens, Python stops and prints a **traceback**: a report of where the problem happened and what kind it was. If you *expect* a problem, you can catch the exception with `try` / `except` and decide what to do instead, such as skipping the bad line and counting it.

![A flowchart: Python runs the try block; with no error it runs the else block; with the expected error it runs the except block; in both cases the finally block runs last. An error of another type is not caught.](try-except-flow.svg)

**Text description of the diagram.** The flowchart shows how `try`, `except`, `else` and `finally` run:

1. Python runs the lines in the `try` block.
2. If no error happens, Python skips the `except` block and runs the `else` block.
3. If an error of the type named in `except` happens (for example `ValueError`), Python stops the `try` block at that line and runs the `except` block instead. The `else` block is skipped.
4. In both cases, the `finally` block runs last.
5. If an error of a *different* type happens, `except` does not catch it: `finally` still runs, and then the program stops with a traceback.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- write a file with a with block
We create a synthetic sensor log: ten readings in degrees Celsius, one of them broken.

```python
log_lines = ["21.5", "21.7", "21.6", "21.9", "ERR", "22.0", "22.3", "22.1", "21.8", "21.6"]
with open("sensor_log.txt", "w") as f:
    for reading in log_lines:
        f.write(reading + "\n")
print("Wrote", len(log_lines), "lines")
```

```text
Wrote 10 lines
```

- `open("sensor_log.txt", "w")` opens the file for writing. The file is created in the same folder as the notebook.
- `with ... as f:` gives the open file the name `f` for the indented block. When the block ends, Python **closes the file automatically**, even if an error happens inside. This is the safe way to open files.
- `f.write(...)` writes text. It does **not** add a newline by itself, so we add `"\n"` to end each line.

### Step 2 -- read it back and see the newlines
```python
with open("sensor_log.txt", "r") as f:
    text = f.read()
print(repr(text))
```

```text
'21.5\n21.7\n21.6\n21.9\nERR\n22.0\n22.3\n22.1\n21.8\n21.6\n'
```

`f.read()` returns the whole file as one string. `repr()` shows a string the way you would type it in code, with quotes and with the invisible `\n` written out, so you can see exactly what the file contains. (The notebook prints file contents this way whenever newlines matter.)

Usually you want one line at a time. A for loop over an open file gives its lines:

```python
with open("sensor_log.txt", "r") as f:
    for line in f:
        print(repr(line), "->", repr(line.strip()))
        break
```

```text
'21.5\n' -> '21.5'
```

(We used `break` from M01-L05 to show only the first line.) Each line ends with `"\n"`; `strip()` removes it. This matters when you compare text:

```python
line = "21.5\n"
print(line == "21.5", line.strip() == "21.5", float(line))
```

```text
False True 21.5
```

`float()` and `int()` ignore the newline, but `==` does not. **Strip lines before you compare them.**

### Step 3 -- "w" erases, "a" appends
```python
with open("notes.txt", "w") as f:
    f.write("first note\n")
with open("notes.txt", "w") as f:
    f.write("second note\n")
with open("notes.txt") as f:
    print(repr(f.read()))
with open("notes.txt", "a") as f:
    f.write("third note\n")
with open("notes.txt") as f:
    print(repr(f.read()))
```

```text
'second note\n'
'second note\nthird note\n'
```

The second `"w"` erased "first note". The `"a"` kept "second note" and added "third note" after it. Without a mode, as in `open("notes.txt")`, the mode is `"r"`.

### Step 4 -- read a traceback from the bottom up
This small program has a function that calls another function. The second call gives `average()` an empty list:

```python
def average(values):
    return sum(values) / len(values)


def report(values):
    mean = average(values)
    print("Average:", mean)


report([21.5, 21.7])
report([])
```

Saved as `sensor.py` and run, it prints (the folder part of the file name is shortened here):

```text
Average: 21.6
Traceback (most recent call last):
  File "sensor.py", line 11, in <module>
    report([])
    ~~~~~~^^^^
  File "sensor.py", line 6, in report
    mean = average(values)
  File "sensor.py", line 2, in average
    return sum(values) / len(values)
           ~~~~~~~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

Read it **from the bottom up**:

1. **Last line: the exception type and the message.** `ZeroDivisionError: division by zero`. This tells you *what* went wrong: a division by 0.
2. **Just above it: where it happened.** `File "sensor.py", line 2, in average`, and the line of code itself. The `~` and `^` marks point at the part of the line that failed: the `/`.
3. **Further up: how the program got there.** `report` called `average` (line 6), and the top level of the program (`<module>`) called `report([])` (line 11). This is often where the real mistake is: here, calling `report` with an empty list.

The first line, `Traceback (most recent call last):`, only says that a traceback follows. In a notebook the lines look a little different (they name the cell instead of a file), but the last line is the same. Never judge an error by its colour; read its last line.

### Step 5 -- six common exceptions
Each line below was run on its own. The output is the last line of each traceback:

| Code | Last line of the traceback | Meaning |
|---|---|---|
| `int("seven")` | `ValueError: invalid literal for int() with base 10: 'seven'` | right type (a string), but its content cannot be converted |
| `"Total: " + 5` | `TypeError: can only concatenate str (not "int") to str` | the operation does not work with these types |
| `prices = {"tea": 20}` then `prices["coffee"]` | `KeyError: 'coffee'` | the key is not in the dictionary |
| `temps = [21.5, 21.7]` then `temps[2]` | `IndexError: list index out of range` | the list has no position 2 (only 0 and 1) |
| `10 / 0` | `ZeroDivisionError: division by zero` | division by zero |
| `open("missing.txt")` | `FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'` | reading a file that does not exist |

(`[Errno 2]` is the operating system's number for "no such file".) In the notebook these lines are written as comments, so the notebook still runs from top to bottom. Remove the `#` from one line to see its traceback, then put it back.

### Step 6 -- try / except around the smallest block
A small shop writes its daily sales in rupees into a log (synthetic data). On one day the shop was closed, and the log says `closed`:

```python
sales_lines = ["1200\n", "950\n", "closed\n", "1430\n", "1100\n"]
total = 0
bad = 0
for line in sales_lines:
    try:
        amount = int(line)
    except ValueError:
        print("Skipping bad line:", repr(line.strip()))
        bad = bad + 1
    else:
        total = total + amount
print("Total sales:", total, "rupees; bad lines:", bad)
```

```text
Skipping bad line: 'closed'
Total sales: 4680 rupees; bad lines: 1
```

- The `try` block contains **only the line that can fail**: `int(line)`.
- `except ValueError:` names the exception we expect. Any *other* error still stops the program with a traceback, so real bugs stay visible.
- `else:` runs only when the `try` block raised no error, so `amount` exists there.

### Step 7 -- finally with a missing file
A program expects a settings file that does not exist yet:

```python
try:
    with open("settings.txt") as f:
        settings_text = f.read()
except FileNotFoundError:
    print("No settings file yet; using the defaults.")
finally:
    print("Settings check finished.")
```

```text
No settings file yet; using the defaults.
Settings check finished.
```

`finally:` runs last in **every** case: with or without an error. It is the place for clean-up work that must always happen. An `else:` block (Step 6) could be added before `finally:` for the code that should run only when the file was read. You will use `else` and `finally` less often than `except`; use them when they make the code clearer.

### Step 8 -- raise a ValueError for invalid input
Your own functions can raise exceptions too. `raise ValueError("message")` stops the function and reports the problem with a clear message. A sensor in a room cannot measure 999 degrees, so this function refuses such a value:

```python
def check_reading(value):
    """Return value if it is a possible room temperature, otherwise raise ValueError."""
    if value < -50 or value > 60:
        raise ValueError("reading out of range: " + str(value))
    return value

print(check_reading(21.5))
try:
    check_reading(999)
except ValueError as error:
    print("Caught:", error)
```

```text
21.5
Caught: reading out of range: 999
```

`except ValueError as error:` gives the caught exception the name `error`; printing it shows the message. Without the `try`, `check_reading(999)` stops with a traceback whose last line is `ValueError: reading out of range: 999`. A clear message saves the next person (often you) a lot of time.

### Step 9 -- why a bare except is dangerous
`except:` without a type catches **everything**. Look what it does to a typo (`flaot` instead of `float`). `pass` is a Python word that means "do nothing".

```python
total = 0
for line in ["5", "7"]:
    try:
        total = total + flaot(line)
    except:
        pass
print("Total:", total)
```

```text
Total: 0
```

The real error, `NameError: name 'flaot' is not defined`, was caught and silently thrown away. The program printed a wrong total with no warning. With `except ValueError:` the typo would have shown a traceback at once.

## Exercises
Do these in the notebook (or in the in-browser runner). Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name. If your own cell stops with a different exception, read its traceback from the bottom up, as in Step 4. When your answer is right, the check prints `Correct!`.

### Warm-up
**Write and read back three readings.** The starter has `readings = ["19.5", "20.1", "20.4"]`. Inside the first `with` block, write each reading to `readings.txt` on its own line. Then, inside the second `with` block, read the file line by line and set:

- `line_count`: how many lines the file has;
- `first_line`: the first line **without** its newline, as text (`"19.5"`).

### Practice
**Name the exception.** The notebook shows three short broken snippets with their tracebacks, as comments. In each traceback the exception type on the last line is hidden as `?????`. These messages are not in the Step 5 table, so read each one and think about what went wrong. Set `error_names` to a list of the three exception types as strings, in order, for example `["KeyError", "ZeroDivisionError", "FileNotFoundError"]` (that is not the answer). The snippets are:

1. `temperature = float("21,5")`, with the message `could not convert string to float: '21,5'`
2. `location = (12.97, 77.59)` and then `print(location[2])`, with the message `tuple index out of range`
3. `total = 63.0`, `count = "3"` and then `average = total / count`, with the message `unsupported operand type(s) for /: 'float' and 'str'`

### Challenge
**Parse a sensor log safely.** Write a function `parse_readings(lines)` that takes a list of lines (strings, possibly ending with `"\n"`) and returns a **tuple** `(values, bad_count)`:

- `values`: a list of the lines converted to `float`, in order, skipping every line that `float()` cannot convert;
- `bad_count`: how many lines were skipped.

Catch **only** `ValueError`, around the smallest possible block. If `lines` is an empty list, the function must `raise ValueError("no lines to parse")` instead. The check tests your function on a copy of the sensor log, on an empty list, and on a list that contains something that is not text at all (`None`): that one must *not* be counted as a bad line, but must stop with its own error, because it is a bug in the caller, not a bad line in the file.

## Common mistakes

### Opening with "w" when you wanted to add
**What happens:** yesterday's readings disappear from the file. **Why:** mode `"w"` erases an existing file the moment it is opened. **Fix:** use `"a"` to add lines at the end. Use `"w"` only when you want to replace the whole file, as the notebook does on purpose so that every re-run gives the same result.

### Forgetting the newline character
**What happens:** `line == "21.5"` is False although the line looks like `21.5`; or everything you wrote ends up on one line. **Why:** lines read from a file end with `"\n"`, and `f.write()` does not add one. **Fix:** compare `line.strip()`, and write `text + "\n"`. Print with `repr()` to see the hidden characters.

### Reading a traceback from the top
**What happens:** you see many lines, read the first one, `Traceback (most recent call last):`, and learn nothing. **Why:** the most useful information is at the bottom. **Fix:** read the last line first (type and message), then the `File ... line ...` just above it (where), then further up (how the program got there).

### Using a bare except
**What happens:** a typo or another bug is silently swallowed, and the program gives wrong results without any message. **Why:** `except:` catches every exception, including `NameError` and `TypeError` from real bugs. **Fix:** catch the specific exception you expect: `except ValueError:`, `except FileNotFoundError:`.

### Wrapping the whole program in one big try
**What happens:** an error somewhere in 30 lines jumps to one `except`, and you cannot tell which line failed or whether the data was half-processed. **Why:** a large `try` block catches errors from lines you never meant to protect. **Fix:** put only the line that can fail inside `try` (such as `float(line)`), and do the rest in `else` or after the block.

Also remember: always open files with a `with` block. It closes the file for you, even after an error; a file left open may not save all its content.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Which line of a traceback names the exception type, such as `ValueError`?

- **A.** the first line, `Traceback (most recent call last):`
- **B.** the line with the file name and line number
- **C.** the last line
- **D.** the line with the `^` marks

<details><summary>Show answer</summary>

**Answer:** C. the last line

Read a traceback from the bottom up. The **last** line gives the exception type and the message, for example `ValueError: could not convert string to float: 'ERR'`. The lines above it show the path of calls that led there; the `File ... line ...` line just above the last one is where the error happened. The first line only says that a traceback follows.

</details>

**Question 2.** What does this code print?

```python
try:
    n = int("3.5")
    print("ok", n)
except ValueError:
    print("bad")
```

<details><summary>Show answer</summary>

**Answer:** `bad`

`int()` cannot read text with a decimal point, so `int("3.5")` raises a `ValueError`. Python stops the try block at that line, so `print("ok", n)` never runs, and jumps to the matching `except ValueError:` block, which prints `bad`.

</details>

**Question 3.** A file `notes.txt` already contains three lines. What does `open("notes.txt", "w")` do to it?

- **A.** it adds new text after the three lines
- **B.** it erases the old content, so the file starts empty
- **C.** it stops with an error because the file exists
- **D.** it opens the file for reading only

<details><summary>Show answer</summary>

**Answer:** B. it erases the old content, so the file starts empty

Mode `"w"` (write) empties an existing file as soon as it is opened, then writes from the start. To add to the end and keep the old lines, use mode `"a"` (append). Mode `"r"` (read, the default) only reads.

</details>

**Question 4.** Which exception does `{"a": 1}["b"]` raise?

- **A.** ValueError
- **B.** KeyError
- **C.** IndexError
- **D.** TypeError

<details><summary>Show answer</summary>

**Answer:** B. KeyError

Looking up a key that is not in a dictionary raises `KeyError: 'b'` (M01-L04). `IndexError` is for a list position that does not exist, `ValueError` is for a value of the right type but the wrong content, such as `int("seven")`, and `TypeError` is for an operation on the wrong type. Use `.get("b")` if a missing key is normal.

</details>

**Question 5.** Why is a bare `except:` (with no exception type) risky?

- **A.** it makes the program much slower
- **B.** it also catches errors you did not expect, such as a `NameError` from a typo, and hides the bug
- **C.** it only works with files
- **D.** it cannot be followed by `finally`

<details><summary>Show answer</summary>

**Answer:** B. it also catches errors you did not expect, such as a `NameError` from a typo, and hides the bug

A bare `except:` catches every kind of error. If you mistype a name (`flaot` instead of `float`), the `NameError` is silently caught too, and the program gives a wrong result with no message. Name the exception you expect, such as `except ValueError:`, so other bugs still show a traceback. Speed is not the problem, and `finally` works with any `except`.

</details>


## Go deeper
- [The Python Tutorial: Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. Covers syntax errors, exceptions, `try` / `except` / `else` / `finally` and `raise`. The later sections (exception chaining, your own exception classes, exception groups) go beyond this course for now. Its examples start with `>>>`: type only the code after `>>>`.
- [The Python Tutorial: Input and Output](https://docs.python.org/3/tutorial/inputoutput.html) -- same provider and licence. Read the section "Reading and Writing Files" for `open()`, modes and `with`. The first half of the page is about formatting output, and the end covers the `json` module, which this lesson does not use.
- [Python for Everybody, Chapter 7: Files](https://www.py4e.com/html3/07-files) -- a free online book by Charles R. Severance (py4e.com); free to read, no account needed. Free to read is not the same as open for reuse: the book's source states a CC BY-NC-SA 3.0 licence (non-commercial), so we only link to it. A gentle chapter on reading files line by line, with `try` / `except` for a missing file. Its examples use a text file you would download from the book's site; you can use the files from this notebook instead.
