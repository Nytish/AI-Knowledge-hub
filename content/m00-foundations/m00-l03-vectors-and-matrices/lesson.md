---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M00-L03"
title: "Vectors and matrices"
module: "M00"
objectives:
  - "You will be able to write a data point as a vector and compute vector addition and multiplication by a number (scalar) component by component."
  - "You will be able to compute the dot product of two vectors of the same length and interpret it as a weighted sum, such as the total of a bill."
  - "You will be able to state the shape of a matrix as rows x columns, decide whether a matrix-vector product is defined, and compute it."
duration_minutes: 80
difficulty: beginner
prerequisites: ["M00-L02"]
outcomes: ["OUT-M00-03"]
context_example: {region: india, description: "A kirana (corner) shop bill (synthetic): quantities of rice, dal and oil as one vector, prices in rupees as another; the dot product is the bill."}
resources: ["RES-NUMPY-DOCS", "RES-NUMPY-QUICKSTART"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Vectors and matrices

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m00-foundations/m00-l03-vectors-and-matrices/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M00-L02 (formulas, substitution, order of operations).*

## How to follow this lesson
Choose the way that suits you. Lesson M00-L01 explains the three ways in detail.

1. **Read only.** No account and no installation. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. No account and no installation; the first run downloads the Python runtime (several megabytes), so it may be slow on a weak connection.
3. **Run the full notebook.** In Google Colab (needs a free Google account) or in Jupyter on your own computer (needs Python installed).

In this lesson, Python is used only as a calculator. You type each calculation yourself, so you can see every step.

## Learning goals
By the end of this lesson:
1. You will be able to write a data point as a vector and compute vector addition and multiplication by a number (scalar) component by component.
2. You will be able to compute the dot product of two vectors of the same length and interpret it as a weighted sum, such as the total of a bill.
3. You will be able to state the shape of a matrix as rows x columns, decide whether a matrix-vector product is defined, and compute it.

## Why it matters
You buy groceries at a kirana shop (a small corner shop). (The prices in this lesson are made up.)

| Item | Quantity | Price per unit (rupees) |
|---|---|---|
| rice (kg) | 5 | 40 |
| dal (kg) | 2 | 120 |
| oil (litre) | 1 | 150 |

The shopkeeper works out the bill: 5 * 40 + 2 * 120 + 1 * 150.

```python
print(5 * 40 + 2 * 120 + 1 * 150)
```

```text
590
```

Look at what the shopkeeper did. There are **two lists of numbers**: the quantities (5, 2, 1) and the prices (40, 120, 150). They multiplied matching numbers, then added the results. In this lesson you will learn the names for these ideas: a list of numbers is a **vector**, and "multiply matching numbers, then add" is the **dot product**.

Machine learning works the same way. Each data point (a house, a patient, a photo) is stored as a vector of numbers. A simple model makes a prediction by taking the dot product of that vector with a vector of **weights**, just as the bill is the dot product of quantities and prices. A whole table of data points is a **matrix**.

## Intuition first
A **vector** is an ordered list of numbers that describes one thing. Each number is a **component**. The order matters: the first component always means the same thing (here, kg of rice).

- Your shopping: quantities = (5, 2, 1) -- rice, dal, oil.
- A place on a map: position = (1, 3) -- 1 step east, 3 steps north.

Picture a vector as an **arrow** on a map. The vector (4, 1) means "go 4 steps east and 1 step north". **Adding** two vectors means doing one move after the other. **Multiplying a vector by a number** (called a **scalar**) means making the same move longer or shorter: 2 * (4, 1) is the same direction, twice as far. (Multiplying by a negative number turns the arrow round.)

![On a grid, an arrow from (0, 0) to (1, 3), then a thick arrow from (1, 3) by the move (4, 1) to (5, 4); a dashed arrow goes straight from (0, 0) to (5, 4), the sum.](vector-addition.svg)

**Text description of the diagram.** A grid shows east steps from 0 to 8 along the bottom and north steps from 0 to 5 up the side. A thin arrow goes from the corner (0, 0) to the start position (1, 3). A thick arrow labelled "move (4, 1)" goes from (1, 3) to (5, 4): 4 steps east and 1 step north. A dashed arrow labelled "sum: (1, 3) + (4, 1)" goes straight from (0, 0) to the new position (5, 4). The east parts add up (1 + 4 = 5) and the north parts add up (3 + 1 = 4) separately.

A **matrix** is a table of numbers: several vectors stacked as rows. A table of marks, with one row per student and one column per subject, is a matrix.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- a data point as a vector
We write a vector in round brackets, with its components separated by commas. The shopping is the vector

quantities = (5, 2, 1)

It has 3 components, so its **length** is 3. (Length here means "how many components", not a distance.) A vector is useful only together with the meaning of each position:

| Position | 1st | 2nd | 3rd |
|---|---|---|---|
| Meaning | rice (kg) | dal (kg) | oil (litre) |
| quantities | 5 | 2 | 1 |
| prices | 40 | 120 | 150 |

### Step 2 -- adding vectors
To add two vectors, add **matching components**: first with first, second with second. The start position (1, 3) plus the move (4, 1) is

(1, 3) + (4, 1) = (1 + 4, 3 + 1) = (5, 4)

```python
print("new position:", 1 + 4, 3 + 1)
```

```text
new position: 5 4
```

Python prints the two components separated by a space. You can only add vectors of the **same length**: (1, 3) + (4, 1, 2) has no meaning, because the third number has no partner.

### Step 3 -- multiplying a vector by a scalar
A **scalar** is a single ordinary number. To multiply a vector by a scalar, multiply **every component** by it:

2 * (4, 1) = (2 * 4, 2 * 1) = (8, 2)

```python
print("2 * move:", 2 * 4, 2 * 1)
print("3 * move:", 3 * 4, 3 * 1)
```

```text
2 * move: 8 2
3 * move: 12 3
```

The direction stays the same; the arrow gets 2 or 3 times longer. (Multiplying by a negative number turns the arrow round.) In the shop: if you buy the same shopping for 3 weeks, the quantities become 3 * (5, 2, 1) = (15, 6, 3).

### Step 4 -- the dot product: multiply matching parts, then add
The **dot product** of two vectors of the same length has two stages:

1. Multiply matching components.
2. Add up the results.

First stage only, for quantities (5, 2, 1) and prices (40, 120, 150):

```python
print("products:", 5 * 40, 2 * 120, 1 * 150)
```

```text
products: 200 240 150
```

These three products are 200 rupees for rice, 240 for dal and 150 for oil. The second stage adds them:

```python
print("bill:", 5 * 40 + 2 * 120 + 1 * 150)
```

```text
bill: 590
```

Written in full: (5, 2, 1) . (40, 120, 150) = 5 * 40 + 2 * 120 + 1 * 150 = 200 + 240 + 150 = 590. (The dot between the two vectors gives the dot product its name.)

The dot product is a **single number**, not a vector. You can read it as a **weighted sum**: each quantity is "weighted" by its price. A bigger price makes that item count more in the total.

### Step 5 -- a matrix and its shape
Here are the (made-up) marks of three students in two subjects:

```python
print("student   maths  science")
print("A           80      60")
print("B           70      90")
print("C           50     100")
```

```text
student   maths  science
A           80      60
B           70      90
C           50     100
```

As a matrix, without the labels:

| | maths | science |
|---|---|---|
| row 1 (A) | 80 | 60 |
| row 2 (B) | 70 | 90 |
| row 3 (C) | 50 | 100 |

A **row** goes across; a **column** goes down. The **shape** of a matrix is written **rows x columns** (read "3 by 2"). This matrix has 3 rows and 2 columns, so its shape is **3 x 2**. Rows always come first.

### Step 6 -- matrix times vector: one dot product per row
The teacher wants a weighted score: maths counts double. The weights vector is (2, 1): maths weight 2, science weight 1.

To multiply a matrix by a vector, take the **dot product of each row with the vector**. Each row gives one number:

- A: (80, 60) . (2, 1) = 80 * 2 + 60 * 1 = 220
- B: (70, 90) . (2, 1) = 70 * 2 + 90 * 1 = 230
- C: (50, 100) . (2, 1) = 50 * 2 + 100 * 1 = 200

```python
print("A:", 80 * 2 + 60 * 1)
print("B:", 70 * 2 + 90 * 1)
print("C:", 50 * 2 + 100 * 1)
```

```text
A: 220
B: 230
C: 200
```

The result is a vector with **one component per row**: (220, 230, 200). A 3 x 2 matrix times a vector of length 2 gives a vector of length 3.

**When is it defined?** Each row is paired with the vector component by component. So the vector must have as many components as the matrix has **columns**. Here: 2 columns, and the weights vector has length 2. A weights vector of length 3, such as (2, 1, 1), would not work: the third weight has no mark to multiply.

One more fact for later: you can also multiply two matrices. The order then matters: A times B is usually **not** the same as B times A. You do not need matrix-matrix products in this module.

### Step 7 -- looking ahead: NumPy
In this module you type every calculation by hand, so you see each step. From module M02 you will use **NumPy**, a free Python library (a package of ready-made code) for working with vectors and matrices. With NumPy, a dot product or a matrix-vector product is one short instruction, even for millions of numbers. The rules are exactly the ones in this lesson: same length to add, multiply matching parts then add, rows x columns, columns must match the vector's length.

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). Each one has an automatic check that tells you if you are right. Your answers are numbers or arithmetic expressions (such as `2 + 1`).

**In the notebook:** replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so put all your lines in the box. You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**Add and scale two vectors.** Two vectors: u = (2, 3) and v = (1, 4).

- Set `s1 = ...` and `s2 = ...` to the first and second components of u + v.
- Set `t1 = ...` and `t2 = ...` to the first and second components of 3 * u.

### Practice
**A kirana shop bill as a dot product.** Another customer buys quantities (2, 1, 3) of rice, dal and oil. The prices are (40, 120, 150). Write the bill as **one** arithmetic expression in `bill = ...`.

### Challenge
**Shape and matrix-vector product.** The matrix A has two rows: (1, 2, 0) and (0, 1, 3).

| | col 1 | col 2 | col 3 |
|---|---|---|---|
| row 1 | 1 | 2 | 0 |
| row 2 | 0 | 1 | 3 |

The vector is x = (4, 5, 6).

- Set `rows = ...` and `cols = ...` to the shape of A.
- Set `defined = ...` to 1 if A times x is defined, or 2 if it is not. (Compare the number of columns with the length of x.)
- Set `r1 = ...` and `r2 = ...` to the two components of A times x.

## Common mistakes

### Adding vectors of different lengths
**What happens:** you try to add (1, 3) and (4, 1, 2) and do not know what to do with the 2. **Why:** addition pairs first with first, second with second; a component without a partner has nothing to be added to. **Fix:** check that both vectors have the same length before you add them. If they do not, the sum is not defined.

### Expecting the dot product to be a vector
**What happens:** for (5, 2, 1) . (40, 120, 150) you write (200, 240, 150) and stop. **Why:** that is only the first stage. **Fix:** remember both stages: multiply matching parts, **then add**. The dot product is always one number: here 590, the bill.

### Writing the shape as columns x rows
**What happens:** a table with 3 students (rows) and 2 subjects (columns) is called "2 x 3". **Why:** it is easy to count across first. **Fix:** the convention is always **rows first**: 3 x 2. Say "rows by columns" while you count.

### Multiplying a matrix by a vector that does not fit
**What happens:** you try to multiply a 2 x 3 matrix by a vector of length 2, and the third number of each row has no partner. **Why:** each row is paired with the vector component by component. **Fix:** check first: the number of **columns** of the matrix must equal the **length** of the vector. The result has one component per **row**.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What is (1, 2) + (3, 4)?

- **A.** 10
- **B.** (4, 6)
- **C.** (3, 8)
- **D.** (1, 2, 3, 4)

<details><summary>Show answer</summary>

**Answer:** B. (4, 6)

Vectors are added component by component: first with first, second with second. (1 + 3, 2 + 4) = (4, 6). (3, 8) multiplies instead of adding. 10 adds everything into one number, and (1, 2, 3, 4) only writes the two vectors one after the other.

</details>

**Question 2.** What is the dot product of (1, 2, 3) and (4, 5, 6)?

- **A.** A vector: (4, 10, 18)
- **B.** A vector: (5, 7, 9)
- **C.** A number: 32
- **D.** A number: 21

<details><summary>Show answer</summary>

**Answer:** C. A number: 32

Multiply matching components, then add: 1 * 4 + 2 * 5 + 3 * 6 = 4 + 10 + 18 = 32. The result is one number, not a vector. (4, 10, 18) is only the first half of the work (the products, not yet added). (5, 7, 9) is the vector sum. 21 adds all six numbers.

</details>

**Question 3.** This line computes the dot product of quantities (2, 1, 3) and prices (4, 5, 1). What does it print?

```python
print(2*4 + 1*5 + 3*1)
```

<details><summary>Show answer</summary>

**Answer:** `16`

Multiplication comes before addition: 2*4 = 8, 1*5 = 5 and 3*1 = 3, then 8 + 5 + 3 = 16. This is exactly "multiply matching parts, then add".

</details>

**Question 4.** A table of marks has one row for each of 3 students and one column for each of 4 subjects. What is its shape?

- **A.** 12
- **B.** 4 x 3
- **C.** 7
- **D.** 3 x 4

<details><summary>Show answer</summary>

**Answer:** D. 3 x 4

Shape is always written rows x columns: 3 rows (students) x 4 columns (subjects). 4 x 3 puts the columns first. 7 adds the two numbers, and 12 is the number of entries (3 * 4), not the shape.

</details>

**Question 5.** True or false: a 2 x 3 matrix can multiply a vector of length 2.

<details><summary>Show answer</summary>

**Answer:** False

A 2 x 3 matrix has 3 columns, so each row has 3 numbers. Each row must be paired with the vector component by component, so the vector needs 3 components. With only 2, the third number of each row has no partner, and the product is not defined.

</details>

## Go deeper
These two pages are a look-ahead to module M02. They show vectors and matrices in NumPy code, which you have not learned yet. Read them for the ideas; you do not need to run the code now.

- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) -- NumPy Developers; free public documentation, no account needed. The NumPy project publishes its code under the BSD-3-Clause licence; the licence statement does not mention the documentation, so we only link to it. A long beginner guide; its sections on what an array is and on array shape match Steps 1 and 5 of this lesson.
- [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html) -- NumPy Developers; free public documentation, no account needed; link only, as above. A faster tour. Its "Basic operations" section shows component-by-component arithmetic and the `@` sign for matrix products. It assumes you already know some Python, so keep it for after module M01.
