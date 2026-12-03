---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M01-L03"
title: "Lists and tuples"
module: "M01"
objectives:
  - "You will be able to create a list, read and slice its items by position, and change it with item assignment, append, insert and remove."
  - "You will be able to answer questions about a list of numbers with len, sum, min, max, sorted and the in operator."
  - "You will be able to explain the difference between a mutable list and an immutable tuple, unpack a tuple into variables, and predict what happens after b = a compared with b = a.copy()."
duration_minutes: 80
difficulty: beginner
prerequisites: ["M01-L02"]
outcomes: ["OUT-M01-02"]
context_example: {region: global, description: "A week of daily step counts from a fitness tracker (synthetic): one list of seven whole numbers to update, summarise and sort."}
resources: ["RES-PYDOCS-TUTORIAL-DATASTRUCTURES", "RES-PY4E-BOOK-CH08", "RES-PY4E-BOOK-CH10"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Lists and tuples

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m01-python-fundamentals/m01-l03-lists-and-tuples/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M01-L02 (strings), which builds on M01-L01 (variables and data types).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python, like this one. It needs no account and runs entirely in your browser. The first time you press Run, it downloads the Python runtime (the program that runs Python in your browser; several megabytes), so it may be slow on a weak connection. It does not work in the offline copy of the course; there, use option 1 or 3.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python installed).

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to create a list, read and slice its items by position, and change it with item assignment, append, insert and remove.
2. You will be able to answer questions about a list of numbers with len, sum, min, max, sorted and the in operator.
3. You will be able to explain the difference between a mutable list and an immutable tuple, unpack a tuple into variables, and predict what happens after b = a compared with b = a.copy().

## Why it matters
A fitness tracker counts your steps every day. After one week you have seven numbers. With what you know so far, you would need seven variables: `monday_steps`, `tuesday_steps`, and so on. To find the best day, you would compare them one by one. For a year you would need 365 variables. That does not work.

A **list** solves this. It keeps many values in order, under **one** name. Python can then answer questions about all of them at once: how many days, the total, the best day, the average.

Lists are everywhere in data work. A column in a table of data, the pixels of an image and the words of a sentence are all sequences of values. In this lesson the step counts are invented (synthetic), so you can practise without anyone's personal data.

## Intuition first
A **list** is a value that holds other values, called **items**, in a fixed order. You write it with square brackets and commas: `[6500, 7200, 4800]`.

Much of what you learned about strings in M01-L02 works for lists too. Each item has an **index**, counting from 0. Negative indices count from the end. Slices such as `steps[1:3]` work the same way.

There is one big difference. A string is immutable: it cannot be changed. A list is **mutable**: you *can* change it. You can replace an item, add items and remove items, and it is still the same list.

This is where the name-tag model from M01-L01 really helps. A name is a tag that points to a value. Two tags can point at the **same** list. If you change the list through one name, the other name sees the change too, because there is only one list. Two names for one value are called **aliases**. If you want two separate lists, you must make a **copy**.

![Left: two name tags, week and same, both with arrows to one list [6500, 7300, 4800, 9100]. Right: the name tag saved points to a second, separate list [6500, 7300, 4800, 9100], made with week.copy().](aliasing.svg)

**Text description of the diagram.** The diagram has two parts. On the left, under the heading `same = week`, two name tags, `week` and `same`, each have an arrow to one and the same list box containing `[6500, 7300, 4800, 9100]`. A note says: one list, two names; a change through `same` is seen through `week`. On the right, under the heading `saved = week.copy()`, the tag `week` points to one list box and the tag `saved` points to a different list box. Both boxes contain the same numbers, but they are two separate lists; changing one does not change the other.

Python also has a value like a list that cannot be changed: the **tuple**. A tuple is written with round brackets: `(-1.29, 36.82)`. It suits a small fixed record, such as a location, where the values belong together and should not change by accident.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- create a list and read it
Here are five days of step counts, Monday to Friday. Indexing and slicing work as for strings.

```python
steps = [6500, 7200, 4800, 9100, 10400]   # Monday to Friday (invented values)
print(steps)
print(len(steps))
print(steps[0], steps[-1])
print(steps[1:3])
print(type(steps))
```

```text
[6500, 7200, 4800, 9100, 10400]
5
6500 10400
[7200, 4800]
<class 'list'>
```

- `len(steps)` is the number of items: 5.
- `steps[0]` is the first item (Monday) and `steps[-1]` the last (Friday).
- `steps[1:3]` is a new list with the items at index 1 and 2. As with strings, the end index is not included.
- The type of a list is `list`.

The list has 5 items, so the last index is 4. Asking for index 5 stops with an error. Python prints several lines; the last line is the important one:

```python
steps[5]
```

```text
IndexError: list index out of range
```

In the notebook this line is a comment (it starts with `#`), so the notebook still runs from top to bottom.

### Step 2 -- change a list
A list is mutable, so you can change it in place: the same list, with new contents.

- **Item assignment**: `steps[1] = 7300` puts a new value at index 1.
- **`append(value)`**: adds one item at the end.

```python
steps[1] = 7300          # correct Tuesday's value
steps.append(12000)      # add Saturday at the end
print(steps)
```

```text
[6500, 7300, 4800, 9100, 10400, 12000]
```

- **`insert(index, value)`**: puts a new item at that index; the items after it move one place to the right. Lists can hold text too:

```python
days = ["Mon", "Tue", "Thu"]
days.insert(2, "Wed")    # put "Wed" at index 2
print(days)
```

```text
['Mon', 'Tue', 'Wed', 'Thu']
```

- **`remove(value)`**: removes the **first** item that is equal to the value.

```python
steps.append(12000)      # the tracker synced twice by mistake
print(steps)
steps.remove(12000)      # removes the FIRST 12000 only
print(steps)
steps.append(3900)       # Sunday
print(steps)
```

```text
[6500, 7300, 4800, 9100, 10400, 12000, 12000]
[6500, 7300, 4800, 9100, 10400, 12000]
[6500, 7300, 4800, 9100, 10400, 12000, 3900]
```

Now the list has seven items, one for each day of the week. (Two more tools you may meet: `steps.extend([5000, 6000])` adds several items at the end, and a list can even contain other lists. You do not need them in this lesson.)

**Watch out.** Methods that change a list, such as `append`, `insert` and `remove`, change the list itself and **return `None`**. `None` is Python's special value for "nothing here". So do not assign their result:

```python
result = days.append("Fri")
print(result)
print(days)
```

```text
None
['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
```

`result` is `None`. The method still did its job: `days` now ends with `"Fri"`.

### Step 3 -- ask questions about a list of numbers
Python has built-in functions that answer questions about a whole list at once:

- `len()`: how many items; `sum()`: the total; `min()` and `max()`: the smallest and the largest item.
- `sorted()`: a **new** list with the items in order, smallest first. The original list does not change.
- `value in my_list`: the **in operator** gives `True` if the value is one of the items, otherwise `False`.

```python
print(len(steps), sum(steps), min(steps), max(steps))
average = sum(steps) / len(steps)
print(f"Average: {average:.0f} steps a day")
print(sorted(steps))
print(steps)
print(12000 in steps, 10000 in steps)
```

```text
7 54000 3900 12000
Average: 7714 steps a day
[3900, 4800, 6500, 7300, 9100, 10400, 12000]
[6500, 7300, 4800, 9100, 10400, 12000, 3900]
True False
```

The average is the total divided by the number of days. The f-string from M01-L02 shows it with no decimal places (`:.0f`). Notice that `12000 in steps` is `True` but `10000 in steps` is `False`: `in` looks for an item that is **exactly** equal, not for "10000 or more".

There is also a *method* `sort()`. It sorts the list **in place** (it changes the list itself) and, like `append`, returns `None`. Here it is on invented monsoon rainfall values, in millimetres:

```python
monsoon_mm = [310, 640, 420, 180]   # June to September, invented rainfall in mm
result = monsoon_mm.sort()
print(result)
print(monsoon_mm)
```

```text
None
[180, 310, 420, 640]
```

Rule of thumb: use `sorted(my_list)` when you want a sorted copy and want to keep the original order; use `my_list.sort()` when you want to change the list itself. (For largest first, both accept `reverse=True`, for example `sorted(steps, reverse=True)`.)

### Step 4 -- tuples: fixed records
A **tuple** is an ordered group of values, like a list, but **immutable**: it cannot be changed after it is made. Write it with round brackets. A location is a good example: a latitude and a longitude belong together.

```python
location = (-1.29, 36.82)    # (latitude, longitude), roughly Nairobi
print(location)
print(location[0], len(location), type(location))
lat, lon = location
print(lat)
print(lon)
```

```text
(-1.29, 36.82)
-1.29 2 <class 'tuple'>
-1.29
36.82
```

The line `lat, lon = location` is called **unpacking**: the tuple's two items are given two names in one step. The first name gets the first item, the second name the second item.

Trying to change a tuple stops with an error (last line):

```python
location[0] = 0.0
```

```text
TypeError: 'tuple' object does not support item assignment
```

That is the point of a tuple: the pair cannot be changed by accident. To use a different location, make a new tuple. When unpacking, the number of names must match the number of items:

```python
lat, lon, height = location
```

```text
ValueError: not enough values to unpack (expected 3, got 2)
```

In the notebook both error lines are comments.

### Step 5 -- two names, one list: aliasing and copying
Now the name-tag model. In M01-L01 you saw that `b = a` attaches the name `b` to the value that `a` refers to. With a list, that value can be changed. Predict what this prints before you read the output:

```python
week = [6500, 7300, 4800]
same = week               # a second name tag on the SAME list
same.append(9100)
print(week)
print(same is week)
```

```text
[6500, 7300, 4800, 9100]
True
```

`same = week` does **not** make a copy. It attaches a second name tag to the same list. `same.append(9100)` changes that one list, so `week` shows the change too. The operator `is` asks: "are these the **same** value?" (not just equal). Here the answer is `True`.

To get a separate list, make a **copy** with the list method `copy()`:

```python
saved = week.copy()       # a new list with the same items
week.append(10400)
print(week)
print(saved)
print(saved is week, saved == [6500, 7300, 4800, 9100])
```

```text
[6500, 7300, 4800, 9100, 10400]
[6500, 7300, 4800, 9100]
False True
```

`saved` is a new list. When `week` changes later, `saved` keeps the old items. `saved is week` is `False` (two lists), but they *were* equal at the moment of the copy, so `saved == [6500, 7300, 4800, 9100]` is `True`. (A full slice, `week[:]`, also makes a copy.)

Compare this with M01-L01, quiz question 4: there, `a = 6` *moved* the tag `a` to a new value, so `b` was not affected. Here, `same.append(9100)` does not move any tag; it changes the list that both tags point to. Moving a tag never affects other names. Changing a mutable value is seen through every name that points to it.

## Exercises
Do these in the notebook. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (for example, you used `print(...)` instead of `name = ...`). When your answer is right, the check prints `Correct!`.

In every task: **use the variables and list tools; do not type the answer numbers yourself.** The first lines of each starter cell set up the data again, so you can run the cell as many times as you like.

### Warm-up
**Update the week.** The starter has `steps = [7200, 6100, 5000, 9400, 10000, 10800]`, the counts for Monday to Saturday. The value for Wednesday is wrong. Write two lines that change the list:

- change Wednesday's value to `8500` (Wednesday is the third day: which index is that?)
- add Sunday's count, `4000`, at the end

The check tests that `steps` is now exactly the seven-item list for Monday to Sunday.

### Practice
**Summarise the week.** The starter has the corrected seven-day `steps` list. Using built-in functions and the `in` operator on `steps`, create:

- `average_steps`: the average number of steps per day (the total divided by the number of days)
- `best_day_steps`: the largest daily count
- `has_10k`: `True` if exactly `10000` is one of the items, otherwise `False`

Do not type the numbers; let Python work them out. Do not change `steps`.

### Challenge
**Keep a backup, and unpack a location.** The starter cell has two parts.

1. It makes `backup = steps` and then corrects Sunday's count with `steps[6] = 4500`. The plan was that `backup` keeps the **original** seven values. Run the starter and its check: it fails. Why? Change only the `backup = ...` line so that `backup` really keeps the original values. Do not remove the line that corrects Sunday.
2. `location` is a tuple `(latitude, longitude)`. Replace the two lines `lat = ...` and `lon = ...` with **one** line that unpacks `location` into `lat` and `lon`.

Think first: after `backup = steps`, how many lists are there, and how many name tags?

## Common mistakes

### Thinking that b = a makes a copy
**What happens:** after `backup = steps`, a change to `steps` also appears in `backup`. **Why:** `=` attaches a second name tag to the **same** list. There is still only one list. **Fix:** make a real copy with `backup = steps.copy()` (or `steps[:]`). You can test with `backup is steps`: it should be `False`.

### Expecting sort() to give back the sorted list
**What happens:** `ordered = steps.sort()` and then `print(ordered)` shows `None`. **Why:** the method `sort()` sorts the list in place and returns `None`. **Fix:** to keep the original order and get a new sorted list, use `ordered = sorted(steps)`. To sort the list itself, write `steps.sort()` on its own line.

### Assigning the result of append()
**What happens:** `steps = steps.append(5000)` and then `steps` is `None`: the whole list is lost. **Why:** `append()` changes the list and returns `None`; the assignment then moves the name `steps` to `None`. **Fix:** write `steps.append(5000)` on its own line, without `=`.

### Using len(list) as the last index
**What happens:** for a seven-item list, `steps[7]` or `steps[len(steps)]` stops with `IndexError: list index out of range`. **Why:** Python counts from 0, so the last index is `len(steps) - 1`, which is 6. **Fix:** use `steps[-1]` for the last item, or `steps[len(steps) - 1]`.

### Treating a tuple as a list with round brackets
**What happens:** `location[0] = 0.0` stops with `TypeError: 'tuple' object does not support item assignment`, and `location.append(...)` does not exist. **Why:** a tuple is immutable. **Fix:** this is a feature: use a tuple for a fixed record (such as a pair of coordinates) and a list for values that will change. To change a record, make a new tuple.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
a = [1, 2]
b = a
b.append(3)
print(a)
```

<details><summary>Show answer</summary>

**Answer:** `[1, 2, 3]`

b = a does not copy the list. It attaches a second name tag, b, to the same list. b.append(3) changes that one list, so a shows the change too. With b = a.copy(), a would still be [1, 2].

</details>

**Question 2.** What does print([3, 1, 2].sort()) show?

- **A.** [1, 2, 3]
- **B.** [3, 1, 2]
- **C.** None
- **D.** an error

<details><summary>Show answer</summary>

**Answer:** C. None

The method sort() sorts the list in place and returns None, so print shows None. It is not an error. To get a new sorted list, use sorted([3, 1, 2]), which gives [1, 2, 3].

</details>

**Question 3.** days is a list with 7 items. Which expression gives its last item?

- **A.** days[7]
- **B.** days[-1]
- **C.** days[0]
- **D.** days[-7]

<details><summary>Show answer</summary>

**Answer:** B. days[-1]

Negative indices count from the end, so days[-1] is the last item (days[6] works too). days[7] stops with an IndexError, because the indices of a 7-item list go from 0 to 6. days[0] and days[-7] are both the first item.

</details>

**Question 4.** What is the result of [10, 20, 30, 40][1:3]?

- **A.** [10, 20, 30]
- **B.** [20, 30]
- **C.** [20, 30, 40]
- **D.** [10, 20]

<details><summary>Show answer</summary>

**Answer:** B. [20, 30]

The slice starts at index 1 (the item 20) and stops before index 3, so it contains the items at index 1 and 2: [20, 30]. Index 0 is 10, because Python counts from 0, and the end index is never included.

</details>

**Question 5.** A program stores the location of a weather station as a latitude and a longitude that should never change by accident. Which is the better choice?

- **A.** a list, because it can be changed later
- **B.** a tuple, because it is immutable and keeps the pair together
- **C.** a str, such as '-1.29,36.82'
- **D.** two separate lists

<details><summary>Show answer</summary>

**Answer:** B. a tuple, because it is immutable and keeps the pair together

A tuple keeps the two values together and cannot be changed, so it cannot be changed by accident; you can unpack it with lat, lon = location. A list can be changed, which is the opposite of what we want here. A str would need to be taken apart and converted before you could calculate with the numbers.

</details>

## Go deeper
- [The Python Tutorial: Data Structures](https://docs.python.org/3/tutorial/datastructures.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. Read section 5.1 "More on Lists" (the list of methods, including `copy()`, `sort()` and `extend()`) and section 5.3 "Tuples and Sequences" (tuples and unpacking). Skip 5.1.1 to 5.1.5 for now: they use imports, loops and list comprehensions, which come later in this course. Its examples start with `>>>`: type only the code after `>>>`.
- [Python for Everybody, Chapter 8: Lists](https://www.py4e.com/html3/08-lists) -- a free online book by Charles R. Severance (py4e.com); free to read, no account needed. Free to read is not the same as open for reuse: the book's source states a CC BY-NC-SA 3.0 licence (non-commercial), so we only link to it. Good sections to read now: "A list is a sequence", "Lists are mutable", "List slices", "List methods", "Deleting elements", "Objects and values" and "Aliasing". Some sections use loops, files and functions, which come later in this course.
- [Python for Everybody, Chapter 10: Tuples](https://www.py4e.com/html3/10-tuples) -- the same free book and licence (CC BY-NC-SA 3.0, link only). Read "Tuples are immutable" and "Tuple assignment" (unpacking). The later sections combine tuples with dictionaries and loops, which come in M01-L04 and M01-L05.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
