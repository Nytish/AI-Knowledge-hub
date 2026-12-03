---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "CX-L04"
title: "Contributing to open source"
module: "CX"
objectives:
  - "You will be able to choose a suitable first contribution (documentation fix, labelled beginner issue, reproducible bug report) after reading a project's CONTRIBUTING file, code of conduct and licence."
  - "You will be able to write a minimal reproducible bug report and a pull request description with summary, motivation, changes and how it was tested."
  - "You will be able to fix a small bug in someone else's function and add a test that fails before the fix and passes after it, following the existing style."
duration_minutes: 60
difficulty: intermediate
prerequisites: ["CX-L01", "M01-L08"]
outcomes: ["OUT-CX-04"]
context_example: {region: global, description: "Fixing an off-by-one error in a small open-source utility's moving-average function and adding a test."}
resources: ["RES-GITHUB-DOCS-CONTRIBUTING-TO-A-PROJECT", "RES-SKLEARN-CONTRIBUTING", "RES-GITHUB-DOCS-LICENSING"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Contributing to open source

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/cx-career-extras/cx-l04-contributing-to-open-source/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 60 minutes. Prerequisites: CX-L01 (Git and GitHub) and M01-L08 (modules and reading other people's code). No GitHub account is needed: the whole fix-and-test cycle is practised on small functions written in the notebook.*

## How to follow this lesson
Every lesson in this course can be followed in three ways. Choose the one that suits you. You can change your choice at any time.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. It needs no account and no installation: Python runs inside your web browser. You find it as the *Exercise runner* in the section **Try it in your browser**, below the exercises on the lesson page. It runs the exercises only: choose an exercise, type your answer in the box, press **Run** to see what it prints and **Check my answer** to check it. The first time you press Run, the browser downloads the Python *runtime* (the program that runs Python in your browser). This is several megabytes, so it may be slow on a weak or paid-per-megabyte connection. If that is a problem, choose option 1.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer. Jupyter is free notebook software; it needs Python installed on your computer.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to choose a suitable first contribution (documentation fix, labelled beginner issue, reproducible bug report) after reading a project's CONTRIBUTING file, code of conduct and licence.
2. You will be able to write a minimal reproducible bug report and a pull request description with summary, motivation, changes and how it was tested.
3. You will be able to fix a small bug in someone else's function and add a test that fails before the fix and passes after it, following the existing style.

## Why it matters
Tools such as NumPy, pandas and scikit-learn, which you use in this course, are **open-source** projects: their code is public and people from all over the world improve it. Imagine you use a small utility with a function that computes a moving average, and you notice that its result is one value too short. You could ignore it, or you could tell the maintainers (the people who look after the project) clearly enough that they can fix it in minutes. You could even send the fix yourself.

A first contribution also helps you. Reading other people's code, writing a clear report and getting a review are skills that employers value, and a small merged change is real evidence of them. Contributing is **optional**: nothing here requires a public profile, and you can practise everything privately with the notebook.

## Intuition first
Maintainers are busy, and many projects are looked after by people in their spare time. A contribution that is **small, clear and expected** is easy to say yes to. A big surprise is easy to say no to. So the whole process is about saving the maintainer's time:

![Eight steps from left to right and then back along a second row: read the rules, ask first, fork and clone, create a branch, write a failing test and fix, commit and push, open a pull request, review. A dashed arrow returns from review to the test and fix step.](contribution-flow.svg)

**Text description of the diagram.** Eight numbered steps. Top row, left to right: (1) **read the rules**: the CONTRIBUTING file, the code of conduct and the licence; (2) **ask first**: comment on an issue or open one; (3) **fork and clone**: make your own copy on GitHub and a copy on your computer; (4) **create a branch** for your change. Bottom row, right to left: (5) **write a failing test, then fix**; (6) **commit and push** to your fork; (7) **open a pull request** with a description; (8) **review**: answer comments politely until the maintainers merge or close the change. A dashed arrow from step 8 back to step 5 shows that review often asks for changes, so you repeat steps 5 to 7.

The words you need:

- **CONTRIBUTING file:** the project's own rules for contributions (the file name can vary). Many projects also have a **code of conduct** (how people must behave) and a **licence** (what anyone may do with the code). Your contribution is normally accepted under the project's licence, so read it. Some projects also ask you to sign a contributor agreement (CLA) or add a sign-off line to each commit; the CONTRIBUTING file says so. This is general information, not legal advice.
- **Issue:** one item in the project's task list: a bug, a question or an idea. Maintainers often put **labels** on issues, for example a label meaning "good for beginners". The label names differ between projects; "good first issue" is a common one.
- **Fork:** your own copy of the project on GitHub, where you are allowed to push. **Pull request (PR):** your request that the maintainers take the changes from your branch into the project.
- **Minimal reproducible example:** the smallest piece of code that shows the problem, so that a maintainer can copy it, run it and see the same wrong result.

Good first contributions, from easiest: a fix to the documentation (a typo, an unclear sentence, a missing example), a **bug report** with a reproducible example, a **test** for behaviour that is not tested yet, a small bug fix for an issue that a maintainer has already agreed is a bug. Avoid at first: large new features and rewrites, and anything the maintainers have not discussed.

**Ask first, and be patient.** Before you work on an issue, comment: "I would like to work on this. Is it still open?" Then wait for an answer. Do not be upset if it takes days or weeks. Polite, short English is enough. Useful phrases: "Thank you for the project.", "Could you please confirm that this is a bug?", "I have changed the test as you suggested.", "I am happy to change this if you prefer another approach."

## Worked example
The notebook contains the same steps. The output under each block is what the notebook really printed. The data and the functions are fictional and differ from the exercises.

### Step 1 -- read an issue list
An issue tracker as a list of dictionaries: each issue has an id, a title, labels, a size estimate and the days since the last activity. We keep the issues labelled `documentation` and sort them by recent activity.

```python
sample_issues = [
    {"id": 101, "title": "Typo in the installation page", "labels": ["documentation", "good first issue"], "size": "small", "days_since_activity": 3},
    {"id": 102, "title": "Support a new file format", "labels": ["enhancement"], "size": "large", "days_since_activity": 40},
    {"id": 103, "title": "Add a usage example to the docs", "labels": ["documentation"], "size": "medium", "days_since_activity": 15},
    {"id": 104, "title": "Crash when the input file is empty", "labels": ["bug"], "size": "small", "days_since_activity": 1},
]

docs = [issue for issue in sample_issues if "documentation" in issue["labels"]]
docs.sort(key=lambda issue: issue["days_since_activity"])
for issue in docs:
    print(issue["id"], issue["title"], "| last activity", issue["days_since_activity"], "days ago")
```

```text
101 Typo in the installation page | last activity 3 days ago
103 Add a usage example to the docs | last activity 15 days ago
```

`issue["labels"]` is a list, so `"documentation" in issue["labels"]` asks whether that label is in the list. `sort(key=...)` sorts the list by the value the small function returns, here the days since activity, smallest first. Issue 103 is medium-sized, so it would need a closer look before you choose it.

### Step 2 -- a bug report that a maintainer can use
A good report has four parts: **steps to reproduce** (with the code in a code block), the **expected** result, the **actual** result, and the **versions** you used. The function `check_report` lists what is missing; the report below is for a fictional word-counting tool.

```python
def check_report(text):
    """Return a list of problems in a bug report (an empty list means it passes)."""
    problems = []
    lines = text.split("\n")
    for name in ["Steps to reproduce", "Expected", "Actual", "Version"]:
        starts = [i for i, line in enumerate(lines) if line.strip().lower() == "## " + name.lower()]
        if not starts:
            problems.append("missing section: " + name)
            continue
        body = []
        for line in lines[starts[0] + 1:]:
            if line.startswith("## "):
                break
            if line.strip():
                body.append(line.strip())
        if not body:
            problems.append("empty section: " + name)
    if "```" not in text:
        problems.append("no code block")
    return problems

good_report = """## Summary
count_words counts empty strings when the text has two spaces in a row.

## Steps to reproduce
```python
from textstats import count_words
print(count_words("one  two"))
```

## Expected
2

## Actual
3

## Version
textstats 0.4 (fictional), Python 3.12, Linux
"""
weak_report = """The word counter does not work, please fix."""

print("good:", check_report(good_report))
print("weak:", check_report(weak_report))
```

```text
good: []
weak: ['missing section: Steps to reproduce', 'missing section: Expected', 'missing section: Actual', 'missing section: Version', 'no code block']
```

The first report passes. The second one does not tell a maintainer anything they can act on: no steps, no expected and actual result, no versions. Remember that the script only checks the *shape*; you must still write true and clear content. Run your example before you write down the actual result, and never write "it does not work" alone.

### Step 3 -- test first, then fix
Write a test that fails on the buggy code, then fix the code, then run the same test again. The test is a function that takes the function to test as an argument, so that we can try it on both versions. A test *fails* when an `assert` is false: Python then raises an `AssertionError`.

```python
def count_words(text):
    return len(text.split(" "))

def test_count_words_double_space(func):
    assert func("one  two") == 2, "two words separated by two spaces should count as 2"

try:
    test_count_words_double_space(count_words)
    print("test passed")
except AssertionError as error:
    print("test FAILED before the fix:", error)
```

```text
test FAILED before the fix: two words separated by two spaces should count as 2
```

The cause: `split(" ")` cuts at every single space, so two spaces in a row create an empty "word" between them. Now the fix, and the same test again:

```python
def count_words(text):
    return len(text.split())          # split() with no argument splits on any run of spaces

try:
    test_count_words_double_space(count_words)
    print("test passed after the fix")
except AssertionError as error:
    print("test FAILED:", error)
print(count_words("  a   b c "), count_words(""))
```

```text
test passed after the fix
3 0
```

The test passed after the fix, and two extra checks show that leading, repeated and trailing spaces and an empty text now also behave. *Follow the existing style:* if the project already has tests in a `tests` folder, put yours next to them and name them the same way.

### Step 4 -- the pull request
On a real project you would now save the change and send it with these git commands. They are shown as text; **do not run them here** (CX-L01 explains each one). `YOUR-NAME` and `PROJECT` stand for your GitHub name and the project:

```text
git clone https://github.com/YOUR-NAME/PROJECT.git      # your fork, copied to your computer
cd PROJECT
git switch -c fix-count-words-spaces                     # one branch for one change
# ...edit the code, add the test, run the project's tests...
git add textstats.py tests/test_textstats.py
git commit -m "Fix count_words for repeated spaces"
git push -u origin fix-count-words-spaces
```

Then you open a pull request on GitHub from that branch. The description answers four questions: what is this, why, what changed and how do you know it works.

```python
pr_description = """## Summary
Fix count_words so that repeated spaces are not counted as words.

## Motivation
count_words("one  two") returned 3 instead of 2 (see the issue).

## Changes
- use text.split() instead of text.split(" ")
- add test_count_words_double_space

## How I tested this
Ran the test file: the new test fails on the old code and passes now.
"""
print(pr_description)
```

```text
## Summary
Fix count_words so that repeated spaces are not counted as words.

## Motivation
count_words("one  two") returned 3 instead of 2 (see the issue).

## Changes
- use text.split() instead of text.split(" ")
- add test_count_words_double_space

## How I tested this
Ran the test file: the new test fails on the old code and passes now.
```

If a reviewer asks for changes, answer politely, change the code on the same branch and push again: the pull request updates itself. Some projects also ask you to describe how you used tools that write code for you; read the CONTRIBUTING file about this. Opening a real pull request is **optional** and needs a free GitHub account.

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). If you only read, work out each answer on paper first; the task text says exactly what the check looks for.

**In the notebook.** For each exercise: replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. You do **not** need to restart the notebook. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). If you see `SyntaxError`, look for a missing bracket, quote or comma in your own cell. When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so keep all the starter lines in the box (each starter already contains everything the exercise needs). You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**Pick suitable first issues.** Write a function `pick_first_issues(issues)` that returns the `id` of every issue that passes **all three** tests, in the original order:

1. it has the label *good first issue*, whatever the capital letters (projects spell labels differently);
2. its `size` is `"small"`;
3. its last activity was **at most 30 days** ago (`days_since_activity`).

The starter has six fictional issues. Think first: which of them pass? The check explains why each wrong choice is wrong.

### Practice
**Write a reproducible bug report.** The starter contains the function `moving_average(values, window)`, which should return the average of every run of `window` neighbouring values. For `[1, 2, 3]` and window 2 the runs are `[1, 2]` and `[2, 3]`, so the result should be `[1.5, 2.5]`. The function has a bug. Run it on a short list of your own, compare the result with what you worked out by hand, and then complete `my_report` (keep the name):

- all four sections (*Steps to reproduce*, *Expected*, *Actual*, *Version*) have real text, and `check_report(my_report)` returns `[]`;
- the code block under *Steps to reproduce* contains a call such as `moving_average([...], 2)` of your own choice that shows the bug;
- *Expected* states the correct result for **your** call and *Actual* states what the function really returns, both written like Python lists;
- *Version* names your Python version (in the notebook the setup cell printed it; in the browser runner, run `import sys; print(sys.version)`).

Do not guess the actual result: run the code.

### Challenge
**Fix the bug and prove it with a test.** In one cell, do two things.

1. Write `test_moving_average_edge(func)`. It calls `func` with inputs you choose and uses `assert` to check the results. It must **fail** on the original buggy `moving_average` and **pass** on a correct version.
2. Fix `moving_average`, then run your test on it.

The check runs your test on the original buggy function and on a correct one, and also tries your fixed function on cases you cannot see. A test that passes on the buggy code does not count, however many asserts it has. If the check says your test passes on the buggy function, work out by hand what each input should give and look for an input where the buggy result differs.

## Common mistakes

### Starting with a big change
**What happens:** you spend a weekend on a large feature and the maintainers close it. **Why:** they had not agreed to it, or it does not fit their plans. **Fix:** start with documentation, tests or a small bug, and ask on the issue before you begin.

### Skipping the rules
**What happens:** your pull request is returned because it misses a step that the CONTRIBUTING file asks for, for example a test, a style rule or a changelog line. **Fix:** read CONTRIBUTING, the code of conduct and the licence first, and copy the style of the existing code and tests.

### A report that says "it does not work"
**What happens:** the maintainer asks for details, you answer a week later, and the report goes cold. **Fix:** give steps to reproduce (a minimal example that you ran), the expected result, the actual result and the versions, all in the first message.

### A test that cannot fail
**What happens:** the new test passes on the buggy code too, so it does not protect the project. **Fix:** run the test before you fix the bug and make sure that it fails; run it again after the fix and make sure that it passes.

### Expecting a quick answer
**What happens:** you comment "any news?" after two days, or you feel ignored. **Why:** many maintainers have jobs and families, and a review takes time. **Fix:** be patient and polite, answer review comments kindly, and accept that a change may be declined: it is not about you.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** You are new to an open-source project and want to make a first contribution. Which one is the best choice?

- **A.** Rewrite the project's core algorithm so that it is faster
- **B.** Fix an unclear sentence or a typo in the documentation, after reading the CONTRIBUTING file
- **C.** Add a large new feature that nobody has asked for
- **D.** Change many files in one pull request, to show how much you can do

<details><summary>Show answer</summary>

**Answer:** B. Fix an unclear sentence or a typo in the documentation, after reading the CONTRIBUTING file

A small, focused change in the documentation is easy for maintainers to review and unlikely to clash with their plans. Large rewrites and big new features usually need long discussion first, and a pull request that changes many things at once is hard to review.

</details>

**Question 2.** Where do you find a project's rules for contributions, before you write any code?

- **A.** In the project's CONTRIBUTING file, together with its code of conduct and licence
- **B.** Only in the commit history
- **C.** In a private message to the lead maintainer
- **D.** Nowhere: open-source projects have no rules

<details><summary>Show answer</summary>

**Answer:** A. In the project's CONTRIBUTING file, together with its code of conduct and licence

Many projects keep the rules in a file called CONTRIBUTING (the name varies), and add a code of conduct for behaviour and a licence file that says what contributions are allowed. Read all three before you start, and ask on the issue if something is unclear.

</details>

**Question 3.** A bug report says only: "The tool does not work, please fix." What is the most useful thing to add?

- **A.** A deadline by which the bug must be fixed
- **B.** The names of other tools that have the same problem
- **C.** The steps to reproduce it, what you expected, what happened instead, and the versions you used
- **D.** A screenshot of your whole desktop

<details><summary>Show answer</summary>

**Answer:** C. The steps to reproduce it, what you expected, what happened instead, and the versions you used

A maintainer must be able to repeat the problem on their own computer. Steps, expected result, actual result and versions make that possible. A deadline does not help, and volunteers owe nobody a fix by a date.

</details>

**Question 4.** A learner wrote a test for a function that has a bug. What does this code print?

```python
def double_all(values):
    return [v * 2 for v in values[1:]]

try:
    assert double_all([1, 2, 3]) == [2, 4, 6]
    print("test passes")
except AssertionError:
    print("test fails")
```

<details><summary>Show answer</summary>

**Answer:** `test fails`

The function skips the first value (values[1:]), so it returns [4, 6] and the assert is wrong, so the except branch prints test fails. This is what you want from a new test before the fix: it shows that the bug is real and that the test can detect it.

</details>

**Question 5.** Why should a new test fail on the old, buggy code before you fix it?

- **A.** Because maintainers only accept tests that fail
- **B.** Because a failing test makes the pull request longer
- **C.** Because a test that already passes on the buggy code proves nothing about the fix
- **D.** Because the fix is not needed if the test passes

<details><summary>Show answer</summary>

**Answer:** C. Because a test that already passes on the buggy code proves nothing about the fix

If the test also passes on the buggy code, it cannot tell the buggy version from the fixed one, so it would not protect the project from the same bug returning. Seeing it fail first, then pass after the fix, proves that the test and the fix belong together.

</details>

## Go deeper
- [Contributing to a project (GitHub Docs)](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project) -- GitHub's walk-through of forking a project, cloning your fork and creating a branch, which are steps 3 and 4 of the diagram. Free to read, no account needed; GitHub Docs content is licensed CC BY 4.0.
- [Contributing (scikit-learn developer's guide)](https://scikit-learn.org/stable/developers/contributing.html) -- a real project's rules: ways to contribute, how to submit a bug report or a feature request, how to contribute code and documentation, and what the project says about automated contributions and licensing your contribution. It is long and written for a large project, so read it as an example of the rules you will meet. Free to read, no account needed; BSD-3-Clause licence.
- [Licensing a repository (GitHub Docs)](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) -- why a licence matters, how to choose one and how GitHub detects it; useful when you check which licence a project uses. Free to read, no account needed; CC BY 4.0. General information, not legal advice.
