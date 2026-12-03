---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M00-L05"
title: "Slopes and derivatives (intuition only)"
module: "M00"
objectives:
  - "You will be able to compute the slope of a straight line from two points as change in output divided by change in input, and state its units (for example km per hour)."
  - "You will be able to estimate the slope of a curve at a point with (f(x + h) - f(x)) / h for shrinking h, and describe the derivative as the value these slopes approach."
  - "You will be able to use the sign of a slope to decide in which direction to change x so that a function gets smaller, and take one gradient-descent step x_new = x - step_size * slope."
duration_minutes: 60
difficulty: beginner
prerequisites: ["M00-L02"]
outcomes: ["OUT-M00-05"]
context_example: {region: india, description: "A suburban train's distance from the starting station over time (synthetic timetable): average speed between two stations is a slope; the speedometer reading is the derivative."}
resources: ["RES-PYDOCS-TUTORIAL-FLOAT", "RES-NUMPY-GRADIENT"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Slopes and derivatives (intuition only)

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m00-foundations/m00-l05-slopes-and-derivatives/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 60 minutes (less if you only read). Prerequisites: M00-L02 (functions, f(x), straight lines and slope from a table).*

## How to follow this lesson
Choose the way that suits you. Lesson M00-L01 explains the three ways in detail.

1. **Read only.** No account and no installation. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. No account and no installation; the first run downloads the Python runtime (several megabytes), so it may be slow on a weak connection.
3. **Run the full notebook.** In Google Colab (needs a free Google account) or in Jupyter on your own computer (needs Python installed).

**This lesson is intuition only.** You will not learn calculus rules or symbols. You only need f(x) from M00-L02, a small number h, and arithmetic. Every formula is written in words and in Python.

## Learning goals
By the end of this lesson:
1. You will be able to compute the slope of a straight line from two points as change in output divided by change in input, and state its units (for example km per hour).
2. You will be able to estimate the slope of a curve at a point with (f(x + h) - f(x)) / h for shrinking h, and describe the derivative as the value these slopes approach.
3. You will be able to use the sign of a slope to decide in which direction to change x so that a function gets smaller, and take one gradient-descent step x_new = x - step_size * slope.

## Why it matters
A train leaves the first station. (The timetable in this lesson is made up.) Two hours later it is 90 km out; four hours after the start it is 250 km out. Its **average speed** between those two moments is easy: 160 km in 2 hours, 80 km per hour.

But the driver's speedometer shows something different: the speed **right now**, at this moment. When the train speeds up or slows down, the speedometer reading changes from moment to moment.

- The average speed between two times is a **slope**: change in distance divided by change in time.
- The speedometer reading is a **derivative**: the slope at one single moment.

Why does machine learning care? Training a model means making its **error** as small as possible. Imagine walking downhill in thick fog. You cannot see the bottom of the valley, but you can feel which way the ground slopes under your feet, so you take a step downhill, and then another. A model does the same with its error: it measures the slope and steps "downhill". This method is called **gradient descent**, and you will take your first step of it in this lesson.

## Intuition first
On a **straight line**, the slope is the same everywhere (M00-L02): "change in output for each step of 1 in the input".

A **curve** is different: it is steeper in some places and flatter in others. So a curve does not have one slope; it has a slope **at each point**.

How do you find the slope at one point? Take a second point a small distance **h** to the right, draw the straight line through the two points, and compute its slope. Then move the second point closer (make h smaller) and do it again. The lines get closer and closer to the line that just **touches** the curve at your point, called the **tangent**. The slope of the tangent is the **derivative** at that point.

![The curve f(x) = x ** 2 with three lines through the point (1, 1): a line to (2, 4) with slope 3, a dashed line to (1.5, 2.25) with slope 2.5, and the tangent with slope 2. A flat line at the bottom of the curve has slope 0.](secant-tangent.svg)

**Text description of the diagram.** The U-shaped curve f(x) = x ** 2 is drawn for x from -1 to about 2.2. At the point (1, 1) three straight lines are drawn. A thin line goes through (1, 1) and (2, 4); it is labelled "h = 1: slope 3". A dashed line goes through (1, 1) and (1.5, 2.25); it is labelled "h = 0.5: slope 2.5". A thick line just touches the curve at (1, 1); it is the tangent, labelled "slope 2 (the derivative at x = 1)". As the second point moves closer (h = 1, then 0.5), the slopes (3, then 2.5) get closer to 2. At the bottom of the curve, x = 0, a short flat line is labelled "slope 0". The same slopes are printed as a table in Step 2 below.

Notice the **sign** of the slope. Right of the bottom, the curve goes up: positive slope. Left of the bottom, it goes down: negative slope. At the bottom it is flat: slope 0. This sign tells you which way is downhill.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- slope of a straight line, with units
The train is 90 km out after 2 hours and 250 km out after 4 hours. The slope between these two points is

slope = (change in output) / (change in input) = (250 - 90) / (4 - 2)

```python
print((250 - 90) / (4 - 2))
```

```text
80.0
```

The **units** of a slope are "units of output **per** unit of input". Here the output is in km and the input is in hours, so the slope is 80 **km per hour**: a speed. For a business, if the output is cost in rupees and the input is the number of items made, the slope is in rupees per item.

A common mistake is to divide the output by the input at **one** point:

```python
print(250 / 4)
```

```text
62.5
```

62.5 is not the speed between the two times: it ignores where the train was at 2 hours. A slope always needs **two points** and two **changes**.

### Step 2 -- the slope of a curve at a point
Take the curve f(x) = x ** 2 and the point x = 1. Choose a small step h. The slope between x and x + h is

(f(x + h) - f(x)) / h

In Python, with x = 1: `((1 + h) ** 2 - 1 ** 2) / h`. Here are the slopes for h = 0.1, 0.01 and 0.001. (The `" "` pieces only line up the columns.)

```python
print("h      slope between x = 1 and x = 1 + h")
print(0.1, "  ", ((1 + 0.1) ** 2 - 1 ** 2) / 0.1)
print(0.01, " ", ((1 + 0.01) ** 2 - 1 ** 2) / 0.01)
print(0.001, "", ((1 + 0.001) ** 2 - 1 ** 2) / 0.001)
```

```text
h      slope between x = 1 and x = 1 + h
0.1    2.100000000000002
0.01   2.0100000000000007
0.001  2.0009999999996975
```

As h gets smaller, the slopes get closer to **2**: 2.1, then 2.01, then 2.001. The value that the slopes approach is the **derivative** of f at x = 1. It is 2. (The digits at the end of each number, such as `...0000002`, are tiny rounding effects; Step 3 explains them.)

The slope of a curve **depends on the point**. At x = -1, on the left side of the U:

```python
print(((-1 + 0.001) ** 2 - (-1) ** 2) / 0.001)
```

```text
-1.998999999999973
```

The slope there is about -2: negative, because the curve goes **down** as x increases.

### Step 3 -- why not h = 0, and why not a tiny h?
Why not put h = 0 straight away? Then both points are the same point, and you divide 0 by 0:

```python
((1 + 0) ** 2 - 1 ** 2) / 0
```

```text
ZeroDivisionError: division by zero
```

A `ZeroDivisionError` means "you tried to divide by zero". 0 / 0 has no value. That is why the derivative is defined as the value the slopes **approach** as h gets small, not the value **at** h = 0.

So is a smaller h always better? No. Computers store decimal numbers with about 16 significant digits, and very small differences get lost in rounding (this is called *floating-point* rounding). With h = 1e-15 (which means 0.000000000000001):

```python
print(((1 + 1e-15) ** 2 - 1 ** 2) / 1e-15)
```

```text
2.220446049250313
```

The answer should be very close to 2, but it is 2.22: about 11% wrong. In practice, an h such as 0.001 or 0.0001 is a good choice for this kind of estimate.

### Step 4 -- the downhill rule and one step of gradient descent
Now the useful part. Take f(x) = (x - 2) ** 2, a U-shaped curve with its lowest point at x = 2. Pretend we do not know where the lowest point is, as in the fog. We stand at x = 5. First, estimate the slope there:

```python
print(((5 + 0.001 - 2) ** 2 - (5 - 2) ** 2) / 0.001)
```

```text
6.001000000001255
```

The slope is about 6. It is **positive**, so f goes **up** when x goes up. To make f smaller, x must go **down**. The rule:

- slope positive -> decrease x;
- slope negative -> increase x;
- in both cases: **move against the slope**.

**Gradient descent** turns this rule into one formula:

x_new = x - step_size * slope

The **step size** is a small positive number that you choose; it controls how far you move. With step_size = 0.25 and slope = 6:

```python
x = 5
slope = 6
step_size = 0.25
x_new = x - step_size * slope
print("x_new:", x_new)
print("f before:", (x - 2) ** 2, "  f after:", (x_new - 2) ** 2)
```

```text
x_new: 3.5
f before: 9   f after: 2.25
```

x went from 5 down to 3.5, and f went from 9 down to 2.25. One step downhill. Take a second step from x = 3.5, where the slope is 3 (you can estimate it as in Step 2):

```python
x = 3.5
slope = 3
x_new = x - step_size * slope
print("x_new:", x_new)
print("f before:", (x - 2) ** 2, "  f after:", (x_new - 2) ** 2)
```

```text
x_new: 2.75
f before: 2.25   f after: 0.5625
```

f is smaller again (0.5625), and x is closer to 2, the lowest point. The steps get shorter on their own, because the slope gets smaller near the bottom, where the curve is flatter. At the lowest point the slope is 0, and x_new = x: gradient descent stops moving. Model training repeats such steps thousands of times; you will write that loop yourself in module M04.

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). Each one has an automatic check that tells you if you are right. Decimal answers are checked with a small tolerance, so tiny rounding differences do not matter.

**In the notebook:** replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so put all your lines in the box. You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**Average speed of the train.** Another train is 60 km out after 1 hour and 200 km out after 3 hours.

- Set `speed = ...` to its average speed between these two times, as **one** expression: change in distance divided by change in time.
- Set `unit_choice = ...` to the number of the right unit for your answer: 1 for km, 2 for hours, 3 for km per hour.

### Practice
**Shrinking h for f(x) = x ** 2 at x = 3.**

- `slope_h1`: the slope between x = 3 and x = 3 + h with h = 0.1.
- `slope_h2`: the same with h = 0.001.
- `derivative_guess`: the whole number these slopes approach.

Write the slopes as expressions, like the ones in Step 2, with 3 in place of 1.

### Challenge
**One step of gradient descent.** For f(x) = (x - 4) ** 2 you stand at x = 1. The step size is 0.1. The starter has `x = 1` and `step_size = 0.1`.

1. `slope`: estimate the slope at x = 1 as in Step 2, with h = 0.001.
2. `direction`: +1 if x should increase to make f smaller, -1 if it should decrease.
3. `x_new`: x after one gradient-descent step, written with the names `x`, `step_size` and `slope`.

## Common mistakes

### Dividing y by x at one point
**What happens:** for a train at 250 km after 4 hours, you say the speed is 250 / 4 = 62.5 km per hour. **Why:** a slope looks like "something divided by something", but it is a ratio of **changes**. **Fix:** always use two points: (change in output) / (change in input), for example (250 - 90) / (4 - 2) = 80.

### Thinking a curve has one slope everywhere
**What happens:** you compute a slope at one point of a curve and use it everywhere. **Why:** on a straight line that works; on a curve it does not. **Fix:** remember that a curve's slope depends on the point: f(x) = x ** 2 has slope about 2 at x = 1, about 6 at x = 3 and about -2 at x = -1.

### Setting h = 0, or making h tiny
**What happens:** h = 0 stops with `ZeroDivisionError: division by zero`; h = 1e-15 gives 2.22 instead of about 2. **Why:** 0 / 0 has no value, and extremely small differences are lost in floating-point rounding. **Fix:** use a small but sensible h, such as 0.001, and look at the value the slopes approach as h shrinks.

### Moving with the slope instead of against it
**What happens:** the slope is -6 and you decrease x, and f gets bigger. **Why:** a negative slope means f goes **down** when x goes **up**. **Fix:** move against the slope. The formula x_new = x - step_size * slope does it for you: minus a negative number is plus, so x increases.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A straight line goes through the points (0, 2) and (4, 10). What is its slope?

- **A.** 2
- **B.** 2.5
- **C.** 3
- **D.** 8

<details><summary>Show answer</summary>

**Answer:** A. 2

Slope = change in output / change in input = (10 - 2) / (4 - 0) = 8 / 4 = 2. 2.5 is 10 / 4, the output divided by the input at one point (y / x), which is not a slope. 8 is only the change in output, not yet divided by the change in input.

</details>

**Question 2.** This code estimates the slope of f(x) = x ** 2 at x = 2 with h = 0.01. `round(value, 2)` rounds a value to 2 decimal places. What does it print?

```python
print(round((2.01 ** 2 - 2 ** 2) / 0.01, 2))
```

<details><summary>Show answer</summary>

**Answer:** `4.01`

2.01 ** 2 is 4.0401, so the change in output is 0.0401, and 0.0401 / 0.01 = 4.01. Without round(), Python prints 4.009999999999891 because of tiny floating-point rounding. The derivative at x = 2 is 4; with smaller h the estimates get closer to 4.

</details>

**Question 3.** To find the slope of a curve at a point, why not simply put h = 0 in (f(x + h) - f(x)) / h?

- **A.** h = 0 would work and give the exact derivative.
- **B.** Because then you divide 0 by 0, which has no value; Python stops with a ZeroDivisionError.
- **C.** h = 0 works, but it is slower to compute.
- **D.** With h = 0 the slope is always 0.

<details><summary>Show answer</summary>

**Answer:** B. Because then you divide 0 by 0, which has no value; Python stops with a ZeroDivisionError.

With h = 0 the two points are the same point: the top is f(x) - f(x) = 0 and the bottom is 0, and 0 / 0 has no value. That is why we use smaller and smaller h and look at the value the slopes approach. (Too tiny an h, such as 1e-15, also goes wrong, because of floating-point rounding.)

</details>

**Question 4.** At the current x, the slope of a function f is +3. To make f smaller, should x go up or down?

- **A.** It does not matter.
- **B.** Up: move with the slope.
- **C.** Down: move against the slope.
- **D.** Keep x the same: a slope of +3 means you are at the lowest point.

<details><summary>Show answer</summary>

**Answer:** C. Down: move against the slope.

A positive slope means f goes up when x goes up. So to go downhill, decrease x. The gradient-descent step does exactly this: x_new = x - step_size * slope, and minus a positive number makes x smaller. At the lowest point the slope is 0, not +3.

</details>

**Question 5.** True or false: at the lowest point of a smooth U-shaped curve, the slope is 0.

<details><summary>Show answer</summary>

**Answer:** True

Just left of the bottom the curve goes down (negative slope), just right of it the curve goes up (positive slope). Exactly at the bottom the curve is flat: slope 0. That is why gradient descent takes smaller and smaller steps as it gets near the lowest point.

</details>

## Go deeper
- [The Python Tutorial: Floating-Point Arithmetic: Issues and Limitations](https://docs.python.org/3/tutorial/floatingpoint.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. Explains why decimals such as 0.1 cannot be stored exactly and why results like `2.100000000000002` appear. It explains why a tiny h goes wrong (Step 3). Some parts talk about binary fractions; you can skip them.
- [NumPy reference: numpy.gradient](https://numpy.org/doc/stable/reference/generated/numpy.gradient.html) -- NumPy Developers; free public documentation, no account needed. The NumPy project publishes its code under the BSD-3-Clause licence; the licence statement does not mention the documentation, so we only link to it. A look-ahead: a NumPy function that estimates slopes from a table of values, the same idea as Step 2. It is intermediate reference material that uses NumPy code; keep it for after module M02.
