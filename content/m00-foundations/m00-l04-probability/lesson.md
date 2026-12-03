---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M00-L04"
title: "Probability"
module: "M00"
objectives:
  - "You will be able to compute the probability of an event with equally likely outcomes as favourable outcomes divided by all outcomes, and use the complement rule P(not A) = 1 - P(A)."
  - "You will be able to combine probabilities with the multiplication rule for independent events and the addition rule for events that cannot happen together."
  - "You will be able to compare a theoretical probability with the relative frequency from a seeded simulation and explain why more trials usually bring them closer."
duration_minutes: 75
difficulty: beginner
prerequisites: ["M00-L02"]
outcomes: ["OUT-M00-04"]
context_example: {region: global, description: "A fair six-sided die and a fair coin: the cleanest setting where every outcome can be listed and counted."}
resources: ["RES-PYDOCS-RANDOM-MODULE", "RES-THINKBAYES2-CH01"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Probability

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m00-foundations/m00-l04-probability/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M00-L02 (fractions, formulas, order of operations).*

## How to follow this lesson
Choose the way that suits you. Lesson M00-L01 explains the three ways in detail.

1. **Read only.** No account and no installation. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. No account and no installation; the first run downloads the Python runtime (several megabytes), so it may be slow on a weak connection.
3. **Run the full notebook.** In Google Colab (needs a free Google account) or in Jupyter on your own computer (needs Python installed).

Probabilities in this lesson are written both as fractions and as decimals, for example 1/6 (about 0.167).

## Learning goals
By the end of this lesson:
1. You will be able to compute the probability of an event with equally likely outcomes as favourable outcomes divided by all outcomes, and use the complement rule P(not A) = 1 - P(A).
2. You will be able to combine probabilities with the multiplication rule for independent events and the addition rule for events that cannot happen together.
3. You will be able to compare a theoretical probability with the relative frequency from a seeded simulation and explain why more trials usually bring them closer.

## Why it matters
Compare two questions:

- "Will it rain tomorrow?"
- "Will this die show a 6?"

You cannot answer either with a sure yes or no. But you can say **how likely** each one is. For the die, you can even work it out exactly: 1 chance in 6.

**Probability** is a number that says how likely something is. Machine learning uses it everywhere. A spam filter does not say "this is spam"; it says, for example, "this message is spam with probability 0.97". A weather model says, for example, "70% chance of rain". To read these numbers correctly, and to avoid common traps, you need the few rules in this lesson.

We use a fair die and a fair coin because every possible result can be listed and counted. The same rules work for cricket tosses, e-mails and medical tests.

## Intuition first
Roll a fair die. It can show 1, 2, 3, 4, 5 or 6. Each possible result is an **outcome**. The list of all outcomes is the **sample space**. "Fair" means every outcome is **equally likely**.

An **event** is a group of outcomes you are interested in, for example "the die shows 4 or higher". The outcomes in the event are the **favourable** outcomes.

With equally likely outcomes, the probability of an event is

P(event) = (number of favourable outcomes) / (number of all outcomes)

![Six squares labelled 1 to 6; the squares 4, 5 and 6 are hatched with a thick border. P(4 or higher) = 3 / 6 = 1 / 2.](die-sample-space.svg)

**Text description of the diagram.** Six squares in a row show the sample space of one roll: 1, 2, 3, 4, 5, 6. The squares 4, 5 and 6 have a thick border and diagonal hatching; they are the favourable outcomes for the event "4 or higher". Below: P(4 or higher) = favourable / all = 3 / 6 = 1 / 2 (0.5). Each single outcome has probability 1/6, and all six together have probability 1.

Every probability is a number **from 0 to 1**:

- 0 means impossible (the die shows 7: no favourable outcomes, 0/6 = 0);
- 1 means certain (the die shows a number from 1 to 6: 6/6 = 1);
- 0.5 means "as likely as not".

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed.

### Step 1 -- favourable outcomes divided by all outcomes
What is the probability that a die shows an **even** number? The even outcomes are 2, 4 and 6: 3 favourable outcomes out of 6.

```python
print(3 / 6)
```

```text
0.5
```

So P(even) = 3/6 = 1/2 = 0.5.

Careful: "two possible results" does **not** automatically mean 1/2. "The die shows a 6, or it does not" has two possible results, but they are not equally likely: one result covers 1 outcome, the other covers 5. Always count equally likely outcomes.

### Step 2 -- the complement rule
The **complement** of an event A is "not A": everything else. The outcomes either are in A or are not, so the two probabilities add up to 1. That gives the **complement rule**:

P(not A) = 1 - P(A)

The die does **not** show a 6: P(not 6) = 1 - 1/6 = 5/6. A spam filter's view of e-mail: if 2 out of every 100 messages are spam (a made-up rate), a random message is **not** spam with probability 1 - 2/100.

```python
print(1 - 1 / 6)
print(1 - 2 / 100)
```

```text
0.8333333333333334
0.98
```

Python shows `0.8333333333333334` for 5/6 (about 0.833). The last digit is a tiny rounding effect of how computers store decimals; you can ignore it. The second line, 0.98, is the chance that a message is not spam.

### Step 3 -- AND: the multiplication rule for independent events
Two events are **independent** when one does not change the chances of the other. Two tosses of a coin are independent: the coin does not remember the first toss.

Toss a fair coin twice. There are 4 equally likely outcomes (H = heads, T = tails):

| First toss | Second toss | Outcome |
|---|---|---|
| H | H | HH |
| H | T | HT |
| T | H | TH |
| T | T | TT |

Two heads (HH) is 1 outcome out of 4, so P(two heads) = 1/4. The **multiplication rule** gives the same answer without the table: for independent events,

P(A and B) = P(A) * P(B)

Before a cricket match, the captain calls the toss. With a fair coin, the chance of winning the toss in **two** matches in a row is 1/2 * 1/2. And the chance of losing **at least once** is the complement: 1 - 1/4.

```python
print(1 / 2 * 1 / 2)
print(1 - 1 / 2 * 1 / 2)
```

```text
0.25
0.75
```

A coin and a die are also independent. P(heads and an even number) = 1/2 * 3/6:

```python
print(1 / 2 * 3 / 6)
```

```text
0.25
```

The rule needs independence. If you draw two cards from a pack **without putting the first one back**, the first draw changes what is left, so the draws are **not** independent. You will meet that case in a later module.

### Step 4 -- OR: the addition rule for events that cannot happen together
Two events **cannot happen together** (they are *mutually exclusive*) when no outcome belongs to both. "Even" and "a 5" cannot happen together on one roll. For such events,

P(A or B) = P(A) + P(B)

P(even or 5) = 3/6 + 1/6 = 4/6. Check by counting: the outcomes 2, 4, 5, 6 are favourable, 4 out of 6.

```python
print(3 / 6 + 1 / 6)
```

```text
0.6666666666666666
```

**Warning:** the addition rule is only for events that **cannot** happen together. "Even" and "greater than 3" overlap: 4 and 6 are in both. Adding gives the wrong answer, because 4 and 6 are counted twice:

```python
print(3 / 6 + 3 / 6)
print(4 / 6)
```

```text
1.0
0.6666666666666666
```

Adding says 1.0 (certain!), but a roll of 1 or 3 is neither even nor greater than 3. Counting gives the right answer: 2, 4, 5, 6 are favourable, so 4/6. If adding probabilities ever gives more than 1, you have counted something twice.

### Step 5 -- theory versus simulation
The probabilities above are **theoretical**: worked out by counting. You can also **estimate** a probability by experiment: roll a die many times and count. The **relative frequency** of sixes is

relative frequency = (number of sixes) / (number of rolls)

A computer can "roll" a die for us. This is called a **simulation**. The next cell is pre-written. You are **not** expected to understand its code yet (it uses `import`, a loop and `if`, which module M01 teaches). What it does, in words: roll a die `n_trials` times, count the sixes, and print the count and the relative frequency.

The computer's "random" numbers come from a fixed calculation that starts from a number called the **seed**. The line `random.seed(2)` fixes the seed, so the cell gives the **same** rolls every time you run it, and your output matches this page. Change the seed and you get different rolls.

```python
import random

random.seed(2)          # fixed seed: the same "random" rolls every time
n_trials = 60
sixes = 0
for roll_number in range(n_trials):
    if random.randint(1, 6) == 6:
        sixes = sixes + 1
estimate = sixes / n_trials
print("rolls:", n_trials, " sixes:", sixes, " relative frequency:", estimate)
```

```text
rolls: 60  sixes: 7  relative frequency: 0.11666666666666667
```

Theory says 60 * 1/6 = 10 sixes. The simulation got 7 (relative frequency about 0.117, not 0.167). That is normal: with few trials, the relative frequency can be some way from the probability. Now 600 rolls, with the same seed:

```python
import random

random.seed(2)          # fixed seed: the same "random" rolls every time
n_trials = 600
sixes = 0
for roll_number in range(n_trials):
    if random.randint(1, 6) == 6:
        sixes = sixes + 1
estimate = sixes / n_trials
print("rolls:", n_trials, " sixes:", sixes, " relative frequency:", estimate)
```

```text
rolls: 600  sixes: 109  relative frequency: 0.18166666666666667
```

The relative frequency 0.182 is closer to 1/6 (about 0.167). With **more trials**, the relative frequency **usually** gets closer to the theoretical probability. "Usually", not "always": with randomness, a single run can still be a bit unlucky. You will try 10000 rolls in the challenge.

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). Each one has an automatic check that tells you if you are right. Fractions such as `3 / 8` or `1 - 2 / 5` are fine answers; the checks allow for tiny rounding differences in decimals.

**In the notebook:** replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so put all your lines in the box. You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**A high roll, and not a six.** For one roll of a fair die:

- `p_high`: the probability that the die shows 5 or 6. Count the favourable outcomes.
- `p_not_six`: the probability that the die does **not** show 6. Use the complement rule.

### Practice
**AND and OR.**

- `p_two_tosses`: the probability of winning two independent tosses of a fair coin (both calls right).
- `p_one_or_two`: the probability that one roll of a fair die shows 1 or 2. These two results cannot happen together.

Think first: which one is an AND, and which one is an OR?

### Challenge
**Theory versus simulation.**

The starter contains the pre-written simulation from Step 5. It starts with `n_trials = 60`.

1. Change `n_trials = 60` to **at least 10000** (not above 1000000, or the code becomes slow).
2. `expected_sixes`: how many sixes theory expects for **your** number of rolls. Write it with the name `n_trials`, not a typed number, so it is right for any number of rolls.
3. Run the code and read the printed relative frequency. Then set `closer = ...` to 1 if your relative frequency is closer to 1/6 than the 60-roll value 0.117 from Step 5, or 2 if it is not.

The check tests the number of trials, your expected count, your answer for `closer`, and that the simulation's relative frequency is within 0.01 of 1/6. Think about why: more trials usually bring the relative frequency closer to the probability.

## Common mistakes

### Thinking the next result is "due" (the gambler's fallacy)
**What happens:** after five heads in a row, you feel that tails is now more likely. **Why:** long streaks feel unusual, so it seems they must be "corrected". But the tosses are independent; the coin does not remember. **Fix:** for each new toss of a fair coin, P(heads) = 1/2, whatever happened before.

### Assuming two possible results means 50/50
**What happens:** "either the die shows 6 or it does not, so it is 1/2". **Why:** two possible results are not always equally likely. **Fix:** list the equally likely outcomes and count: "6" is 1 outcome and "not 6" is 5 outcomes, so P(6) = 1/6.

### Adding probabilities of events that can happen together
**What happens:** P(even or greater than 3) is computed as 3/6 + 3/6 = 1, which says it is certain. **Why:** the outcomes 4 and 6 are in both events and are counted twice. **Fix:** use the addition rule only for events that cannot happen together. Otherwise, list the favourable outcomes and count each one once: 2, 4, 5, 6 gives 4/6. A probability above 1 is always a sign of this mistake.

### Expecting a simulation to match the theory exactly
**What happens:** 60 simulated rolls give 7 sixes, and you think the simulation (or the theory) is wrong because it is not 10. **Why:** relative frequencies vary, especially with few trials. **Fix:** compare after many trials, and expect "close", not "equal". With a fixed seed, the result is repeatable, but still not exactly 1/6.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** You roll a fair six-sided die. What is the probability that it shows an even number?

- **A.** 1/6 (about 0.167)
- **B.** 1/3 (about 0.333)
- **C.** 1/2 (0.5)
- **D.** 3

<details><summary>Show answer</summary>

**Answer:** C. 1/2 (0.5)

The even outcomes are 2, 4 and 6: 3 favourable outcomes out of 6 equally likely ones, so P = 3/6 = 1/2. 1/6 is the chance of one particular number. 3 is the count of favourable outcomes, not a probability (a probability is never above 1). 1/3 would be 2 favourable outcomes out of 6.

</details>

**Question 2.** A fair coin has landed heads five times in a row. What is the probability that the next toss is heads?

- **A.** Less than 1/2, because tails is "due"
- **B.** 1/2
- **C.** More than 1/2, because heads is on a streak
- **D.** 1/32

<details><summary>Show answer</summary>

**Answer:** B. 1/2

Tosses of a fair coin are independent: the coin does not remember the past, so the next toss is still heads with probability 1/2. Believing tails is "due" is called the gambler's fallacy. 1/32 = (1/2) ** 5 is the probability of five heads in a row, worked out BEFORE any toss; it is not the chance of the next toss.

</details>

**Question 3.** You toss a fair coin and roll a fair die. What is the probability of heads AND a six?

- **A.** 1/2
- **B.** 2/3 (1/2 + 1/6)
- **C.** 1/8
- **D.** 1/12

<details><summary>Show answer</summary>

**Answer:** D. 1/12

The coin and the die do not affect each other (they are independent), so multiply: 1/2 * 1/6 = 1/12. You can also count: there are 2 * 6 = 12 equally likely pairs, and only (heads, 6) is favourable. Adding (2/3) is the rule for "OR" with events that cannot happen together, not for "AND".

</details>

**Question 4.** The theoretical probability of a six is 1/6, so 60 rolls should give about 10 sixes. The seeded simulation in this lesson (seed 2) rolled a die 60 times and got 7 sixes. Why not exactly 10?

- **A.** The relative frequency varies from run to run, and with only 60 rolls it can easily be some way from 1/6.
- **B.** The simulation has a mistake; a correct simulation always gives exactly 10.
- **C.** The die in the simulation is not fair.
- **D.** Probability theory only works for coins, not for dice.

<details><summary>Show answer</summary>

**Answer:** A. The relative frequency varies from run to run, and with only 60 rolls it can easily be some way from 1/6.

A probability says what happens on average over many trials, not exactly in a few. With 60 rolls, getting 7 (or 13) sixes is quite normal. With more trials the relative frequency usually gets closer to 1/6: with the same seed, 10000 rolls give 1692 sixes, a relative frequency of 0.1692. Nothing is wrong with the simulation or the die.

</details>

**Question 5.** True or false: a probability of 1.2 is possible if two events are both very likely.

<details><summary>Show answer</summary>

**Answer:** False

Every probability is between 0 (impossible) and 1 (certain). A value like 1.2 is a warning sign that you added the probabilities of events that can happen together, so some outcomes were counted twice.

</details>

## Go deeper
- [Python documentation: random -- Generate pseudo-random numbers](https://docs.python.org/3/library/random.html) -- Python Software Foundation; free public documentation, no account needed; licensed under the PSF License Version 2. The reference page of the `random` module used in the simulation, including `random.seed()` and `random.randint()`. It is written for programmers; read it after module M01. Its "Examples" section has more simulations.
- [Think Bayes, 2nd edition, Chapter 1: Probability](https://allendowney.github.io/ThinkBayes2/chap01.html) -- a free online book by Allen B. Downey; free to read, no account needed. It is licensed CC BY-NC-SA 4.0 (non-commercial), so we only link to it. A stretch resource: it explains probability by counting rows in a table of data, and goes on to *conditional* probability (the chance of A when you already know B), which this course teaches later. It uses the pandas library, which you will meet in module M02.
