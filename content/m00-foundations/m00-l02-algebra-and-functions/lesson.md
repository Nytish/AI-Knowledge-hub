---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M00-L02"
title: "Algebra and functions"
module: "M00"
objectives:
  - "You will be able to evaluate expressions using the order of operations and substitute given values into a formula, by hand and as a Python arithmetic expression."
  - "You will be able to describe a function as an input-to-output rule f(x), compute outputs from it, and read the slope m and intercept c of a straight line y = m*x + c from a table of values."
  - "You will be able to solve a one-step or two-step linear equation for an unknown and check the answer by substituting it back."
duration_minutes: 75
difficulty: beginner
prerequisites: ["M00-L01"]
outcomes: ["OUT-M00-02"]
context_example: {region: india, description: "An auto-rickshaw fare rule (synthetic numbers): fare = 50 + 15 * km, used as a formula, a function of distance and a straight line."}
resources: ["RES-PYDOCS-TUTORIAL-INTRO", "RES-PYDOCS-OPERATOR-PRECEDENCE"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Algebra and functions

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m00-foundations/m00-l02-algebra-and-functions/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M00-L01 (how programs run; running cells; the `answer = ...` exercise format).*

## How to follow this lesson
Choose the way that suits you. Lesson M00-L01 explains the three ways in detail.

1. **Read only.** No account and no installation. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. No account and no installation; the first run downloads the Python runtime (several megabytes), so it may be slow on a weak connection.
3. **Run the full notebook.** In Google Colab (needs a free Google account) or in Jupyter on your own computer (needs Python installed).

In this lesson, Python is used only as a calculator. Every formula is written in Python style: `2 * x`, not `2x`.

## Learning goals
By the end of this lesson:
1. You will be able to evaluate expressions using the order of operations and substitute given values into a formula, by hand and as a Python arithmetic expression.
2. You will be able to describe a function as an input-to-output rule f(x), compute outputs from it, and read the slope m and intercept c of a straight line y = m*x + c from a table of values.
3. You will be able to solve a one-step or two-step linear equation for an unknown and check the answer by substituting it back.

## Why it matters
Imagine an auto-rickshaw (a small three-wheeled taxi) in a city. (The numbers here are made up for this lesson; they are not a real tariff.) The fare rule is:

- 50 rupees as soon as you get in, plus
- 15 rupees for every kilometre (km).

How much is a 12 km ride? If you paid 230 rupees, how far did you go? Which ride is cheaper, this one or a taxi with a different rule?

To answer, you use three ideas from algebra: a **formula** (a rule written with symbols), a **function** (a rule that turns an input into an output) and an **equation** (a statement that two things are equal, which you can solve).

Machine learning uses the same three ideas all the time. A simple prediction model is a formula like the fare rule: "price = start value + rate * size". *Training* the model means finding good numbers for the start value and the rate. This lesson gives you the vocabulary for that.

## Intuition first
Think of a **function** as a machine. You put an **input** in. The machine applies a fixed **rule**. An **output** comes out. Same input, same rule: always the same output.

For the rickshaw, the input is the distance in km, the rule is "50 plus 15 times the distance", and the output is the fare. Put in 4 km: 50 + 15 * 4 = 110 rupees.

If you work out the fare for 0, 1, 2, 3 and 4 km and mark each pair on a graph, all the points lie on one **straight line**. Two numbers describe that line completely:

- where it **starts** (the fare at 0 km: 50). This is called the **intercept**.
- how much it **goes up for each extra km** (15). This is called the **slope**.

![Left: the input 4 km goes into a box with the rule fare = 50 + 15 * km and the output 110 comes out. Right: the fares for 0 to 4 km lie on a straight line that starts at 50 and rises 15 for every km.](fare-line.svg)

**Text description of the diagram.** On the left, a function machine: the input `km = 4` goes into a box with the rule `fare = 50 + 15 * km` (here 50 + 15 * 4), and the output `fare = 110` comes out. On the right, a graph with distance in km (0 to 6) along the bottom and fare in rupees up the side. The points (0, 50), (1, 65), (2, 80), (3, 95) and (4, 110) lie on one straight line. A label at the start says "starts at 50 when km = 0 (intercept c)". Between 2 km and 3 km a small dashed step shows "+1 km" to the right and "+15 (slope m)" upwards. The same numbers appear as a printed table in Step 4 below.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- the order of operations
An **expression** is a calculation that produces a value, such as `2 + 3 * 4`. When an expression has several operations, Python (like school maths) follows a fixed order:

1. **Brackets** first: `( )`.
2. **Powers** next: `**`.
3. Then **multiplication and division**: `*` and `/`.
4. Then **addition and subtraction**: `+` and `-`.

Additions and subtractions go **from left to right**, and so do multiplications and divisions: `10 - 4 - 3` is `(10 - 4) - 3`. (Powers are the exception: `2 ** 3 ** 2` is worked out from the right. If in doubt, use brackets.)

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
print(10 - 4 - 3)
print(2 * 3 ** 2)
```

```text
14
20
3
18
```

Line by line: `3 * 4` is done first, so `2 + 12` is 14. The brackets change the order: `5 * 4` is 20. `10 - 4 - 3` goes from left to right: 6 - 3 = 3. In `2 * 3 ** 2`, the power comes first: `3 ** 2` is 9, and `2 * 9` is 18.

Two traps with powers. First, the minus sign in front of a number is done **after** the power:

```python
print(-3 ** 2)
print((-3) ** 2)
```

```text
-9
9
```

`-3 ** 2` means "minus (3 squared)", so it is -9. If you want "(minus 3) squared", write the brackets: `(-3) ** 2` is 9.

Second, in Python the power sign is `**`. The sign `^` exists, but it is a different operator, not "power". Python does not stop with an error; it quietly gives a different number:

```python
print(2 ** 3)
print(2 ^ 3)
```

```text
8
1
```

And one trap from algebra: "(a + b) squared" is **not** "a squared plus b squared". Try it with a = 2 and b = 3:

```python
print((2 + 3) ** 2)
print(2 ** 2 + 3 ** 2)
```

```text
25
13
```

### Step 2 -- formulas and substitution
A **formula** is a rule written with letters that stand for numbers, such as fare = 50 + 15 * km. **Substitution** means putting a number in place of a letter and working out the value.

In Python you can store the number under a name first (as in M00-L01), then use the name in the formula:

```python
km = 4
fare = 50 + 15 * km
print(fare)
```

```text
110
```

Another formula: a temperature in degrees Celsius (C) becomes degrees Fahrenheit (F) with F = 9 / 5 * C + 32. For 25 degrees Celsius:

```python
celsius = 25
fahrenheit = 9 / 5 * celsius + 32
print(fahrenheit)
```

```text
77.0
```

Python shows `77.0`, not `77`, because `/` always gives a decimal number (M00-L01, Step 2).

### Step 3 -- functions and the f(x) notation
In maths, a function often gets a short name such as f. We write

f(km) = 50 + 15 * km

and read it as "f **of** km". **f(4)** means "the output of the rule f when the input is 4". It does **not** mean "f times 4": f is the name of the rule, not a number. So f(4) = 50 + 15 * 4 = 110, and f(12) = 50 + 15 * 12 = 230.

The letter inside the brackets is just a placeholder for the input. Very often it is x: f(x) = 2 * x + 1 means "double the input, then add 1". So f(5) = 2 * 5 + 1 = 11.

### Step 4 -- a table of inputs and outputs
A table shows a function as pairs of inputs and outputs. Here are the fares for 0 to 4 km. (The `"  "` pieces only add spaces between the columns.)

```python
print("km  fare")
print(0, "  ", 50 + 15 * 0)
print(1, "  ", 50 + 15 * 1)
print(2, "  ", 50 + 15 * 2)
print(3, "  ", 50 + 15 * 3)
print(4, "  ", 50 + 15 * 4)
```

```text
km  fare
0    50
1    65
2    80
3    95
4    110
```

Look down the fare column: every extra km adds exactly 15. When the output changes by the same amount for each step of 1 in the input, the points lie on a **straight line**.

### Step 5 -- slope and intercept
Every straight line that is not vertical can be written as

y = m * x + c

- **m is the slope**: the change in the output for each step of 1 in the input. It tells you how steep the line is.
- **c is the intercept**: the output when the input is 0. It tells you where the line starts.

For the fare rule, y is the fare and x is the distance: m = 15 rupees per km, and c = 50 rupees.

To read the slope from a table, take two rows and divide the change in the output by the change in the input:

```python
print((80 - 65) / (2 - 1))
print((110 - 50) / (4 - 0))
```

```text
15.0
15.0
```

(Python writes `15.0` because `/` always gives a decimal number; `15.0` is the same value as 15.) Any two rows give the same slope, 15, because the line is straight. To read the intercept, look at the row where the input is 0: the fare is 50.

A bigger slope means a steeper line. Compare two (made-up) phone plans. Plan A costs 100 per month plus 10 per gigabyte (GB) of data: cost = 10 * gb + 100. Plan B costs 200 per month plus 5 per GB: cost = 5 * gb + 200.

```python
print("GB   plan A   plan B")
print(0, "   ", 100 + 10 * 0, "    ", 200 + 5 * 0)
print(10, "  ", 100 + 10 * 10, "    ", 200 + 5 * 10)
print(20, "  ", 100 + 10 * 20, "    ", 200 + 5 * 20)
print(30, "  ", 100 + 10 * 30, "    ", 200 + 5 * 30)
```

```text
GB   plan A   plan B
0     100      200
10    200      250
20    300      300
30    400      350
```

Plan A starts lower (intercept 100) but rises faster (slope 10). Plan B starts higher (intercept 200) but rises more slowly (slope 5). At 20 GB both cost 300: there the two lines cross. Below 20 GB, plan A is cheaper; above 20 GB, plan B is cheaper.

### Step 6 -- solving an equation
An **equation** says that two things are equal, for example 50 + 15 * km = 230 ("the fare was 230; what was the distance?"). The unknown is km. **Solving** means finding the value of the unknown that makes the equation true.

The idea: **undo the operations, in reverse order, doing the same thing to both sides.** The formula first multiplies by 15, then adds 50. So we undo the "+ 50" first, then the "* 15".

1. Start: 50 + 15 * km = 230
2. Subtract 50 from **both** sides: 15 * km = 180
3. Divide **both** sides by 15: km = 12
4. **Check by substitution:** put 12 back into the left side: 50 + 15 * 12 = 230. It matches, so km = 12 is right.

In Python:

```python
km = (230 - 50) / 15
print(km)
print(50 + 15 * km)
```

```text
12.0
230.0
```

The first line does steps 2 and 3 in one go: subtract 50, then divide by 15 (the brackets make the subtraction happen first). The second line is the check. Again `12.0` is just 12 written as a decimal number.

The same steps for plan A: "My bill was 250. How many GB did I use?" Solve 100 + 10 * gb = 250: subtract 100 from both sides, then divide both sides by 10.

```python
gb = (250 - 100) / 10
print(gb)
print(100 + 10 * gb)
```

```text
15.0
250.0
```

A **one-step** equation needs one undo (for example 15 * km = 180: divide by 15). A **two-step** equation needs two undos, as above.

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). Each one has an automatic check that tells you if you are right. 

**In the notebook:** replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so put all your lines in the box. You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**Fare for 12 km.** The starter has `km = 12`. Write the fare rule as a Python expression in `fare = ...`. Use the name `km` in your expression; do not type the answer.

### Practice
**Slope and intercept from a table.** The starter prints this table of a straight line y = m * x + c:

| x | y |
|---|---|
| 0 | 3 |
| 1 | 5 |
| 2 | 7 |

Set `m = ...` to the slope and `c = ...` to the intercept.

### Challenge
**From a Fahrenheit thermometer to Celsius.** A thermometer shows 98.6 degrees Fahrenheit. The starter has `fahrenheit = 98.6`. Rearrange F = 9 / 5 * C + 32 to find C, and write `celsius = ...` as an expression that uses `fahrenheit`. Think first: which operation did the formula do last, and how do you undo it? Then check your answer by substituting it back into the formula.

## Common mistakes

### Working strictly from left to right
**What happens:** you read `2 + 3 * 4` as 5 * 4 = 20, but Python says 14. **Why:** multiplication and division come before addition and subtraction, whatever their position. **Fix:** remember the order: brackets, powers, `*` and `/`, then `+` and `-`. If you mean "add first", write the brackets: `(2 + 3) * 4`.

### Reading f(x) as "f times x"
**What happens:** you see f(4) and try to multiply something by 4. **Why:** in f(4), the brackets do not mean multiplication. f is the name of a rule. **Fix:** read f(4) as "the output of f when the input is 4". Put 4 in place of x in the rule and work it out.

### Powers in Python: `-3 ** 2` and `^`
**What happens:** `-3 ** 2` gives -9 when you expected 9, and `2 ^ 3` gives 1 when you expected 8. **Why:** `**` is done before the minus sign, and `^` is not the power operator in Python. **Fix:** write `(-3) ** 2` to square a negative number, and always use `**` for powers.

### Squaring a sum term by term
**What happens:** you write (2 + 3) squared as 2 squared + 3 squared = 13, but the right answer is 25. **Why:** squaring means multiplying the whole bracket by itself: (2 + 3) * (2 + 3) = 5 * 5. **Fix:** work out the bracket first, then square the result.

### Changing only one side, or forgetting the sign
**What happens:** solving 5 * x + 2 = 17, you "move the 2 across" and get 5 * x = 19, so x = 3.8. **Why:** moving a term across the equals sign is a shortcut for "subtract it from both sides", and subtracting changes + 2 into - 2 on the other side. **Fix:** write each step as "do the same to both sides": 5 * x + 2 - 2 = 17 - 2, so 5 * x = 15 and x = 3. Then check by substitution: 5 * 3 + 2 = 17.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What is the value of `2 + 3 * 4`?

- **A.** 20
- **B.** 14
- **C.** 24
- **D.** 9

<details><summary>Show answer</summary>

**Answer:** B. 14

Multiplication comes before addition: first 3 * 4 = 12, then 2 + 12 = 14. 20 is what you get if you work strictly from left to right, (2 + 3) * 4; you need brackets to mean that. 24 and 9 do not follow any of the rules.

</details>

**Question 2.** What does this code print?

```python
print(-3 ** 2)
```

<details><summary>Show answer</summary>

**Answer:** `-9`

In Python, the power `**` is done before the minus sign. So `-3 ** 2` means -(3 ** 2) = -(9) = -9. To square minus three, use brackets: `(-3) ** 2` is 9.

</details>

**Question 3.** A function is given by the rule f(x) = 2 * x + 1. What is f(4)?

- **A.** 8
- **B.** f * 4
- **C.** 9
- **D.** It cannot be worked out, because we do not know the value of f.

<details><summary>Show answer</summary>

**Answer:** C. 9

f(4) means "the output of the rule f when the input x is 4". Put 4 in place of x: 2 * 4 + 1 = 9. f is not a number, so f(4) does not mean "f times 4". 8 forgets the + 1.

</details>

**Question 4.** Which line is steeper: y = 3 * x + 1 or y = x + 10?

- **A.** y = x + 10, because 10 is bigger than 1
- **B.** y = 3 * x + 1, because its slope is 3
- **C.** They are equally steep.
- **D.** You cannot tell without drawing them.

<details><summary>Show answer</summary>

**Answer:** B. y = 3 * x + 1, because its slope is 3

In y = m * x + c, the slope m says how much y changes for each step of 1 in x. The first line has m = 3 (y goes up 3 per step); the second has m = 1 (y = x + 10 is the same as y = 1 * x + 10). The 10 is the intercept c: where the line starts when x is 0. It moves the line up, but does not make it steeper.

</details>

**Question 5.** Solve 5 * x + 2 = 17. Which answer, with its check, is correct?

- **A.** x = 3.8, check: 5 * 3.8 + 2 = 17
- **B.** x = 15, check: 17 - 2 = 15
- **C.** x = 3.4, check: 17 / 5 = 3.4
- **D.** x = 3, check: 5 * 3 + 2 = 17

<details><summary>Show answer</summary>

**Answer:** D. x = 3, check: 5 * 3 + 2 = 17

Undo the operations in reverse order. Subtract 2 from both sides: 5 * x = 15. Divide both sides by 5: x = 3. Check by putting 3 back into the left side: 5 * 3 + 2 = 17. Correct. x = 3.8 comes from moving the 2 across without changing its sign (17 + 2 = 19); its check really gives 5 * 3.8 + 2 = 21, not 17. x = 15 forgets to divide by 5, and x = 3.4 divides before subtracting the 2.

</details>

## Go deeper
- [The Python Tutorial: An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. Its first part, "Using Python as a Calculator", shows more examples of `+ - * / **`, brackets and storing results under names. It does not teach algebra itself, and later parts move on to text and lists. Its examples start with `>>>`: type only the code after `>>>`.
- [The Python Language Reference: Operator precedence](https://docs.python.org/3/reference/expressions.html#operator-precedence) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. The official table of which operator Python works out first. It is reference material, written for programmers and listing many operators you do not need yet; look only for `**`, `*`, `/`, `+` and `-`. The same page (section *The power operator*) explains why `-3 ** 2` is -9.
