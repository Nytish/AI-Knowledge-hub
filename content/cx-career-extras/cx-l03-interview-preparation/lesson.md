---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "CX-L03"
title: "Interview preparation"
module: "CX"
objectives:
  - "You will be able to answer core machine-learning concept questions (overfitting, bias-variance, train/validation/test, precision vs recall, data leakage) correctly in two or three sentences, checked by auto-graded practice items."
  - "You will be able to solve a short timed coding task (e.g. computing precision and recall from two lists, or a SQL-style group-and-count in Python) with your own tests, explaining your steps aloud."
  - "You will be able to tell a project story with the STAR pattern (situation, task, action, result) in about 60 seconds, with a measurable result and an honest limitation."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M05-L01", "M02-L06"]
outcomes: ["OUT-CX-03"]
context_example: {region: global, description: "Preparing for a junior data or ML role interview with a concept round, a short coding task and a project discussion."}
resources: ["RES-SKLEARN-MODEL-EVAL", "RES-PYDOCS-TUTORIAL-DATASTRUCTURES"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Interview preparation

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/cx-career-extras/cx-l03-interview-preparation/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes. Prerequisites: M05-L01 (bias-variance and cross-validation) and M02-L06 (SQL basics). Hiring processes differ between countries and companies; this lesson teaches habits that transfer, not tricks for one employer.*

## How to follow this lesson
Every lesson in this course can be followed in three ways. Choose the one that suits you. You can change your choice at any time.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. It needs no account and no installation: Python runs inside your web browser. You find it as the *Exercise runner* in the section **Try it in your browser**, below the exercises on the lesson page. It runs the exercises only: choose an exercise, type your answer in the box, press **Run** to see what it prints and **Check my answer** to check it. The first time you press Run, the browser downloads the Python *runtime* (the program that runs Python in your browser). This is several megabytes, so it may be slow on a weak or paid-per-megabyte connection. If that is a problem, choose option 1.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer. Jupyter is free notebook software; it needs Python installed on your computer.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to answer core machine-learning concept questions (overfitting, bias-variance, train/validation/test, precision vs recall, data leakage) correctly in two or three sentences, checked by auto-graded practice items.
2. You will be able to solve a short timed coding task (e.g. computing precision and recall from two lists, or a SQL-style group-and-count in Python) with your own tests, explaining your steps aloud.
3. You will be able to tell a project story with the STAR pattern (situation, task, action, result) in about 60 seconds, with a measurable result and an honest limitation.

## Why it matters
Many interviews for junior data and machine-learning roles have three parts in some form: questions about concepts, a short coding task, and a conversation about a project you did. A campus placement process may start with a written concept test; an internship application may ask you to present your capstone. The formats vary, but each part tries to learn something specific about you.

Knowing the material is not enough. Candidates who know the answers still struggle when they answer in one word, code in silence, or describe a project with "we did stuff and it worked". Practising the *form* of good answers, with quick feedback, is what this lesson is for. You can practise alone: every exercise checks itself.

## Intuition first
Think about what the interviewer is trying to find out in each round:

![Three boxes for the concept round, the coding round and the project round, each with what it checks and how to answer; an arrow under all three says interviewers want your reasoning, not only the final answer.](interview-rounds.svg)

**Text description of the diagram.** Box 1, **concept round**: it checks whether you understand ideas such as overfitting and can say *why* and *when* they matter. Answer with a definition, an example and when it matters. Box 2, **coding round**: it checks how you solve a small problem. Clarify the task, write small tests, write the code, and explain aloud. Box 3, **project round**: it checks what *you* did and how you judge your own work. Tell a STAR story with a number and an honest limitation. An arrow under all three boxes says: in every round they want to hear your reasoning, not only the final answer.

Three habits follow from this:

- **Explain, do not just state.** "Overfitting" is a word; "the model learned noise in the training data, so it does well there and badly on new data; I check by comparing training and validation scores" is an answer.
- **Think aloud and test small cases.** In a coding round, the interviewer cannot see your thinking unless you say it. Small tests catch your own mistakes before they do.
- **Be honest and specific.** Say "I" for what you did and "we" for team work. Give one number. Name one limitation and what you would do next: that shows judgement.

If you need an accommodation, such as extra time, a written instead of a spoken format, or a break, you can ask for it. Many employers have a process for this; ask the recruiter or the contact person early.

## Worked example
The notebook contains the same steps. The output under each block is what the notebook really printed.

### Step 1 -- concept answers: definition, example, when it matters
Here is a refresher of the five concepts in the three-part form. Read each one aloud; each takes about 20 seconds.

| Concept | Definition | Example | When it matters |
|---|---|---|---|
| Overfitting | The model learns details and noise of the training data, so it does much better on training data than on new data. | A very deep tree that memorises every training row. | Compare training and validation scores; a big gap is the warning sign. |
| Bias-variance | *Bias*: error from a model too simple to capture the pattern. *Variance*: error from a model that changes a lot with the training sample. | A straight line through curved data has high bias; a very deep tree has high variance. | When you choose model complexity: more flexible models usually trade bias for variance. |
| Train / validation / test | Train: fit the model. Validation (or cross-validation): make choices such as hyperparameters. Test: one final, honest score. | Choose a tree depth with cross-validation, then score the chosen model once on the test set. | Whenever you report a score: a score used for choices is no longer an honest estimate. |
| Precision vs recall | Precision: of the cases predicted positive, the share that really are positive. Recall: of the real positive cases, the share the model found. | A screening test that flags everyone has perfect recall and poor precision. | Pick the one whose error is more costly: false alarms (precision) or misses (recall). |
| Data leakage | Information that will not be available at prediction time gets into training. | A refund column used to predict late deliveries, though refunds are issued only after a late delivery. | Check where and when each feature is recorded; fit preprocessing on training data only. |

A full answer for leakage, spoken in two or three sentences:

> Data leakage is when information that will not be available at prediction time gets into training. For example, using a refund column to predict late deliveries, when refunds are only issued after the delivery was late. It matters because it gives great validation scores that fail in real use, so I check where and when each feature is recorded.

### Step 2 -- a coding task: clarify, then write tests first
The task: *count late orders per city, most late first.* Before coding, ask: What does an order look like? (Agreed: a pair `(city, status)`.) What if there are no orders? How are ties ordered? (Agreed: by city name.) Then write small tests whose answers you know.

```python
def late_by_city(orders):
    """Count late orders per city. Returns a list of (city, count), most late first, ties by city name."""
    ...   # not written yet: tests first

# Small tests we can check in our head, written BEFORE the code
tests = [
    ([], []),                                                     # no orders at all
    ([("Pune", "on time")], []),                                  # no late orders
    ([("Lagos", "late"), ("Pune", "late"), ("Lagos", "late")], [("Lagos", 2), ("Pune", 1)]),
    ([("Quito", "late"), ("Accra", "late")], [("Accra", 1), ("Quito", 1)]),   # a tie: by name
]
print(len(tests), "tests written")
```

```text
4 tests written
```

The function body is still `...`: the tests come first. Each test is a pair: an input, and the result we expect.

### Step 3 -- code, run the tests, explain
```python
def late_by_city(orders):
    """Count late orders per city. Returns a list of (city, count), most late first, ties by city name."""
    counts = {}
    for city, status in orders:
        if status == "late":                           # WHERE status = 'late'
            counts[city] = counts.get(city, 0) + 1     # GROUP BY city, COUNT(*)
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))   # ORDER BY count DESC, city

for orders, expected in tests:
    assert late_by_city(orders) == expected, (orders, late_by_city(orders))
print("all", len(tests), "tests pass")
print(late_by_city([("Pune", "late"), ("Lima", "on time"), ("Lima", "late"), ("Pune", "late")]))
```

```text
all 4 tests pass
[('Pune', 2), ('Lima', 1)]
```

Explain it aloud as you write: "I loop over the orders; I keep only the late ones, like SQL's `WHERE`; I count per city in a dictionary, like `GROUP BY city` with `COUNT(*)`; then I sort." The sort uses `key=lambda pair: (-pair[1], pair[0])`. A `lambda` is a small function written in one line: for each `(city, count)` pair it returns `(-count, city)`. Sorting by `-count` puts the largest count first, and the city name breaks ties. If you forget a detail such as `lambda` in an interview, say what you want to do ("sort by count, largest first, then by name"): that is often enough to continue.

### Step 4 -- a weak project story
STAR stands for **situation, task, action, result**. We add a fifth part, **limitation**.

```python
weak_story = {
    "situation": "We had a project.",
    "task": "Make a model.",
    "action": "We tried lots of models and it was great.",
    "result": "It worked really well.",
    "limitation": "",
}
for part, text in weak_story.items():
    print(f"{part:11} {len(text.split()):2} words")
```

```text
situation    4 words
task         3 words
action       9 words
result       4 words
limitation   0 words
```

Every part is vague, the action says only "we", the result has no number, and there is no limitation. An interviewer learns nothing about what this person can do.

### Step 5 -- a strong project story
This is an invented example about a different project (the 18 percent is made up for illustration):

```python
strong_story = {
    "situation": "Our city's bike-sharing scheme kept running out of bikes at some stations every morning.",
    "task": "In a three-person course project, my part was to predict hourly demand per station one day ahead.",
    "action": ("I built a baseline that repeats last week's demand, then I trained a gradient-boosting model "
               "on weather and calendar features and checked it with time-based cross-validation. "
               "I explained the errors per station to my teammates, who built the dashboard."),
    "result": "Our model's average error was 18 percent lower than the baseline's on the last two months of data.",
    "limitation": ("It was only tested on one year of data, so next I would check it on a second year "
                   "before anyone used it for planning."),
}
total = sum(len(text.split()) for text in strong_story.values())
print("total words:", total)
print("number in result:", any(ch.isdigit() for ch in strong_story["result"]))
print("'I' in action:", "I" in strong_story["action"].split())
```

```text
total words: 113
number in result: True
'I' in action: True
```

The situation and task are short. The action is the longest part and says what *I* did, and what the teammates did. The result is a number compared with a baseline. The limitation is honest and names a next step. About 113 words take roughly a minute when spoken calmly (a rough guide: speaking speeds differ).

Two more tips for the project round: prepare one or two questions to ask the interviewer (for example, "How does the team check a model before it is used?"), and never claim team work as only your own.

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). If you only read, work out each answer on paper first; the task text says exactly what the check looks for.

**In the notebook.** For each exercise: replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. You do **not** need to restart the notebook. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). If you see `SyntaxError`, look for a missing bracket, quote or comma in your own cell. When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so keep all the starter lines in the box (each starter already contains everything the exercise needs). You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**Eight concept questions.** Answer each question by setting `answers[question id]` to the letter of the best option: `"a"`, `"b"`, `"c"` or `"d"` (in quotes). The check tells you which questions are wrong, with a hint naming the concept to review. The answer key is stored in a coded form in the check, so reading the check does not give the answers away.

**w1.** A model's error is high on the training data **and** about equally high on the validation data. What is the most likely problem?

- (a) overfitting (high variance)
- (b) underfitting (high bias)
- (c) data leakage
- (d) the test set is too small

**w2.** You are choosing the depth of a decision tree. Which data do you use to compare the depths?

- (a) the test set
- (b) the training set: pick the depth with the lowest training error
- (c) a validation set, or cross-validation on the training data
- (d) all the data together

**w3.** Why should the test set stay untouched until you have chosen your final model?

- (a) so training is faster
- (b) so its score is an honest estimate of performance on new data
- (c) because scikit-learn requires it
- (d) so the model has more training data

**w4.** A spam filter marked 50 e-mails as spam. 45 of them really were spam. Which metric equals 45 / 50 = 0.9?

- (a) recall
- (b) accuracy
- (c) precision
- (d) error rate

**w5.** A shop gives an expensive gift to customers the model predicts will leave. The shop wants as few gifts as possible wasted on customers who would have stayed anyway. Which metric should it watch most?

- (a) recall
- (b) precision
- (c) training accuracy
- (d) the number of features

**w6.** You predict whether an order will arrive late. One column is refund_issued, filled in after customers complain. What is the problem with using it as a feature?

- (a) it is data leakage: it is recorded after the outcome and will not exist at prediction time
- (b) nothing, it is a strong feature
- (c) it causes underfitting
- (d) it must first be scaled

**w7.** Someone scales all the data with StandardScaler and only then splits it into training and test sets. What is wrong?

- (a) nothing, scaling is harmless
- (b) the scaler has seen the test data, a small data leak
- (c) the model will underfit
- (d) StandardScaler only works on test data

**w8.** You make a model more complex (for example, a deeper tree). What usually happens?

- (a) bias goes up and variance goes down
- (b) bias goes down and variance goes up
- (c) both go down
- (d) both go up

### Practice
**Precision and recall from two lists (a timed task: try 15 minutes).** Write `precision_recall(y_true, y_pred, positive)` without scikit-learn. `y_true` holds the real labels, `y_pred` the model's predictions (same length), and `positive` is the label that counts as positive (for example `1` or `"spam"`). Return a tuple `(precision, recall)`:

- precision = true positives / number of **predicted** positives;
- recall = true positives / number of **real** positives;
- task rule: when there are no predicted positives, precision is `0.0`; when there are no real positives, recall is `0.0` (this is the convention for this task, so your function never divides by zero).

A *true positive* is a position where both the real label and the prediction equal `positive`. Before you write the function, write **two `assert` tests of your own** below it, with tiny lists you can check in your head, and say aloud (or write as a comment) what each step does. Your own tests are not graded, but if one fails, your cell stops with an `AssertionError`: then check whether the test or the function is wrong. The check tries four cases, including labels that are text and a case with no predicted positives.

### Challenge
**Tell your project story with STAR.** Fill the dictionary `star` with five parts: `situation`, `task`, `action`, `result` and `limitation`. Use your own capstone project, or the notes below. `check_star(star)` (in the starter) must return an empty list `[]`. It checks that:

- every part is filled in, and the total is 80 to 160 words (about one minute when spoken calmly; a rough guide, not a rule);
- the situation is short (at most 35 words) and the **action** is the longest of situation, task, action and result: interviewers want to hear what you did;
- the result contains a number, and `action` contains the word `I` (say what *you* did; say "we" only for team work).

Then read your story aloud and time it. The check cannot judge whether your story is true and clear: that part is up to you.

**Notes you may use** (an example project, with synthetic data): *a small online shop; orders often arrive late and customers complain; team of two; you cleaned the order data and found a leakage column (refund_issued) and removed it; you compared a majority-class baseline, logistic regression and a random forest with 5-fold cross-validation; your teammate wrote the e-mail templates; on the test set, the random forest found 68 of every 100 late orders, compared with 0 for the baseline; it was trained on 1,000 synthetic orders only; next step: test it on real orders before use.*

## Common mistakes

### Memorising definitions without examples
**What happens:** you say "overfitting is high variance", and the follow-up question "how would you notice it in your project?" stops you. **Why:** interviewers ask *why* and *when*, not only *what*. **Fix:** prepare every concept in the three-part form: definition, example, when it matters.

### Coding in silence
**What happens:** you solve the task, but the interviewer cannot tell how; or you get stuck and they cannot help. **Why:** what is assessed is your process: clarifying, testing, reasoning. **Fix:** say what you are about to do, write two or three small tests first, and run them.

### Saying "we" for everything, or "I" for team work
**What happens:** the interviewer cannot tell what you did, or later finds out that a teammate did the part you described. **Fix:** say "I" for your own work and name the team's parts honestly, as the strong story in Step 5 does.

### Mixing up precision and recall
**What happens:** you choose the wrong metric for a costly error. **Why:** both use true positives; only the denominator differs. **Fix:** ask "which error is worse: a false alarm or a miss?" False alarms lower precision; misses lower recall.

### Hiding limitations
**What happens:** you present a result as perfect, and the interviewer's first question finds its weak point. **Fix:** name one limitation and what you would do next. It shows judgement, which is exactly what is being assessed.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A model has 99% accuracy on the training data and 70% on the validation data. What is most likely happening?

- **A.** Underfitting: the model is too simple
- **B.** Overfitting: the model learned details of the training data that do not generalise
- **C.** Data leakage from the validation set
- **D.** The model is fine; validation scores are always lower

<details><summary>Show answer</summary>

**Answer:** B. Overfitting: the model learned details of the training data that do not generalise

A large gap between a very high training score and a much lower validation score is the typical sign of overfitting (high variance). Underfitting shows low scores on both. Leakage usually makes validation scores look too GOOD, not worse. A small gap is normal, but 29 points is not.

</details>

**Question 2.** A bank's model flags transactions for a fraud check. Missing a real fraud case is very costly; checking an honest transaction costs a little staff time. Which metric matters most?

- **A.** Precision
- **B.** Recall
- **C.** Training accuracy
- **D.** The number of trees in the model

<details><summary>Show answer</summary>

**Answer:** B. Recall

Recall is the share of real fraud cases the model catches, so missed fraud (false negatives) lowers it. Precision would matter most if false alarms were the expensive error. Training accuracy says nothing about new data, and the number of trees is a setting, not a metric.

</details>

**Question 3.** In a coding round you are asked to read this code aloud and say what it prints. What does it print?

```python
orders = [("Pune", 2), ("Lagos", 1), ("Pune", 5)]
counts = {}
for city, items in orders:
    counts[city] = counts.get(city, 0) + 1
print(counts)
```

<details><summary>Show answer</summary>

**Answer:** `{'Pune': 2, 'Lagos': 1}`

The loop counts orders per city (like SQL's GROUP BY city with COUNT(*)), it does not add up the items: each order adds 1. counts.get(city, 0) gives 0 the first time a city appears. Pune has two orders, Lagos one; a dictionary keeps the order in which keys were first added.

</details>

**Question 4.** You are given a short coding task in an interview. What should you do first?

- **A.** Start typing immediately to save time
- **B.** Ask clarifying questions and agree on a few small example inputs and outputs
- **C.** Search for a library that solves it
- **D.** Write the most efficient solution you can think of, silently

<details><summary>Show answer</summary>

**Answer:** B. Ask clarifying questions and agree on a few small example inputs and outputs

Clarifying the task (input format, edge cases such as empty input, ties) and agreeing on small examples shows how you think, and the examples become your first tests. Typing at once or working silently hides your reasoning, which is what is assessed; a library may not be allowed and skips the point of the task.

</details>

**Question 5.** Which STAR result is strongest?

- **A.** "The model was really good and everyone loved it."
- **B.** "We achieved state-of-the-art results."
- **C.** "Recall rose from 0.41 with a simple rule-based baseline to 0.68 on the test set; it is tested on synthetic data only."
- **D.** "I learned a lot."

<details><summary>Show answer</summary>

**Answer:** C. "Recall rose from 0.41 with a simple rule-based baseline to 0.68 on the test set; it is tested on synthetic data only."

The strongest result is measurable (a number, compared with a baseline) and honest about its limits. The first and fourth have no measurable result, and "state-of-the-art" is a big claim that an interviewer will question, with no evidence and no comparison.

</details>


## Go deeper
- [Metrics and scoring: quantifying the quality of predictions (scikit-learn user guide)](https://scikit-learn.org/stable/modules/model_evaluation.html) -- the scikit-learn developers' guide to evaluation metrics, including precision, recall and many others, with definitions and examples. Free, no account needed; BSD-3-Clause licence. It is long: read the sections on precision, recall and F-measures for interview preparation.
- [The Python Tutorial: Data Structures](https://docs.python.org/3/tutorial/datastructures.html) -- from the Python Software Foundation; free, no account needed; PSF License Version 2. Lists, tuples, dictionaries and looping techniques: the tools most short coding tasks need, such as the dictionary counting in Step 3.
