---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M01-L05"
title: "Conditionals and loops"
module: "M01"
objectives:
  - "You will be able to write if / elif / else statements with comparison operators and and / or / not to choose between actions, ordering the conditions correctly."
  - "You will be able to write for loops over lists, strings, range() and dict.items() that build up a result such as a count, a total or a new list."
  - "You will be able to write a while loop with a stopping condition that is guaranteed to become false, use break where it helps, and explain how an infinite loop happens."
duration_minutes: 85
difficulty: beginner
prerequisites: ["M01-L04"]
outcomes: ["OUT-M01-03"]
context_example: {region: india, description: "A slab-based electricity bill (synthetic rates, not a real tariff): the first 100 units at one price, units above that at a higher price."}
resources: ["RES-PYDOCS-TUTORIAL-CONTROLFLOW", "RES-PY4E-BOOK-CH03", "RES-PY4E-BOOK-CH05"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Conditionals and loops

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m01-python-fundamentals/m01-l05-conditionals-and-loops/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 85 minutes (less if you only read). Prerequisites: M01-L04 (dictionaries and sets) and the lessons before it.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first two.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python, like this one. It needs no account and runs entirely in your browser. The first time you press Run, it downloads the Python runtime (the program that runs Python in your browser; several megabytes), so it may be slow on a weak connection. It stops any code that runs for longer than a few seconds, which protects you from an endless loop.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python installed).

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to write if / elif / else statements with comparison operators and and / or / not to choose between actions, ordering the conditions correctly.
2. You will be able to write for loops over lists, strings, range() and dict.items() that build up a result such as a count, a total or a new list.
3. You will be able to write a while loop with a stopping condition that is guaranteed to become false, use break where it helps, and explain how an infinite loop happens.

## Why it matters
Many electricity companies charge by *slabs*. In our example (synthetic rates, not a real tariff), the first 100 units cost 4 rupees each, and every unit above 100 costs 6 rupees. So "how much is my bill?" has no single formula. The answer depends on a question: did this home use more than 100 units?

Now imagine a block of flats with 40 homes, or a month of daily meter readings. You do not want to write the same calculation 40 times. You want to write it once and let the computer *repeat* it for every home or every day.

Programs need these two abilities all the time: to **decide** (do this or that, depending on a condition) and to **repeat** (do this for every item, or until something happens). Every data lesson later in the course uses both: cleaning one row at a time, counting the rows that match a rule, training a model round after round until it is good enough.

## Intuition first
A **condition** is a question whose answer is `True` or `False` (a `bool`, from M01-L01). `units > 100` is a condition. Python works it out and gets `True` or `False`.

**Deciding.** An `if` statement says: "if this condition is true, run these lines". You can add more questions with `elif` (short for "else if") and a final `else` for "none of the above". Python asks the questions **from the top, in order**, and runs **only the first branch whose answer is yes**. Then it skips the rest of the chain. This is why the order of the questions matters.

**Repeating.** A **loop** runs the same lines many times. Python has two kinds:

- A **`for` loop** goes through a collection one item at a time: every number in a list, every character in a string, every key and value in a dictionary. It stops by itself when the items run out.
- A **`while` loop** repeats *as long as* a condition is true. It stops only when the condition becomes false, so something inside the loop must move it towards false. If nothing does, the loop never stops: an *infinite loop*.

The lines that belong to an `if` or a loop are its **body**. Python knows which lines are in the body by their **indentation**: the spaces at the start of the line. This course always uses 4 spaces per level.

![Two flowcharts. Left: a chain of two questions, units above 300 and units above 100, each with a yes branch to a bill formula, and a final else branch; the first yes wins. Right: a loop that asks whether there is another item or the condition is true, runs the body and goes back to the question, or leaves the loop.](decisions-and-loops.svg)

**Text description of the diagram.** The left flowchart shows an `if` / `elif` / `else` chain for a slab bill:

1. Ask the first question: "is `units > 300`?" If yes, use the top-slab formula and leave the chain.
2. If no, ask the second question: "is `units > 100`?" If yes, use the middle-slab formula and leave the chain.
3. If no, the `else` branch uses the lowest-slab formula.
4. Exactly one branch runs. The program then continues with the first line after the chain.

The right flowchart shows a loop:

1. Ask the loop's question. For a `for` loop: "is there another item?" For a `while` loop: "is the condition still true?"
2. If yes, run the body (the indented lines), then go back to step 1.
3. If no, leave the loop and continue with the first line after it.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- conditions give True or False
A **comparison operator** compares two values and gives a `bool`. Python has six: `==` (equal to), `!=` (not equal to), `<` (less than), `<=` (less than or equal to), `>` (greater than) and `>=` (greater than or equal to). Note the **double** `==`: a single `=` is assignment (M01-L01), not a comparison.

```python
units = 130
print(units > 100, units == 130, units != 130, units <= 100)
```

```text
True True False False
```

Three **Boolean operators** combine conditions:

- `a and b` is True only when **both** are True.
- `a or b` is True when **at least one** is True.
- `not a` turns True into False and False into True.

```python
is_weekend = True
units = 130
print(units > 100 and is_weekend)
print(units > 200 or is_weekend)
print(not is_weekend)
```

```text
True
True
False
```

In the second line, `units > 200` is False, but `is_weekend` is True, so `or` gives True.

### Step 2 -- if / else: the two-slab bill
The first 100 units cost 4 rupees each; units above 100 cost 6 rupees each (synthetic rates).

```python
units = 130
if units <= 100:
    bill = units * 4
else:
    bill = 100 * 4 + (units - 100) * 6
print("Units:", units, "Bill:", bill, "rupees")
```

```text
Units: 130 Bill: 580 rupees
```

How to read it:

- The `if` line ends with a **colon** `:`. The colon says "a body comes next".
- The body is **indented** by 4 spaces. Only the indented lines belong to the branch.
- `130 <= 100` is False, so Python skips the `if` body and runs the `else` body: `100 * 4 + 30 * 6`, which is `400 + 180 = 580`.
- `print(...)` is not indented, so it is not part of either branch. It runs in both cases.

**Hearing indentation with a screen reader.** Indentation is part of the code's meaning, so it must not be skipped. Many screen readers can announce it; in NVDA, for example, turn on line indentation reporting in the Document Formatting settings. Each level in this course is exactly 4 spaces.

### Step 3 -- if / elif / else: order matters
Now add a third slab: units above 300 cost 8 rupees each.

```python
units = 350
if units > 300:
    bill = 100 * 4 + 200 * 6 + (units - 300) * 8
elif units > 100:
    bill = 100 * 4 + (units - 100) * 6
else:
    bill = units * 4
print("Units:", units, "Bill:", bill, "rupees")
```

```text
Units: 350 Bill: 2000 rupees
```

The biggest slab is tested first. If `units > 100` came first, a home with 350 units would match it and get the wrong formula, because **the first true branch wins**.

Here is the same mistake with grades. The bands are: A for 90 or more, B for 75 or more, C for 50 or more, otherwise "fail".

```python
score = 95
if score >= 50:
    grade = "C"
elif score >= 75:
    grade = "B"
elif score >= 90:
    grade = "A"
else:
    grade = "fail"
print("Wrong order:", grade)
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 50:
    grade = "C"
else:
    grade = "fail"
print("Right order:", grade)
```

```text
Wrong order: C
Right order: A
```

With the wrong order, `95 >= 50` is already true, so the chain stops at "C". **Rule:** when bands overlap like this, test the strictest condition first.

### Step 4 -- a for loop with an accumulator
A week of daily meter readings, in units:

```python
daily_units = [12, 9, 15, 11, 8, 14, 10]
total = 0
day = 0
print("day units total")
for u in daily_units:
    day = day + 1
    total = total + u
    print(day, u, total)
print("Week total:", total)
```

```text
day units total
1 12 12
2 9 21
3 15 36
4 11 47
5 8 55
6 14 69
7 10 79
Week total: 79
```

`for u in daily_units:` means "for each item in the list, call it `u` and run the body". On the first round `u` is 12, on the second 9, and so on. The printed table is a **trace**: one line per round, showing the values at that moment.

`total` is an **accumulator**: a variable that collects a result round by round. The pattern always has three parts:

1. **Before** the loop, start the accumulator: `total = 0` (or `count = 0`, or `result = []` for a new list).
2. **Inside** the loop, update it: `total = total + u`.
3. **After** the loop, use it: `print("Week total:", total)`.

### Step 5 -- loops over strings, range() and dict.items()
**A string** is a sequence of characters (M01-L02), so a for loop visits each character. Here we count the digits in a meter ID. `ch in "0123456789"` is True when the character is one of the ten digits.

```python
meter_id = "MH-0042-7"
digits = 0
for ch in meter_id:
    if ch in "0123456789":
        digits = digits + 1
print("Digits:", digits)
```

```text
Digits: 5
```

Notice the `if` inside the loop: its body is indented **twice** (8 spaces).

**`range()`** produces a run of whole numbers. `range(5)` gives 0, 1, 2, 3, 4. `range(2, 8)` starts at 2 and stops **before** 8, like the end of a slice. `list()` turns a range into a list so that you can print it.

```python
print(list(range(5)))
print(list(range(2, 8)))
for month in range(1, 4):
    print("Month", month)
```

```text
[0, 1, 2, 3, 4]
[2, 3, 4, 5, 6, 7]
Month 1
Month 2
Month 3
```

**`dict.items()`** (M01-L04) gives each key together with its value. In a for loop, you can *unpack* the pair into two names, as you unpacked tuples in M01-L03. Here we build a **new list** of the flats whose bill is above 500 rupees:

```python
bills = {"Flat 1": 420, "Flat 2": 615, "Flat 3": 380, "Flat 4": 702}
high = []
for flat, amount in bills.items():
    if amount > 500:
        high.append(flat)
print("Above 500:", high)
print("How many:", len(high))
```

```text
Above 500: ['Flat 2', 'Flat 4']
How many: 2
```

The accumulator here is the empty list `high = []`, filled with `append()`.

*Preview, not needed in this course yet:* Python also has a one-line form for building a list, a *list comprehension*: `[flat for flat, amount in bills.items() if amount > 500]`. It gives the same list. Use the full loop until it feels easy.

### Step 6 -- while loops, break and continue
A prepaid meter has 100 rupees of credit. One day of electricity costs 18 rupees. For how many full days does the credit last?

```python
credit = 100
cost_per_day = 18
days = 0
print("days credit")
while credit >= cost_per_day:
    credit = credit - cost_per_day
    days = days + 1
    print(days, credit)
print("Full days:", days, "Left over:", credit)
```

```text
days credit
1 82
2 64
3 46
4 28
5 10
Full days: 5 Left over: 10
```

Before each round, Python checks `credit >= cost_per_day`. The body **lowers** `credit` every round, so the condition must become false at some point: after round 5, `10 >= 18` is False and the loop stops. **Ask this question about every while loop you write: which line in the body moves the condition towards false?**

**`break`** leaves a loop at once, even if items or rounds remain. It is useful when you are searching and have found what you want:

```python
daily_units = [12, 9, 15, 11, 8, 14, 10]
day = 0
for u in daily_units:
    day = day + 1
    if u > 14:
        print("First day above 14 units: day", day, "with", u, "units")
        break
```

```text
First day above 14 units: day 3 with 15 units
```

**`continue`** skips the rest of the body for this round only, and goes on with the next round. Here a reading of 0 means "the meter was not read", so we skip it:

```python
readings = [12, 0, 15, 0, 8]
total = 0
for r in readings:
    if r == 0:
        continue
    total = total + r
print("Total of real readings:", total)
```

```text
Total of real readings: 35
```

### Step 7 -- how an infinite loop happens
This loop has a bug: the body never changes `credit`, so `credit >= 18` stays True forever. To keep the demonstration safe, we added a **safety limit**: a second counter, `rounds`, and a `break` after 5 rounds.

```python
credit = 100
days = 0
rounds = 0
while credit >= 18:
    days = days + 1          # bug: credit never changes
    rounds = rounds + 1
    if rounds == 5:
        print("Safety stop after", rounds, "rounds; credit is still", credit)
        break
```

```text
Safety stop after 5 rounds; credit is still 100
```

Without the safety limit, this loop would run until you stop it. If that happens to you: in Jupyter, press the *Stop* (interrupt) button or use *Kernel > Interrupt*; in Colab, press the stop button next to the cell or use *Runtime > Interrupt execution*. The in-browser runner stops your code by itself after a few seconds. Then fix the loop so that the body moves the condition towards false.

## Exercises
Do these in the notebook (or in the in-browser runner). Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name. If your own cell shows `IndentationError`, check that every body line under an `if`, `else`, `for` or `while` is indented by 4 spaces. When your answer is right, the check prints `Correct!`.

### Warm-up
**Slab electricity bill.** A home used `units = 250`. The first `slab_limit = 100` units cost `low_rate = 3` rupees each, and every unit above that costs `high_rate = 5` rupees each (synthetic rates). Use `if` / `else` to compute `bill`: if `units` is at most `slab_limit`, every unit is charged at `low_rate`; otherwise the first 100 units are charged at `low_rate` and the rest at `high_rate`. Use the variables; do not type the answer.

### Practice
**Count the passes.** The starter has `scores = [72, 45, 90, 38, 50, 81, 49, 66]`. A score of 50 or more is a pass. Write a for loop that builds two results:

- `passed`: how many scores are passes (start from `passed = 0`)
- `passed_scores`: a new list of the passing scores, in their original order (start from `passed_scores = []`)

Do not change `scores`. Look carefully at the score of exactly 50.

### Challenge
**Months to a savings target.** You start with `balance = 0` and save `saving_per_month = 1500` rupees at the end of every month. Your target is `target = 10000`. Write a `while` loop that adds one month's saving per round and counts the rounds in `months`, and stops as soon as `balance` has reached the target or more. After the loop, `months` and `balance` must hold the final values. Before you run it, ask yourself: which line makes the condition become false? (If you make a mistake and the loop never stops, interrupt it as described in Step 7. The in-browser runner stops it by itself.)

## Common mistakes

### Using `=` instead of `==` in a condition
**What happens:** `if units = 100:` stops with `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`. **Why:** a single `=` is assignment: it attaches a name to a value. A condition needs a comparison. **Fix:** use `==` to ask "is it equal to?": `if units == 100:`. (Ignore `:=` in the message; it is an advanced form this course does not use.)

### Putting the loose condition first in an elif chain
**What happens:** a score of 95 gets "C" instead of "A". **Why:** Python runs only the first branch whose condition is true, and `95 >= 50` is true before `95 >= 90` is ever tested. **Fix:** when bands overlap, test the strictest condition first: `>= 90`, then `>= 75`, then `>= 50`, then `else`. Test your chain with one value from each band.

### Expecting `range(1, 5)` to include 5
**What happens:** a loop over `range(1, 5)` stops at 4. **Why:** the end of a range is excluded, exactly like the end of a slice. **Fix:** to include the last number, add 1 to the end: `range(1, 6)` gives 1, 2, 3, 4, 5.

### Resetting the accumulator inside the loop
**What happens:** a total ends as only the last value. **Why:** if `total = 0` is indented under the `for` line, it runs on every round and throws away the old total. **Fix:** start the accumulator once, *before* the loop, with no indentation. Print a trace (one line per round) if you are not sure what happens.

### Writing a while loop whose condition never changes
**What happens:** the cell never finishes; the notebook seems frozen. **Why:** nothing in the body moves the condition towards false (or it jumps over the stopping value, as `n != 0` does when `n` goes 5, 3, 1, -1, ...). **Fix:** interrupt the cell (Step 7). Then make sure one line in the body changes the variable in the condition, in the direction that ends the loop, and prefer `<`, `>`, `<=`, `>=` over `!=` in while conditions.

Also remember that **indentation is not decoration**: it decides which lines belong to an `if` or a loop. A line indented by mistake runs on every round; a line not indented runs only once.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A grading program checks `if score >= 50:` (grade "C"), then `elif score >= 75:` (grade "B"), then `elif score >= 90:` (grade "A"), then `else:` ("fail"). Which grade does `score = 95` get?

- **A.** grade A
- **B.** grade B
- **C.** grade C
- **D.** fail

<details><summary>Show answer</summary>

**Answer:** C. grade C

Python tests the conditions from the top and runs only the first branch whose condition is true. `95 >= 50` is already true, so the grade is "C" and the other branches are never tested. Grade A is wrong because the `>= 90` test is never reached. To fix the program, test the highest band first: `>= 90`, then `>= 75`, then `>= 50`.

</details>

**Question 2.** What does this code print?

```python
print(list(range(1, 5)))
```

<details><summary>Show answer</summary>

**Answer:** `[1, 2, 3, 4]`

`range(1, 5)` starts at 1 and stops *before* 5, so 5 is not included, just as the end of a slice is not included. `list()` turns the range into a list so that `print()` shows every number. For the numbers 1 to 5, write `range(1, 6)`.

</details>

**Question 3.** This code should add up a list, but it prints only the last value: `for x in values:` with the indented body `total = 0` and then `total = total + x`, followed by `print(total)`. What is wrong?

- **A.** `total = 0` is inside the loop, so the total is reset to 0 on every round
- **B.** `range()` is missing, so the loop cannot see the items
- **C.** `+` cannot add numbers inside a loop
- **D.** a for loop cannot change a variable; it must be a while loop

<details><summary>Show answer</summary>

**Answer:** A. `total = 0` is inside the loop, so the total is reset to 0 on every round

The line `total = 0` is indented, so it belongs to the loop body and runs on every round: each round throws away the old total. Move `total = 0` above the `for` line (no indentation) so it runs once, before the loop. A for loop can loop over a list directly without `range()`, and `+` works normally inside loops.

</details>

**Question 4.** Each loop starts with `n = 5`. Which loop stops?

- **A.** `while n > 0:` with the body `n = n + 1`
- **B.** `while n > 0:` with the body `n = n - 1`
- **C.** `while n != 0:` with the body `n = n - 2`
- **D.** `while n > 0:` with the body `print(n)`

<details><summary>Show answer</summary>

**Answer:** B. `while n > 0:` with the body `n = n - 1`

Only B moves `n` towards making the condition false: 5, 4, 3, 2, 1, 0, and then `0 > 0` is False. A moves `n` away (6, 7, 8, ...). C changes `n` but jumps over 0 (5, 3, 1, -1, ...), so `n != 0` stays true forever. D never changes `n` at all. A, C and D are infinite loops.

</details>

**Question 5.** What is the value of `not (3 > 2 and 1 > 2)`?

- **A.** True
- **B.** False
- **C.** an error, because `not` needs a variable
- **D.** None

<details><summary>Show answer</summary>

**Answer:** A. True

Work from the inside out. `3 > 2` is True and `1 > 2` is False. `and` is True only when both sides are True, so `True and False` is False. `not` turns False into True. `not` works on any True/False value, not only on variables.

</details>


## Go deeper
- [The Python Tutorial: More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. Read the sections on `if`, `for`, `range()`, and `break` and `continue`. The rest of the page (functions and `match`) goes beyond this lesson; functions come in M01-L06. Its examples start with `>>>`: type only the code after `>>>`.
- [Python for Everybody, Chapter 3: Conditional execution](https://www.py4e.com/html3/03-conditional) -- a free online book by Charles R. Severance (py4e.com); free to read, no account needed. Free to read is not the same as open for reuse: the book's source states a CC BY-NC-SA 3.0 licence (non-commercial), so we only link to it. A slow, friendly explanation of conditions and `if` / `elif` / `else`. Its last sections cover `try` / `except`, which you will meet in M01-L07; you can skip them for now.
- [Python for Everybody, Chapter 5: Iteration](https://www.py4e.com/html3/05-iterations) -- same book, author and licence (link only). More while and for loops, with counting, totals and finding the largest value.
