---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M00-L01"
title: "How programs run and three ways to run code"
module: "M00"
objectives:
  - "You will be able to explain in plain words what happens when a program runs: instructions are carried out one at a time, top to bottom, and each produces output, a stored result or an error."
  - "You will be able to choose one of the three ways to follow a lesson (read only, the in-browser Python runner, or Google Colab / local Jupyter) and run a code cell, read its output and start again from the top."
  - "You will be able to complete an auto-checked exercise by replacing ... with an arithmetic expression, running the check cell, and using the error type and hint to correct a wrong answer."
duration_minutes: 60
difficulty: beginner
prerequisites: []
outcomes: ["OUT-M00-01"]
context_example: {region: global, description: "A cooking recipe: a program is a list of precise steps carried out in order; swapping two steps (bake before mixing) changes the result."}
resources: ["RES-PY4E-BOOK-CH01", "RES-JUPYTER-TRY"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# How programs run and three ways to run code

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m00-foundations/m00-l01-how-programs-run-and-setting-up-colab/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 60 minutes (less if you only read). Prerequisites: none. This is the first lesson of the course.*

## How to follow this lesson
Every lesson in this course can be followed in three ways. Choose the one that suits you. You can change your choice at any time.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. It needs no account and no installation: Python runs inside your web browser. You find it as the *Exercise runner* in the section **Try it in your browser**, below the exercises on the lesson page. It runs the exercises only: choose an exercise, type your answer in the box, press **Run** to see what it prints and **Check my answer** to check it. The first time you press Run, the browser downloads the Python *runtime* (the program that runs Python in your browser). This is several megabytes, so it may be slow on a weak or paid-per-megabyte connection. If that is a problem, choose option 1.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer. Jupyter is free notebook software; it needs Python installed on your computer.

The same choice as a table:

| Way to follow | Needs an account? | Needs an installation? | Can you run code? |
|---|---|---|---|
| 1. Read only | No | No | No (you read the real outputs) |
| 2. In-browser runner | No | No (downloads several MB on first use) | Yes, lessons with standard Python only |
| 3. Google Colab | Yes, a free Google account | No | Yes, every lesson |
| 3. Jupyter on your computer | No | Yes, Python and Jupyter | Yes, every lesson |

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to explain in plain words what happens when a program runs: instructions are carried out one at a time, top to bottom, and each produces output, a stored result or an error.
2. You will be able to choose one of the three ways to follow a lesson (read only, the in-browser Python runner, or Google Colab / local Jupyter) and run a code cell, read its output and start again from the top.
3. You will be able to complete an auto-checked exercise by replacing ... with an arithmetic expression, running the check cell, and using the error type and hint to correct a wrong answer.

## Why it matters
Think of a recipe for a cake:

1. Mix flour, eggs and sugar.
2. Pour the mixture into a tin.
3. Bake for 30 minutes.

Now swap steps 1 and 3. You bake an empty tin, and then you mix the ingredients. Every step is still correct on its own, but the order is wrong, so the result is wrong.

A **program** is like a recipe for a computer: a list of precise steps, called **instructions**, carried out in order. There is one big difference. A cook can guess what a recipe means. A computer cannot guess. It does exactly what is written, in exactly the order it is written.

Every machine-learning program in this course, from a small calculation to training a model, works this way. If you know how a program runs, you can read your results calmly, and you can find the problem when something goes wrong.

## Intuition first
When a program runs, the computer carries out **one instruction at a time, from top to bottom**. Each instruction produces one of three things:

- **output**: something shown to you, such as a number or a line of text;
- a **stored result**: a value that the computer remembers under a name, so a later instruction can use it;
- an **error**: a message saying that the computer cannot carry out this instruction. The program **stops** at that line. Nothing below it runs.

![Five lines of Python run from top to bottom. Lines 1 and 3 produce output, line 2 stores a result, line 4 produces an error, and line 5 never runs.](top-to-bottom.svg)

**Text description of the diagram.** Five instructions are drawn in a column, joined by downward arrows. Line 1, `print("Boil water")`, produces the output `Boil water`. Line 2, `cups = 2 * 3`, produces a stored result: the name `cups` now refers to 6. Line 3, `print(cups)`, produces the output `6`. Line 4, `print(cup)`, contains a typing mistake (`cup` instead of `cups`), so it produces an error, `NameError: name 'cup' is not defined`, and the program stops. Line 5, `print("Serve")`, is drawn with a dashed border because it never runs.

Notice line 4. A person would understand that `cup` means `cups`. The computer does not guess: `cup` is a different name, and no value was stored under it.

Making chai works the same way: boil water, add tea leaves, add milk and sugar, strain. If a step is missing (no water was boiled), you cannot go on. A program in the same situation stops with an error.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- choose your way and run your first cell
Choose one of the three ways from "How to follow this lesson". If you only read, go on reading: every output is shown below.

If you use a notebook (option 3), you will see **cells**. A *text cell* explains, like this paragraph. A *code cell* contains Python code. To run a code cell, click inside it and press **Shift + Enter** (hold the Shift key and press Enter). You can also click the **Run** button next to the cell; in Colab it is a round button with a triangle. The result appears in the **output area** directly below the cell. In the in-browser runner (option 2) there are no cells: you type into one box and press **Run**, and the output appears under the box.

Your first cell asks: how many hours are there in a week? A week has 7 days of 24 hours.

```python
print(7 * 24)
```

```text
168
```

`print()` is an instruction that shows a value in the output area. Python first works out `7 * 24` (the `*` sign means "times"), then shows the result. A pocket calculator gives the same answer. The difference: you can save the cell, change it and run it again at any time.

### Step 2 -- Python as a calculator
These signs work like a calculator's keys. They are called **operators**.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | add | `2 + 3` | 5 |
| `-` | subtract | `10 - 4` | 6 |
| `*` | multiply | `2 * 3` | 6 |
| `/` | divide | `7 / 2` | 3.5 |
| `**` | power ("to the power of") | `2 ** 3` | 8 (2 * 2 * 2) |

```python
print(2 + 3)
print(10 - 4)
print(2 * 3)
print(7 / 2)
print(2 ** 3)
```

```text
5
6
6
3.5
8
```

Each `print()` starts a new line. The five lines ran **from top to bottom**, so the outputs appear in the same order.

As in school maths, Python does `*` and `/` before `+` and `-`. **Brackets** `( )` change the order: the part inside brackets is worked out first. (Lesson M00-L02 practises this in detail.)

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
```

```text
14
20
```

### Step 3 -- order matters
A recipe as a program. Each line prints one step.

```python
print("1. Boil water")
print("2. Add tea leaves")
print("3. Add milk and sugar")
print("4. Strain into a cup")
```

```text
1. Boil water
2. Add tea leaves
3. Add milk and sugar
4. Strain into a cup
```

If you swapped two lines, the steps would be printed in the new order. The computer never rearranges your instructions to make them "make sense".

### Step 4 -- store a result under a name
An instruction can also **store** a result instead of showing it:

```python
hours_in_week = 7 * 24
print(hours_in_week)
```

```text
168
```

Read the first line as: "work out `7 * 24`, and remember the result under the name `hours_in_week`". The first line shows nothing. The second line shows the stored value. A later cell can use the name again:

```python
print(hours_in_week * 4)
```

```text
672
```

That is the number of hours in 4 weeks. You will learn much more about names (called *variables*) in lesson M01-L01. For now, one rule is enough: **a name must be created before it is used**.

### Step 5 -- what a cell shows by itself
In a notebook, a code cell shows the value of its **last line** automatically, even without `print()`. (The in-browser runner does not do this; there, use `print()`.) Earlier lines are worked out, but not shown:

```python
2 + 3
10 * 2
```

```text
20
```

Only `20` appears. `2 + 3` was worked out, but not shown. If you want to see both values, use `print()` for each one:

```python
print(2 + 3)
print(10 * 2)
```

```text
5
20
```

### Step 6 -- run cells in order, and start again from the top
Cells run only when you run them, in the order you run them. Suppose a cell uses a name that no earlier cell has created yet:

```python
print(minutes_in_hour * 60)
```

```text
NameError: name 'minutes_in_hour' is not defined
```

A **NameError** means: "I do not know this name." This happens when you run a later cell before an earlier one, or when you make a typing mistake in a name.

The safe reset is to **restart and run all**: Python forgets every stored name, then runs every cell again from the top, in order.

- In Colab: open the **Runtime** menu and choose the option to restart and run all cells.
- In Jupyter: open the **Kernel** menu and choose the option to restart and run all cells.
- In the in-browser runner, every Run starts fresh, so there is nothing to restart; press **Reset to starter code** to start an exercise again.
- If you cannot find the notebook menus: run every cell again yourself, one by one, from the top.

### Step 7 -- read an error calmly
Errors are normal. Every programmer sees many of them every day. An error message is not a sign that you broke the computer; it is Python telling you which instruction it could not carry out.

Here a closing bracket `)` is missing on the first line:

```python
print(7 * 24
print("done")
```

Python prints several lines. The last line is the important one:

```text
SyntaxError: '(' was never closed
```

A **SyntaxError** means "Python cannot read this code": something is written in a way Python does not understand. *Syntax* means the rules for writing code. With a SyntaxError, **no line of the cell runs**, not even the correct ones. The fix is to add the missing `)`, then run the cell again. (If the broken line is the last line of its cell, a notebook may show a different last line, such as `_IncompleteInputError: incomplete input`. It means the same thing: something was opened and never closed.)

How to read any error message:
1. Read the **last line** first. It starts with the type of error, then a short explanation.
2. The lines above it show *where* the problem is. A `^` mark often points near it.
3. Fix the code, then run the cell again.

In the notebook, this broken code is written as comments (lines that start with `#`, which Python ignores), so the notebook still runs from top to bottom. Remove the `#` signs if you want to see the error yourself, then put them back.

### Step 8 -- how the exercises work
Every lesson has exercises with an **automatic check**. An exercise has two cells:

- **Your cell** (the starter). It contains `...` (three dots). The three dots mark a gap that you fill in. Python accepts `...` without an error, so the cell runs, but the answer is not there yet.
- **The check cell.** It compares your answer with the correct one. You do not need to change it, or understand all of it yet.

For example, an exercise might start like this:

```python
answer = ...
```

You replace `...` with your answer, for example an arithmetic expression such as `7 * 24`. The name `answer` is the name the check looks for, so keep it exactly as it is.

Here is a check at work. Suppose someone added instead of multiplying:

```python
demo_answer = 7 + 24
assert demo_answer == 168, "Not yet. Hint: a week has 7 days of 24 hours each. Multiply with *, do not add."
```

```text
AssertionError: Not yet. Hint: a week has 7 days of 24 hours each. Multiply with *, do not add.
```

`assert` means "make sure this is true". The `==` sign means "is equal to?". If the answer is wrong, the check stops with an **AssertionError**. The last line starts with `AssertionError: Not yet. Hint:` and then gives a hint. With the right answer, the check prints `Correct!`. (In the in-browser runner, **Check my answer** runs your code and the check together and shows `Not yet. Hint: ...` or `Correct!`.)

```python
demo_answer = 7 * 24
assert demo_answer == 168, "Not yet. Hint: a week has 7 days of 24 hours each. Multiply with *, do not add."
print("Correct!")
```

```text
Correct!
```

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). If you only read, work out each answer on paper first; the task text says exactly what the check looks for.

**In the notebook.** For each exercise: replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. You do **not** need to restart the notebook. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the name exactly as the starter shows it, for example `answer = ...`). If you see `SyntaxError`, look for a missing bracket in your own cell. When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so put all your lines in the box. You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**Hours in a week.** Run the starter code once as it is (the starter cell in the notebook, or **Run** in the runner). Then replace the `...` in `answer = ...` with an arithmetic expression for the number of hours in a week (7 days of 24 hours). Run your code, then run the check.

### Practice
**Predict the last line.** The starter cell is already written. It prints `2 + 3`, then `2 * 3`, then `2 ** 3`. **Before you run it**, predict the last value it prints. Write your prediction in `last_value = ...`. Then run the code and see whether you were right. Then run the check.

### Challenge
**Tickets with a booking fee.** A group of 4 friends buys concert tickets. Each ticket costs 120. A booking fee of 15 is added **per person**. Write **one** expression for the total cost in `total = ...`. Think first: what does one person pay? A check hint will help you if the order of operations gives the wrong total.

## Common mistakes

### Expecting the computer to understand what you mean
**What happens:** you forget a closing bracket, as in Step 7, and the whole cell stops with `SyntaxError: '(' was never closed`. Or you type `cup` instead of `cups` and get a `NameError`. **Why:** the computer follows exactly what is written. It does not guess. **Fix:** read the last line of the error, compare your code with the example character by character (brackets, spelling, capital letters), fix it, and run the cell again.

### Running cells in any order
**What happens:** you run a cell further down first, and it stops with `NameError: name '...' is not defined`. Or you change an early cell and forget to re-run the cells below it, so they still show old results. **Why:** cells run only when you run them, in the order you run them. **Fix:** run the cells from top to bottom. If you are unsure what has run, restart and run all (Step 6).

### Thinking an error means you broke something
**What happens:** a red or boxed error message appears and you stop, worried that something is damaged. **Why:** an error message is a normal, harmless message. Nothing is broken; Python only says it could not carry out one instruction. **Fix:** read the last line calmly. It names the type of error (such as `SyntaxError`, `NameError` or `AssertionError`) and the problem. Fix that one thing and run the cell again.

### Believing you need an account or an installation to learn
**What happens:** you skip the course because you have no Google account or cannot install software. **Why:** many courses start with "install this" or "sign in here". This one does not. **Fix:** every lesson can be read without an account or an installation (option 1), and lessons that use only standard Python can be run in your browser (option 2). Colab and local Jupyter are optional.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A notebook has two cells. Cell 1 is `price = 120`. Cell 2 is `print(price * 4)`. You run cell 2 first, before cell 1. What happens?

- **A.** It prints 480.
- **B.** It stops with `NameError: name 'price' is not defined`.
- **C.** It prints 0.
- **D.** Python notices the problem and runs cell 1 first by itself.

<details><summary>Show answer</summary>

**Answer:** B. It stops with `NameError: name 'price' is not defined`.

Cells run only when you run them, in the order you run them. When cell 2 runs, the name `price` has not been created yet, so Python stops with a NameError. Python does not run earlier cells for you, and it does not guess a value such as 0. Fix: run cell 1, then cell 2 -- or restart and run all cells from the top.

</details>

**Question 2.** What does this code print?

```python
print(1 + 1)
print(3 * 3)
```

<details><summary>Show answer</summary>

**Answer:**

```text
2
9
```

The two lines run from top to bottom. The first prints 2. The second prints 9, on a new line, because each `print()` starts a new line.

</details>

**Question 3.** Which way of following a lesson needs no account and no installation, but still lets you run code?

- **A.** Reading the lesson page only
- **B.** The in-browser Python runner
- **C.** Google Colab
- **D.** Jupyter on your own computer

<details><summary>Show answer</summary>

**Answer:** B. The in-browser Python runner

The in-browser runner needs no account and no installation; it works for lessons that use only standard Python. Reading only also needs neither, but you do not run code. Google Colab needs a free Google account, and local Jupyter needs Python installed on your computer.

</details>

**Question 4.** A cell shows this error message. Which line tells you what the problem is?

```text
  Cell In[3], line 1
    print(7 * 24
         ^
SyntaxError: '(' was never closed
```

- **A.** The first line, `Cell In[3], line 1`
- **B.** The line with the `^` mark
- **C.** The last line, `SyntaxError: '(' was never closed`
- **D.** None of them: the message means the computer is broken

<details><summary>Show answer</summary>

**Answer:** C. The last line, `SyntaxError: '(' was never closed`

Read the last line first: it names the type of error (SyntaxError: Python cannot read the code) and the problem (an opening bracket was never closed). The first line only says where the problem is, and the `^` mark points near it. An error message is a normal, harmless message; nothing is broken.

</details>

**Question 5.** True or false: after a check cell shows an AssertionError, you must restart the whole notebook before you can try again.

<details><summary>Show answer</summary>

**Answer:** False

An AssertionError in a check cell only means "not yet". Read the hint on the last line, change your answer in your own cell, run your cell again, then run the check cell again. A restart is only needed if things get confusing.

</details>

## Go deeper
- [Python for Everybody, Chapter 1: Why should you learn to write programs?](https://www.py4e.com/html3/01-intro) -- a free online book by Charles R. Severance (py4e.com); free to read, no account needed. Free to read is not the same as open for reuse: the book's source states a CC BY-NC-SA 3.0 licence (non-commercial), so we only link to it. A gentle chapter on what programs are and how a computer runs them. Its later sections use some code that this course explains later; you can skim those.
- [Try Jupyter](https://jupyter.org/try) -- Project Jupyter; free, no account and no installation needed. A page of interactive demos, including JupyterLab running entirely in your web browser (JupyterLite). Use it to practise running cells in a real notebook. Like our runner, it downloads its software into the browser the first time, so it can be slow on a weak connection. Files you create there are kept only in your browser, so download anything you want to keep.
