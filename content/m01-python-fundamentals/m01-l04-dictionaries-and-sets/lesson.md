---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M01-L04"
title: "Dictionaries and sets"
module: "M01"
objectives:
  - "You will be able to create a dictionary, look up, add and update values by key, and use .get() with a default to avoid a KeyError."
  - "You will be able to inspect a dictionary with keys(), values(), items(), len and the in operator, and combine these with sum, max and sorted."
  - "You will be able to remove duplicates with a set, compute union, intersection and difference, and choose between a list, tuple, dictionary and set for a given task."
duration_minutes: 75
difficulty: beginner
prerequisites: ["M01-L03"]
outcomes: ["OUT-M01-02"]
context_example: {region: global, description: "A small shop's stock count: item name as key, quantity in stock as value (synthetic), updated after a delivery and a sale."}
resources: ["RES-PYDOCS-TUTORIAL-DATASTRUCTURES", "RES-PY4E-BOOK-CH09"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Dictionaries and sets

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m01-python-fundamentals/m01-l04-dictionaries-and-sets/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M01-L03 (lists and tuples), which builds on M01-L01 and M01-L02.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python, like this one. It needs no account and runs entirely in your browser. The first time you press Run, it downloads the Python runtime (the program that runs Python in your browser; several megabytes), so it may be slow on a weak connection. It does not work in the offline copy of the course; there, use option 1 or 3.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python installed).

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to create a dictionary, look up, add and update values by key, and use .get() with a default to avoid a KeyError.
2. You will be able to inspect a dictionary with keys(), values(), items(), len and the in operator, and combine these with sum, max and sorted.
3. You will be able to remove duplicates with a set, compute union, intersection and difference, and choose between a list, tuple, dictionary and set for a given task.

## Why it matters
A small shop keeps a stock count: how many loaves of bread, bottles of milk and eggs are on the shelf. The shopkeeper does not think "item number 1 has 30". They think "**milk**: 30". Each number has a label.

With the lists from M01-L03 you could keep two lists side by side, one with the item names and one with the quantities. To find the milk, you must know that milk is at index 1 in both lists. Add or remove an item and the two lists can easily get out of step.

A **dictionary** stores each label together with its value, and lets you look the value up by the label. This is how a lot of real data is organised: a record of a customer, the settings of a program, data from a web service. A **set** answers another everyday question: which values are there, without repeats, and which values do two groups share? All shop numbers in this lesson are invented.

## Intuition first
A **dictionary** (type `dict`) is a collection of **key-value pairs**. The **key** is the label, such as `"milk"`. The **value** is what the label refers to, such as `30`. You write a dictionary with curly brackets: `{"bread": 14, "milk": 30}`. Each pair is written `key: value`, and the pairs are separated by commas.

You can picture a dictionary with the name-tag model from M01-L01: inside one dictionary, each key is a small name tag that points to one value. Finding a value by its key is called a **look-up**: `stock["milk"]` means "the value whose key is `"milk"`". You do not need to know any position, and Python finds the key quickly even in a very large dictionary.

Each key appears only **once** in a dictionary. If you assign to a key that is already there, its value is replaced. Keys must be values that cannot change (immutable), such as strings, numbers or tuples of these.

A **set** (type `set`) is a collection of **unique** values: each value appears at most once. A set has **no order** and no positions. Sets are good for questions such as "which items were sold on both days?". Three operations compare two sets:

- **union** (`|`): everything that is in either set
- **intersection** (`&`): only what is in both sets
- **difference** (`-`): what is in the first set but not in the second

![Two overlapping circles labelled "Monday" and "Tuesday". Monday only: eggs. In both (the overlap): bread and milk. Tuesday only: butter. Labels show that union is all three regions, intersection is the overlap, and Monday minus Tuesday is the Monday-only region.](venn.svg)

**Text description of the diagram.** Two overlapping circles. The left circle is the set of items sold on Monday; the right circle is the set of items sold on Tuesday. The part of the left circle outside the overlap contains `eggs`: sold only on Monday. The overlap contains `bread` and `milk`: sold on both days. The part of the right circle outside the overlap contains `butter`: sold only on Tuesday. Labels under the circles say: union (`|`) = all three parts = bread, butter, eggs, milk; intersection (`&`) = the overlap = bread, milk; difference Monday `-` Tuesday = the left part only = eggs. The regions are labelled with words, so the diagram does not depend on colour.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- from two lists to one dictionary
First, the clumsy way with two lists:

```python
items = ["bread", "milk", "eggs"]
quantities = [14, 30, 60]
print(quantities[1])     # milk -- but only because we know milk is at index 1
```

```text
30
```

Now the same data as a dictionary:

```python
stock = {"bread": 14, "milk": 30, "eggs": 60}
print(stock)
print(stock["milk"])
print(len(stock), type(stock))
```

```text
{'bread': 14, 'milk': 30, 'eggs': 60}
30
3 <class 'dict'>
```

- `stock["milk"]` looks up the value for the key `"milk"`: 30.
- `len(stock)` is the number of key-value pairs: 3.
- The type is `dict`.

### Step 2 -- update and add
To change a value, assign to its key. If the key is new, the pair is **added**. The same `stock["key"] = value` does both jobs.

```python
stock["milk"] = stock["milk"] + 24    # a delivery of 24 bottles
stock["eggs"] = stock["eggs"] - 12    # a sale of 12 eggs
stock["butter"] = 10                  # a new item
print(stock)
```

```text
{'bread': 14, 'milk': 54, 'eggs': 48, 'butter': 10}
```

`stock["milk"] = stock["milk"] + 24` works like `rainy_days = rainy_days + 1` in M01-L01: Python works out the right side first (30 + 24), then the key `"milk"` points to the new value.

A key appears only once. If you write the same key twice, the last value wins:

```python
prices = {"tea": 20, "tea": 25}
print(prices)
```

```text
{'tea': 25}
```

### Step 3 -- missing keys and .get()
Looking up a key that is not in the dictionary stops with an error. Python prints several lines; the last line is the important one:

```python
stock["tea"]
```

```text
KeyError: 'tea'
```

A `KeyError` means: this key is not in the dictionary. The method `.get()` looks up a key **without** an error. If the key is missing, it gives `None` (Python's value for "nothing here", from M01-L03), or a **default** value that you choose:

```python
print(stock.get("milk"))
print(stock.get("tea"))
print(stock.get("tea", 0))
print(stock)
```

```text
54
None
0
{'bread': 14, 'milk': 54, 'eggs': 48, 'butter': 10}
```

`stock.get("tea", 0)` means "the value for `"tea"`, or 0 if there is no `"tea"`". The last line shows that `get()` only looks; it does not add the key.

A dictionary has **no positions**. Square brackets always mean "look up this key", so `stock[0]` asks for the key `0`, which does not exist:

```python
stock[0]
```

```text
KeyError: 0
```

Keys must be immutable. A list cannot be a key. The error says the list is *unhashable*, which here simply means "it can change, so it cannot be a key":

```python
seats = {[1, "A"]: "booked"}
```

```text
TypeError: unhashable type: 'list'
```

A tuple can be a key, for example a (row, seat) pair for seats in a bus:

```python
seats = {(1, "A"): "booked", (1, "B"): "free"}   # (row, seat)
print(seats[(1, "A")])
```

```text
booked
```

In the notebook, the three error lines are comments, so it runs from top to bottom.

### Step 4 -- look inside a dictionary
Here is the stock as a two-column table, key and value:

```python
print("key      value")
print(f"bread    {stock['bread']}")
print(f"milk     {stock['milk']}")
print(f"eggs     {stock['eggs']}")
print(f"butter   {stock['butter']}")
```

```text
key      value
bread    14
milk     54
eggs     48
butter   10
```

Three methods show the parts of a dictionary. They give special "view" values that print with their type name:

```python
print(stock.keys())
print(stock.values())
print(stock.items())
```

```text
dict_keys(['bread', 'milk', 'eggs', 'butter'])
dict_values([14, 54, 48, 10])
dict_items([('bread', 14), ('milk', 54), ('eggs', 48), ('butter', 10)])
```

- `keys()`: all the keys; `values()`: all the values; `items()`: all the pairs, each pair as a tuple `(key, value)`, as in M01-L03.
- The pairs come out in the order in which the keys were first added.

Now combine them with the built-in functions and the `in` operator from M01-L03:

```python
print("milk" in stock, "tea" in stock)
print(54 in stock, 54 in stock.values())
print(sum(stock.values()), max(stock.values()))
print(sorted(stock))
print(sorted(stock.values()))
```

```text
True False
False True
126 54
['bread', 'butter', 'eggs', 'milk']
[10, 14, 48, 54]
```

- `"milk" in stock` asks: is `"milk"` a **key**? `in` on a dictionary looks only at the keys.
- So `54 in stock` is `False`, although milk has 54 bottles. To search the values, use `54 in stock.values()`.
- `sum(stock.values())` is the total number of things on the shelf; `max(stock.values())` is the largest quantity.
- `sorted(stock)` gives a list of the **keys** in alphabetical order. `sorted(stock.values())` gives the values in order.

You will learn to go through all pairs one by one with a loop in M01-L05.

### Step 5 -- sets: unique values and comparisons
A shop records each item sold. Some items are sold many times. `set()` makes a set from a list, and the duplicates disappear:

```python
monday_sales = ["milk", "bread", "milk", "eggs", "milk"]
tuesday_sales = ["bread", "butter", "milk", "bread"]
monday_items = set(monday_sales)
tuesday_items = set(tuesday_sales)
print(len(monday_sales), len(monday_items))
print(sorted(monday_items))
print(sorted(tuesday_items))
print(type(monday_items))
print("eggs" in monday_items)
```

```text
5 3
['bread', 'eggs', 'milk']
['bread', 'butter', 'milk']
<class 'set'>
True
```

Monday had 5 sales, but only 3 different items. A set has no order: Python may print its values in any order, and the order can be different each time you run the program. So, to show a set, this lesson prints `sorted(...)` of it: a list in alphabetical order. `in` works for sets too.

Now compare the two days (see the diagram):

```python
print(sorted(monday_items | tuesday_items))   # union
print(sorted(monday_items & tuesday_items))   # intersection
print(sorted(monday_items - tuesday_items))   # difference
print(sorted(tuesday_items - monday_items))   # difference, the other way
```

```text
['bread', 'butter', 'eggs', 'milk']
['bread', 'milk']
['eggs']
['butter']
```

The methods `union()`, `intersection()` and `difference()` do the same, for example `monday_items.union(tuesday_items)`.

You can also write a set directly with curly brackets: `{"bread", "milk"}`. But empty curly brackets `{}` make an empty **dictionary**, not an empty set. For an empty set, write `set()`. The method `add()` adds one value; adding a value that is already there changes nothing:

```python
print(type({}), type(set()))
visitors = set()
visitors.add("C07")
visitors.add("C12")
visitors.add("C07")      # already there: nothing changes
print(len(visitors))
```

```text
<class 'dict'> <class 'set'>
2
```

A set has no positions, so indexing does not work:

```python
monday_items[0]
```

```text
TypeError: 'set' object is not subscriptable
```

*Not subscriptable* means "you cannot use square brackets on it". (This line is a comment in the notebook.)

### Step 6 -- choose the right container
You now know four containers: values that hold other values.

| Container | Written as | Ordered? | Can change? | Duplicates? | Use it when ... | Example |
|---|---|---|---|---|---|---|
| list | `[6500, 7300]` | yes, by position | yes | allowed | you have a sequence of values in order | daily step counts |
| tuple | `(-1.29, 36.82)` | yes, by position | no | allowed | a small fixed record should not change | a (latitude, longitude) pair |
| dictionary | `{"milk": 54}` | keys keep the order they were added | yes | each key only once | you look values up by a label | shop stock, a price list |
| set | `{"bread", "milk"}` | no | yes | no | you need unique values or compare groups | items sold, unique visitors |

Ask yourself: do I look things up by a label (dictionary)? Do I only care which values exist (set)? Is it a fixed record (tuple)? Otherwise, a list.

## Exercises
Do these in the notebook. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (for example, you used `print(...)` instead of `name = ...`). When your answer is right, the check prints `Correct!`.

In every task: **use the variables and the tools from this lesson; do not type the answer values yourself.** The first lines of each starter cell set up the data again, so you can run the cell as many times as you like.

### Warm-up
**Update the shop's stock.** The starter has `stock = {"rice": 20, "lentils": 12, "oil": 8}` (quantities in bags and bottles). Write two lines that change `stock`:

- a delivery has arrived: set the value for `"rice"` to `25`
- the shop starts selling sugar: add the key `"sugar"` with the value `10`

The check tests that `stock` is exactly the expected dictionary. The order in which you write the two lines does not matter: two dictionaries are equal when they have the same key-value pairs.

### Practice
**Answer questions about the stock.** The starter has the updated `stock`. Using dictionary methods, built-in functions and `in` on `stock`, create:

- `total_items`: the sum of all quantities
- `has_tea`: `True` if `"tea"` is a key of `stock`, otherwise `False`
- `tea_count`: the quantity of tea, or `0` if there is no tea. Use `.get()` with a default, so there is no `KeyError`.

Do not change `stock`.

### Challenge
**Languages in two classes.** Students in two classes said which languages they speak at home (invented data). The starter has two lists with repeats: `class_a` and `class_b`. Create three **sets**:

- `all_languages`: every language spoken in either class
- `shared`: the languages spoken in both classes
- `only_class_a`: the languages spoken in class A but not in class B

Then think about a different task: a phone book, in which you look up a person's phone number by their name. Set `best_type` to the name of the best container for it, as text: `"list"`, `"tuple"`, `"dict"` or `"set"`.

## Common mistakes

### Looking up a dictionary by position
**What happens:** `stock[0]` stops with `KeyError: 0`. **Why:** a dictionary has no positions. Square brackets on a dictionary always mean "look up this key", and `0` is not a key. **Fix:** look up by key: `stock["milk"]`. To see all keys, use `stock.keys()`; for the keys in alphabetical order, `sorted(stock)`.

### Expecting a missing key to give None
**What happens:** `stock["tea"]` stops with `KeyError: 'tea'` when there is no tea. **Why:** a look-up with square brackets requires the key to exist. **Fix:** use `stock.get("tea", 0)` to get a default (here 0) instead of an error, or check first with `"tea" in stock`.

### Using {} for an empty set
**What happens:** `visitors = {}` and then `visitors.add("C07")` stops with `AttributeError: 'dict' object has no attribute 'add'`. **Why:** `{}` makes an empty **dictionary**. **Fix:** write `visitors = set()` for an empty set. Curly brackets with values and no colons, such as `{"bread", "milk"}`, do make a set.

### Expecting a set to keep order or positions
**What happens:** `monday_items[0]` stops with `TypeError: 'set' object is not subscriptable`, and printing a set may show the values in a surprising order. **Why:** a set has no order and no positions. **Fix:** use `in` to ask whether a value is there. If you need an order, make a sorted list: `sorted(monday_items)`. If the order of your values matters, use a list instead.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
d = {'a': 1}
d['a'] = 5
print(d)
```

<details><summary>Show answer</summary>

**Answer:** `{'a': 5}`

A key appears only once in a dictionary. Assigning to a key that is already there replaces its value, so the dictionary still has one pair, 'a': 5. It does not keep both 1 and 5.

</details>

**Question 2.** stock is a dictionary without the key 'tea'. What happens with stock['tea']?

- **A.** It gives None
- **B.** It gives 0
- **C.** It stops with a KeyError
- **D.** It adds 'tea' with no value

<details><summary>Show answer</summary>

**Answer:** C. It stops with a KeyError

A look-up with square brackets needs the key to exist, so stock['tea'] stops with KeyError: 'tea'. It does not add the key. stock.get('tea') would give None, and stock.get('tea', 0) would give 0.

</details>

**Question 3.** What is len({'x': 1, 'y': 2}.items())?

- **A.** 1
- **B.** 2
- **C.** 4
- **D.** an error

<details><summary>Show answer</summary>

**Answer:** B. 2

items() gives one (key, value) pair for each key. The dictionary has two keys, so there are 2 pairs. It does not count keys and values separately (that would be 4), and len() works on items() without an error.

</details>

**Question 4.** What does type({}) give?

- **A.** <class 'set'>
- **B.** <class 'dict'>
- **C.** <class 'list'>
- **D.** <class 'tuple'>

<details><summary>Show answer</summary>

**Answer:** B. <class 'dict'>

Empty curly brackets make an empty dictionary, so the type is dict. For an empty set, write set(). Curly brackets make a set only when they contain values without colons, such as {'bread', 'milk'}.

</details>

**Question 5.** A website wants to know which visitor IDs it saw today, each one counted once, even if a visitor came back several times. Which container fits best?

- **A.** list
- **B.** tuple
- **C.** dict
- **D.** set

<details><summary>Show answer</summary>

**Answer:** D. set

A set keeps each value only once, so repeat visits disappear automatically, and len() gives the number of unique visitors. A list or tuple would keep the repeats. A dict would need a value for each key, which this task does not have.

</details>

## Go deeper
- [The Python Tutorial: Data Structures](https://docs.python.org/3/tutorial/datastructures.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. Read section 5.4 "Sets" (including the note that `{}` makes a dictionary and `set()` an empty set) and section 5.5 "Dictionaries" (keys must be immutable; `in`, `sorted()` and building a dictionary). Both sections end with *comprehensions*, a short way to build sets and dictionaries that uses loop syntax; skip those for now. Its examples start with `>>>`: type only the code after `>>>`.
- [Python for Everybody, Chapter 9: Dictionaries](https://www.py4e.com/html3/09-dictionaries) -- a free online book by Charles R. Severance (py4e.com); free to read, no account needed. Free to read is not the same as open for reuse: the book's source states a CC BY-NC-SA 3.0 licence (non-commercial), so we only link to it. Read the first section, up to "Dictionaries and files": it shows look-ups, `KeyError`, `in` and `values()`, and uses `get()` with a default to count letters. The counting examples already use a `for` loop, which this course teaches in M01-L05; the later sections also read files (M01-L07).

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
