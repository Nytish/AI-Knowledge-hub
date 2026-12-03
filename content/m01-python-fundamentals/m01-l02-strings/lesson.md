---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M01-L02"
title: "Strings"
module: "M01"
objectives:
  - "You will be able to get single characters and parts of a string with positive and negative indexing and slicing, and find its length with len()."
  - "You will be able to clean and inspect text with string methods (strip, lower, upper, replace, startswith, find, count) and explain why a method returns a new string instead of changing the original."
  - "You will be able to build formatted text with f-strings, including inserting variables and showing a number with a fixed number of decimal places."
duration_minutes: 75
difficulty: beginner
prerequisites: ["M01-L01"]
outcomes: ["OUT-M01-01"]
context_example: {region: india, description: "A vehicle registration number such as 'MH12AB1234' (made-up): slicing gives the state code 'MH', the district number '12' and the last four digits."}
resources: ["RES-PYDOCS-TUTORIAL-INTRO", "RES-PY4E-BOOK-CH06"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Strings

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m01-python-fundamentals/m01-l02-strings/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M01-L01 (variables and data types).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python, like this one. It needs no account and runs entirely in your browser. The first time you press Run, it downloads the Python runtime (the program that runs Python in your browser; several megabytes), so it may be slow on a weak connection. It does not work in the offline copy of the course; there, use option 1 or 3.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python installed).

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer. If you need a reminder of how a notebook works, see "How a notebook works" in M01-L01.

## Learning goals
By the end of this lesson:
1. You will be able to get single characters and parts of a string with positive and negative indexing and slicing, and find its length with len().
2. You will be able to clean and inspect text with string methods (strip, lower, upper, replace, startswith, find, count) and explain why a method returns a new string instead of changing the original.
3. You will be able to build formatted text with f-strings, including inserting variables and showing a number with a fixed number of decimal places.

## Why it matters
In India, every vehicle has a registration number, such as `MH12AB1234` (this one is made up). The number is not random. The first two letters are the state code: `MH` is Maharashtra. The next two digits are the district number. The last four digits identify the vehicle.

So a short piece of text holds several facts. A program that reads number plates, for example at a toll gate, must take the text apart: "which state is this vehicle from?" It must also clean text that people type, which often has extra spaces or random capital letters. And it must print tidy messages, such as a receipt.

Text appears in almost every data task, including machine learning: names, addresses, reviews, labels in a table. This lesson gives you the basic tools to take text apart, clean it and build it again.

## Intuition first
In M01-L01 you met the type `str` for text. A value of type `str` is called a **string**. A string is a **sequence** of characters: the characters stand in a row, in a fixed order. A *character* is one letter, digit, space or sign.

Because the characters stand in a row, each one has a position number, called its **index**. Python counts positions **from 0**, not from 1. The first character is at index 0, the second at index 1, and so on. Python also counts from the end with **negative** indices: the last character is at index -1, the one before it at -2.

![The made-up registration number MH12AB1234 as a row of ten boxes, one character each, with the positive index 0 to 9 above each box and the negative index -10 to -1 below. Brackets mark the state code (index 0 and 1), the district (index 2 and 3) and the last four digits (index 6 to 9).](string-index.svg)

**Text description of the diagram.** The string `MH12AB1234` is drawn as a row of ten boxes, one character in each box. Above the boxes are the positive indices, from 0 under `M` to 9 under the last `4`. Below the boxes are the negative indices, from -10 under `M` to -1 under the last `4`. Brackets show three parts: the state code `MH` (indices 0 and 1), the district `12` (indices 2 and 3) and the last four digits `1234` (indices 6 to 9). The same table, as text:

| character | M | H | 1 | 2 | A | B | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|---|---|
| index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| negative index | -10 | -9 | -8 | -7 | -6 | -5 | -4 | -3 | -2 | -1 |

One more idea is important. A string **cannot be changed** after it is made. We say strings are **immutable**. Every tool in this lesson that seems to "change" text really makes a **new** string. If you want to keep the new string, you attach a name to it, with `=`. This is the name-tag model from M01-L01: the name moves to the new value; the old value stays as it was.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- characters, indices and len()
`len()` is a built-in function that gives the **length** of a string: how many characters it has. Square brackets after a string, such as `plate[0]`, give the character at that index. This is called **indexing**.

```python
plate = "MH12AB1234"     # a made-up registration number
print(len(plate))
print(plate[0], plate[1], plate[2])
print(plate[-1], plate[-2])
print(plate[len(plate) - 1])
```

```text
10
M H 1
4 3
4
```

The plate has 10 characters, so the indices go from 0 to 9. The last character is at index `len(plate) - 1`, which is 9, or simply at index -1. The notebook also prints the index table from the diagram:

```python
print("character:  M   H   1   2   A   B   1   2   3   4")
print("index:      0   1   2   3   4   5   6   7   8   9")
print("negative: -10  -9  -8  -7  -6  -5  -4  -3  -2  -1")
```

```text
character:  M   H   1   2   A   B   1   2   3   4
index:      0   1   2   3   4   5   6   7   8   9
negative: -10  -9  -8  -7  -6  -5  -4  -3  -2  -1
```

There is no index 10. If you ask for it, Python stops with an error. Python prints several lines. The last line is the important one:

```python
plate[10]
```

```text
IndexError: string index out of range
```

*Out of range* means the index is outside the string. In the notebook this line is written as a comment (it starts with `#`), so the notebook still runs from top to bottom.

### Step 2 -- slicing: take a part of a string
A **slice** takes a part of a string. You write `text[start:end]`. The slice **starts at** index `start` and **stops before** index `end`: the character at `end` is *not* included. Here is another made-up plate, from Delhi (`DL`):

```python
other_plate = "DL03CK7781"    # another made-up number
print(other_plate[0:2])
print(other_plate[4:6])
print(other_plate[:2])
print(other_plate[6:])
print(other_plate[-4:])
print(len(other_plate[4:6]))
```

```text
DL
CK
DL
7781
7781
2
```

What to notice:

- `other_plate[0:2]` gives the characters at index 0 and 1, so `"DL"`. Index 2 is not included.
- `other_plate[4:6]` gives index 4 and 5, the series letters `"CK"`.
- If you leave out the start, the slice starts at the beginning: `other_plate[:2]` is also `"DL"`.
- If you leave out the end, the slice goes to the end: `other_plate[6:]` is `"7781"`.
- A negative start counts from the end: `other_plate[-4:]` means "the last four characters".
- The length of a slice is `end - start` (here `6 - 4`, which is 2).

A slice is also a new string. `other_plate` itself does not change.

### Step 3 -- methods: clean text
A **method** is a function that belongs to a value. You call it with a dot: `value.method()`. String methods do useful jobs with text. Here, a person typed a plate number into a web form, with extra spaces and in lower case.

Spaces at the start or end of text are invisible on screen. The built-in function `repr()` shows a value the way you would type it in code, *with* its quotes. Then you can see the spaces.

```python
typed = "  mh12ab1234 "     # typed into a form, with extra spaces
print(repr(typed))
clean = typed.strip()
print(repr(clean))
print(clean.upper())
print(repr(typed))
```

```text
'  mh12ab1234 '
'mh12ab1234'
MH12AB1234
'  mh12ab1234 '
```

- `strip()` removes spaces (and other invisible "white space", such as line breaks) from the **start and end**. Spaces in the middle stay.
- `upper()` makes all letters capital; `lower()` makes them small.
- The last line shows that `typed` **did not change**. `strip()` made a new string, and we attached the name `clean` to it.

This is the most important idea of the lesson. A method on a string never changes the string. It **returns** a new string: it gives back a new value. If you do not attach a name to the new value, it is lost:

```python
typed.upper()          # makes a new string, then throws it away
print(repr(typed))     # typed has not changed
typed = typed.strip().upper()   # keep the result by assigning it
print(repr(typed))
```

```text
'  mh12ab1234 '
'MH12AB1234'
```

The line `typed.upper()` made the capital-letter version, but nothing kept it. The fix is to assign the result: `typed = typed.strip().upper()`. This line also shows that you can **chain** methods: `strip()` makes a new string, then `upper()` is called on that new string.

You also cannot change one character inside a string. The last line of the message is:

```python
plate[0] = "K"
```

```text
TypeError: 'str' object does not support item assignment
```

*Item assignment* means "putting a new value at one position". Strings do not allow it. To get a different string, build a new one, for example `"K" + plate[1:]`.

### Step 4 -- methods: inspect text
Some methods do not build new text. They answer a question about the text.

```python
print(plate.startswith("MH"))
print(plate.find("AB"))
print(plate.find("XY"))
print(plate.count("1"))
print("MH 12 AB 1234".replace(" ", "-"))
```

```text
True
4
-1
2
MH-12-AB-1234
```

- `startswith("MH")` answers `True` or `False` (a `bool`): does the text start with `"MH"`?
- `find("AB")` gives the **index** where `"AB"` first starts (here 4). If the text is not found, `find()` gives `-1`.
- `count("1")` counts how many times `"1"` appears (here 2).
- `replace(" ", "-")` makes a new string in which every `" "` is replaced by `"-"`.

**Comparing strings.** The sign `==` *compares* two values. It gives `True` if they are equal and `False` if not. (Remember: one `=` attaches a name; two `==` compare.) String comparison is **case-sensitive**: a capital letter and a small letter are different characters.

```python
print("Delhi" == "Delhi")
print("Delhi" == "delhi")
print("Delhi".lower() == "delhi".lower())
```

```text
True
False
True
```

To compare text that people typed, first make both sides lower case (or both upper case), as in the last line.

*Preview:* the method `split()` cuts text into pieces at the spaces:

```python
print("MH 12 AB 1234".split())
```

```text
['MH', '12', 'AB', '1234']
```

The result, with square brackets, is a **list**. You will learn about lists in M01-L03. You do not need `split()` in this lesson.

### Step 5 -- f-strings: build tidy text
In M01-L01 you joined text with `+` and `str()`. An **f-string** is an easier way. Write the letter `f` directly before the opening quote. Inside the string, put a name in curly brackets `{ }`. Python replaces `{name}` with the value the name refers to, converted to text for you.

```python
vehicle = "MH12AB1234"
toll = 85
print(f"Vehicle {vehicle} paid Rs {toll}")
print(f"Vehicle {vehicle} paid Rs {toll:.2f}")
fuel_litres = 31.456
print(f"Fuel: {fuel_litres:.1f} litres")
print(f"The plate has {len(vehicle)} characters")
```

```text
Vehicle MH12AB1234 paid Rs 85
Vehicle MH12AB1234 paid Rs 85.00
Fuel: 31.5 litres
The plate has 10 characters
```

- `{vehicle}` and `{toll}` are replaced by the values. You do not need `str()`.
- `{toll:.2f}` shows the number with **exactly 2 decimal places**. Read `:.2f` as "format: 2 digits after the decimal point, as a fixed-point number". It also works for an `int` such as 85.
- `{fuel_litres:.1f}` shows one decimal place. Python **rounds** the shown value: 31.456 becomes `31.5`. The variable `fuel_litres` itself is not changed.
- Inside the curly brackets you can also write an expression, such as `len(vehicle)`.

If you forget the `f`, Python does not replace anything. The curly brackets are printed as they are:

```python
print("Vehicle {vehicle} paid Rs {toll}")    # the f is missing
```

```text
Vehicle {vehicle} paid Rs {toll}
```

## Exercises
Do these in the notebook. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (for example, you used `print(...)` instead of `name = ...`). When your answer is right, the check prints `Correct!`.

In every task: **use the variables; do not type the answer text yourself.** The check cannot always see how you got the answer, but the point of the task is to practise the tool.

### Warm-up
**Read a registration number.** The starter has `plate = "MH12AB1234"`. Using indexing or slicing on `plate`, create:

- `state_code`: the first two characters (`MH`)
- `district`: the two digits after the state code (`12`)
- `last_four`: the last four characters (`1234`)

Do not change `plate`. Look at the index table in the diagram first: at which index does each part start, and where does it stop?

### Practice

#### Practice 1 -- clean a city name
A form gave you `raw_city = "  pUNE "`, with spaces before and after and random capital letters. Create `clean_city`: the same name in lower case with no spaces at the start or end (`pune`). Do not change `raw_city`; the check tests that it is still `"  pUNE "`. Can you do it in one line?

#### Practice 2 -- a plate with spaces
Some people type the plate with spaces: `spaced_plate = "MH 12 AB 1234"`. Create:

- `compact`: the plate without any spaces (`MH12AB1234`). Which method replaces one piece of text with another? What can you replace a space with, to remove it?
- `from_maharashtra`: `True` if `compact` starts with `"MH"`, otherwise `False`. Use a method; do not type `True`.

### Challenge
**Print a tidy receipt line.** A shop program reads the price of one item from a form, so it arrives as text with extra spaces: `price_text = "  249.50 "`. The customer buys `count = 3` items (an `int`). Clean the text with `strip()`, turn it into a `float` (M01-L01), and compute `total` (the price of one item times `count`) in your code. Then build `receipt` with **one f-string** so that it is exactly the text:

```text
Total: Rs 748.50 for 3 items
```

Task rule: compute `total` from `price_text` and `count`, and use the variables `total` and `count` inside the f-string; do not type the numbers. Keep `price_text` and `count` as they are. Think first: Python prints `748.5`, but the receipt needs `748.50`. Which part of Step 5 shows a number with a fixed number of decimal places? ("Rs" is short for rupees.)

## Common mistakes

### Counting from 1
**What happens:** you want the first character and write `plate[1]`, which gives `"H"`. Or you want the last character of a 10-character string and write `plate[10]`, which stops with `IndexError: string index out of range`. **Why:** Python counts positions from 0. **Fix:** the first character is `plate[0]`. The last is `plate[len(plate) - 1]`, or more simply `plate[-1]`.

### Expecting the slice end to be included
**What happens:** `plate[0:1]` gives only `"M"`, not `"MH"`. **Why:** a slice `text[start:end]` stops **before** `end`. **Fix:** to get the characters at index 0 and 1, write `plate[0:2]` (or `plate[:2]`). A useful check: the slice has `end - start` characters.

### Expecting a method to change the string
**What happens:** you write `name.upper()` on its own line, and `name` is still in small letters. **Why:** strings are immutable. `upper()` returns a new string, and nothing keeps it. **Fix:** assign the result: `name = name.upper()`, or give it a new name, such as `clean_name = name.upper()`.

### Comparing text without making the case equal
**What happens:** `"Delhi" == "delhi"` is `False`, so a program says a city is not in its records. **Why:** comparison is case-sensitive; `"D"` and `"d"` are different characters. Extra spaces also make strings different: `"Delhi " == "Delhi"` is `False`. **Fix:** clean both sides first, for example with `.strip().lower()`.

### Forgetting the f
**What happens:** `print("Total: {total}")` prints the curly brackets and the word `total`, not the number. **Why:** without the `f` before the quote, it is a normal string, and Python does not replace anything. **Fix:** write `f"Total: {total}"`. The `f` goes directly before the opening quote, with no space.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
print('Python'[1:4])
```

<details><summary>Show answer</summary>

**Answer:** `yth`

Index 1 is the second character, y (Python counts from 0). The slice stops before index 4, so it takes the characters at index 1, 2 and 3: y, t and h. The o at index 4 is not included. A slice [1:4] always has 4 - 1 = 3 characters.

</details>

**Question 2.** What is 'chai'[-1]?

- **A.** 'c'
- **B.** 'i'
- **C.** 'a'
- **D.** an IndexError

<details><summary>Show answer</summary>

**Answer:** B. 'i'

Negative indices count from the end: -1 is the last character, so 'chai'[-1] is 'i'. 'c' is at index 0 (or -4). There is no error: -1 is a valid index for any string that is not empty.

</details>

**Question 3.** After the two lines s = 'hi' and s.upper(), what does s refer to?

- **A.** 'hi'
- **B.** 'HI'
- **C.** None
- **D.** an error is raised

<details><summary>Show answer</summary>

**Answer:** A. 'hi'

Strings are immutable: upper() returns a new string, 'HI', but nothing keeps it, so s still refers to 'hi'. To keep the capital letters, assign the result: s = s.upper().

</details>

**Question 4.** True or false: 'Delhi' == 'delhi' gives True.

<details><summary>Show answer</summary>

**Answer:** False

String comparison is case-sensitive: a capital D and a small d are different characters, so the result is False. To compare typed text, make both sides the same case first: 'Delhi'.lower() == 'delhi'.lower() is True.

</details>

**Question 5.** price = 3.5. Which line prints exactly Price: 3.50?

- **A.** print("Price: {price:.2f}")
- **B.** print(f"Price: {price:.2f}")
- **C.** print(f"Price: {price}")
- **D.** print(f"Price: {price:.2}")

<details><summary>Show answer</summary>

**Answer:** B. print(f"Price: {price:.2f}")

You need the f before the quote and :.2f inside the curly brackets. Without the f, the curly brackets are printed as they are. {price} alone prints 3.5, without the final zero. :.2 without the f means 2 significant digits, not 2 decimal places, so it prints 3.5.

</details>

## Go deeper
- [The Python Tutorial: An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. Read section 3.1.2 "Text": indexing, slicing, negative indices, why strings are immutable, and `len()`, with a helpful picture of indices *between* the characters. It moves faster than this lesson and links to the full list of string methods and to f-strings. Its examples start with `>>>`: type only the code after `>>>`.
- [Python for Everybody, Chapter 6: Strings](https://www.py4e.com/html3/06-strings) -- a free online book by Charles R. Severance (py4e.com); free to read, no account needed. Free to read is not the same as open for reuse: the book's source states a CC BY-NC-SA 3.0 licence (non-commercial), so we only link to it. Good sections to read now: "A string is a sequence", "String slices", "Strings are immutable", "String comparison", "String methods" and "Formatted String Literals". The sections "Looping and counting" and "Parsing strings" use loops, which come later in this course (M01-L05).

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
