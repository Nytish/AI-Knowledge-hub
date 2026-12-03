---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M07-L03"
title: "Documentation, GitHub portfolio and presenting results"
module: "M07"
objectives:
  - "You will be able to write a project README and a model card with the required sections (problem, data and licence, method, results with spread, limitations, how to run) and check them automatically."
  - "You will be able to organise a portfolio repository (folder layout, pinned requirements, licence, reproducible notebook, no secrets or private data) and decide what to publish, including a private option."
  - "You will be able to present results to a non-technical audience in a short five-part structure with one key number, honest claims and a clear next step."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M07-L02", "CX-L01", "CX-L02"]
outcomes: ["OUT-M07-03", "OUT-M07-05", "OUT-M07-06"]
context_example: {region: global, description: "Documenting the late-delivery capstone so a shop owner, a reviewer and a future employer can each find what they need."}
resources: ["RES-HF-MODEL-CARDS", "RES-GITHUB-DOCS-ABOUT-READMES", "RES-GITHUB-DOCS-PROFILE-README"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Documentation, GitHub portfolio and presenting results

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m07-capstone/m07-l03-documentation-github-portfolio-and-presenting-re/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes. Prerequisites: M07-L02 (results to report), CX-L01 (Git and GitHub) and CX-L02 (Writing a README). The exercises use Python strings, lists, dictionaries and functions (M01). No GitHub account is needed: all documents and file lists are written inside the notebook.*

## How to follow this lesson
Every lesson in this course can be followed in three ways. Choose the one that suits you. You can change your choice at any time.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. It needs no account and no installation: Python runs inside your web browser. You find it as the *Exercise runner* in the section **Try it in your browser**, below the exercises on the lesson page. It runs the exercises only: choose an exercise, type your answer in the box, press **Run** to see what it prints and **Check my answer** to check it. The first time you press Run, the browser downloads the Python *runtime* (the program that runs Python in your browser). This is several megabytes, so it may be slow on a weak or paid-per-megabyte connection. If that is a problem, choose option 1.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer. Jupyter is free notebook software; it needs Python installed on your computer.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to write a project README and a model card with the required sections (problem, data and licence, method, results with spread, limitations, how to run) and check them automatically.
2. You will be able to organise a portfolio repository (folder layout, pinned requirements, licence, reproducible notebook, no secrets or private data) and decide what to publish, including a private option.
3. You will be able to present results to a non-technical audience in a short five-part structure with one key number, honest claims and a clear next step.

## Why it matters
You have finished the late-delivery capstone: a model that predicts which shop orders will arrive late. Three different people now want something from it. A **shop owner** wants to know in one minute whether it is useful. A **reviewer** wants to run it and judge whether the claims are honest. A **future employer** wants evidence that you can finish and explain a project.

Two repositories can contain the same model. In one, the front page says "late delivery model" and the folder holds twelve unnamed notebooks and a token file. In the other, the README gives the problem, the data and its licence, the method, results with their spread, the limits and the exact command to run. A reviewer opens the second one. This lesson is about writing for those three readers, and about doing it honestly.

Publishing is **optional**. A private repository that you share only by invitation, or a PDF of the README, is a valid portfolio (nothing in this course requires you to publish anything).

## Intuition first
A good project page answers six questions in this order, for a stranger who cannot ask you anything: **What problem?** **What data, and may I use it?** **What did you do?** **What came out, and how sure are you?** **Where does it fail?** **How do I run it?** The six answers are the six required sections of the README: Problem, Data and licence, Method, Results, Limitations and How to run. A **model card** is a short document about one model with a similar purpose: what it is for, what it was trained on, how it was evaluated and where it fails. Model cards are a widely used format; the Hugging Face documentation in *Go deeper* describes them.

![A folder tree: README.md, LICENSE, requirements.txt, notebooks and the model card are marked KEEP. A .env file, a keys file ending in .pem and the raw data folder are marked NEVER, with a short reason beside each.](repo-layout.svg)

**Text description of the diagram.** A repository folder called `my-capstone/` with eight entries. Five are marked **KEEP**: `README.md` (the front page), `LICENSE` (what others may do with your code), `requirements.txt` (pinned versions, so others get the same results), `notebooks/` (a notebook that runs top to bottom with a fixed seed) and `reports/model_card.md`. Three are marked **NEVER** (they must not be committed): `.env` (tokens and passwords leak once they are published), `keys/server.pem` (private keys) and `data/raw/` (raw or personal data). A `.gitignore` file lists the NEVER entries so that Git skips them.

Three ideas to keep:

- **Results come with their spread.** One score hides how much it moves between folds or random seeds. Write "0.84 +/- 0.02 over 5 folds": the mean, the standard deviation (a number that says how far the scores typically are from the mean) and how many runs.
- **State the limits yourself.** Reviewers trust a project more when it says "synthetic data only" than when it hides this. Words such as *proves*, *always*, *perfect* or *100%* are warning signs, because no test can support them.
- **A talk is not a paper.** For a non-technical audience, use five parts and one key number: (1) the problem, (2) the data and approach, (3) the result, (4) the limitation, (5) the next step. One chart is enough, with **alt text**: a sentence that says what the chart shows, for people who cannot see it. Speak slowly, use large fonts, and add captions if you record the talk.

## Worked example
The notebook contains the same steps. The output under each block is what the notebook really printed. The example documents a different project from the exercises: a crop-yield model (synthetic data) for a farmer cooperative. All numbers in it are illustrative: they come from a made-up example, not from a real project.

### Step 1 -- a README and a model card
Both documents are Python strings. A *level-2 heading* is a line that starts with `## ` (two `#` signs and a space).

````python
crop_readme = """# crop-yield-demo

A small model that estimates the yield of a crop from rainfall and soil type, for a farmer cooperative.

## Problem
Cooperative officers want an early, rough yield estimate for each member's plot.

## Data and licence
Synthetic data made by `make_data.py` with a fixed seed. Code: MIT. Data: CC0.

## Method
A linear model and a random forest, compared with 5-fold cross-validation.

## Results
Random forest: R-squared 0.71 +/- 0.02 over 5 folds (illustrative numbers).

## Limitations
Trained on synthetic data only; not tested on real farms.

## How to run
```
pip install -r requirements.txt
python train.py
```
Takes about a minute.
"""

crop_card = """# Model card: crop-yield random forest

## Model details
A random forest regressor, trained once with a fixed seed.

## Intended use
Rough planning estimates in a classroom demo. Not for decisions about real farms.

## Training data
2,000 synthetic plots; no personal data.

## Evaluation
5-fold cross-validation; R-squared 0.71 +/- 0.02 (illustrative numbers).

## Limitations and risks
Synthetic data only. Rare soil types are poorly covered.
"""

for name, text in [("README", crop_readme), ("model card", crop_card)]:
    print(name, "has", text.count("\n") + 1, "lines and", text.count("\n## "), "level-2 headings")
````

```text
README has 26 lines and 6 level-2 headings
model card has 17 lines and 5 level-2 headings
```

Read the content, not only the headings. The README names the data and its licence (code and data can have different licences), gives results with their spread, and states a limitation. Its *How to run* section gives the install command and the run command in a fenced code block, as CX-L02 teaches. The model card says what the model is *not* for.

### Step 2 -- a clean repository
Readers should find the same things in every repository. The code groups a file list by its top-level name; a `.gitignore` file lists what Git must not track. *Pinned* requirements mean that `requirements.txt` gives exact versions (a line such as `numpy==2.1.0` is the usual format), so that others get the same behaviour.

```python
crop_files = [
    "README.md", "LICENSE", "requirements.txt", ".gitignore",
    "make_data.py", "train.py",
    "notebooks/crop_yield.ipynb", "notebooks/explore.ipynb",
    "reports/model_card.md",
]

top = {}
for path in crop_files:
    first = path.split("/")[0]
    top[first] = top.get(first, 0) + 1
for name in sorted(top):
    print(f"{name:20} {top[name]} file(s)")
print("has a notebooks folder:", any(path.startswith("notebooks/") for path in crop_files))

gitignore = """.env
*.pem
data/raw/
__pycache__/
"""
print(gitignore)
```

```text
.gitignore           1 file(s)
LICENSE              1 file(s)
README.md            1 file(s)
make_data.py         1 file(s)
notebooks            2 file(s)
reports              1 file(s)
requirements.txt     1 file(s)
train.py             1 file(s)
has a notebooks folder: True
.env
*.pem
data/raw/
__pycache__/
```

`path.split("/")[0]` takes the part before the first slash, which is the top-level name; `startswith("notebooks/")` asks whether a path is inside that folder. Never commit a secret, even if you plan to delete it later: once a file has been pushed to a public place, assume that someone has copied it. If it happens, treat the token as stolen: revoke it in the service's settings and create a new one.

### Step 3 -- results with their spread
```python
import statistics

crop_scores = {
    "linear model": [0.61, 0.64, 0.59, 0.63, 0.62],
    "random forest": [0.69, 0.74, 0.70, 0.73, 0.69],
}
for name, scores in crop_scores.items():
    mean = statistics.mean(scores)
    spread = statistics.stdev(scores)      # sample standard deviation of the 5 fold scores
    print(f"{name}: {mean:.3f} +/- {spread:.3f} over {len(scores)} folds")
```

```text
linear model: 0.618 +/- 0.019 over 5 folds
random forest: 0.710 +/- 0.023 over 5 folds
```

Each model was scored on 5 folds. The mean says how good the model typically is; the standard deviation says how much the score moves. Here the two models are separated by more than their spread, so the claim "the forest is better on these folds" is reasonable. It would be weaker if the means were closer than the spreads. (M07-L02 used NumPy's `.std()`, which divides by n; `statistics.stdev` divides by n-1 and gives a slightly larger number. Say which one you report.)

### Step 4 -- from an overclaim to an honest claim
```python
overclaim_text = "Our model proves that yields are always predictable and is 100% accurate."
honest_text = ("On synthetic plots the random forest explained about 0.71 of the variation in yield "
               "(+/- 0.02 across 5 folds). It has not been tested on real farms, so treat it as a rough guide.")

print(len(overclaim_text.split()), "words:", overclaim_text)
print(len(honest_text.split()), "words:", honest_text)
```

```text
12 words: Our model proves that yields are always predictable and is 100% accurate.
34 words: On synthetic plots the random forest explained about 0.71 of the variation in yield (+/- 0.02 across 5 folds). It has not been tested on real farms, so treat it as a rough guide.
```

The overclaim says *proves*, *always* and *100%*. The honest version names the data, gives one number with its spread and states the limit, so it is longer, and that is fine. Words such as these are only a hint: a script can flag them, but a person must decide.

### Step 5 -- a five-part talk
```python
talk = [
    ("1. Problem", "Officers need an early rough yield estimate for each plot."),
    ("2. Data and approach", "5-fold test on synthetic plots, two models compared."),
    ("3. Result", "One number: about 0.71, better than the simple model."),
    ("4. Limitation", "Synthetic data only; not tested on real farms."),
    ("5. Next step", "Collect a few real plots with the cooperative and test again."),
]
for title, line in talk:
    print(f"{title:22} {line}")
```

```text
1. Problem             Officers need an early rough yield estimate for each plot.
2. Data and approach   5-fold test on synthetic plots, two models compared.
3. Result              One number: about 0.71, better than the simple model.
4. Limitation          Synthetic data only; not tested on real farms.
5. Next step           Collect a few real plots with the cooperative and test again.
```

Each part is one line, and the key number appears once. Put the limitation before the next step, so the audience hears what to be careful about before they hear what you propose.

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). If you only read, work out each answer on paper first; the task text says exactly what the check looks for.

**In the notebook.** For each exercise: replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. You do **not** need to restart the notebook. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). If you see `SyntaxError`, look for a missing bracket, quote or comma in your own cell. When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so keep all the starter lines in the box (each starter already contains everything the exercise needs). You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**Find the missing sections.** Write `missing_sections(markdown, required)`. It returns the names in `required` that are **not** level-2 headings (lines that start with `## `) of the text, in the order of `required`. Ignore capital letters and spaces at the ends of the heading text. A heading with three `#` signs is not a level-2 heading. The starter has a weak and a complete README and model card for the late-delivery project. Think first: what should each of the three calls print?

### Practice
**Check a repository's file list.** Write `check_repo(paths)`. It gets a list of file paths and returns a dictionary with two lists:

- `"missing"`: which of `README.md`, `LICENSE`, `requirements.txt` (all three at the top level, written exactly like this) and `notebooks/` (at least one path that starts with `notebooks/`) are absent, in this order;
- `"forbidden"`: the paths that must not be in the repository, in the order in which they appear: a file called exactly `.env` (in any folder), a file whose name ends with `.pem`, and any file inside `data/raw/`.

A file such as `config/.env.example` is an allowed example file: it shows which settings exist without holding secrets. Think first what the two starter lists should give.

### Challenge
**Results table, overclaim flagger and a talk.** Write two functions and one list.

**1. `results_table(results)`** gets a dictionary `{model name: list of scores}` and returns a Markdown table as one string. The models are sorted by mean score, highest first (equal means: alphabetical by name). Each row shows the mean and the standard deviation (`statistics.stdev`) with three decimals. The lines are joined with a line break `"\n"` and there is no line break at the end. For two models `x` (scores 0.8 and 0.6) and `y` (scores 0.5 and 0.5) the table is:

```text
| Model | Accuracy (mean +/- std) |
|---|---|
| x | 0.700 +/- 0.141 |
| y | 0.500 +/- 0.000 |
```

**2. `overclaims(text)`** returns the words of `OVERCLAIM_WORDS` that appear in the text as **whole words**, ignoring capital letters, each word once, in the order of first appearance. Punctuation next to a word does not matter (`always,` counts), but `improves` is not `proves`, and `perfectly` is not `perfect`.

**3. `talk`** is a list of five `(part, sentence)` pairs, a short talk about the late-delivery results in the starter. The parts, in this order, are `"Problem"`, `"Data and approach"`, `"Result"`, `"Limitation"` and `"Next step"` (capital letters do not matter). Rules: every sentence has at least four words; the **Result** sentence contains **exactly one number** written with digits; the **Limitation** sentence says what the result does not show (the check looks for words such as *only*, *not*, *may*, *synthetic*); and no sentence uses an overclaim word, which your `overclaims` function checks over the five sentences together.
The starter has the late-delivery results. A keyword check like this is crude: it only prompts a person to look again.

## Common mistakes

### Writing the README for yourself
**What happens:** the README says "my project" or leaves the run command out, because you know it by heart. **Why:** the missing information is invisible to its author. **Fix:** give the README to someone who has not seen the project and watch where they get stuck, or use a checker such as `missing_sections` on your own pages.

### Committing a token or raw data
**What happens:** an API key, a password or a personal data file is pushed to a repository, even a private one that is made public later. **Why:** `git add .` adds everything that is not ignored. **Fix:** write `.gitignore` first, keep secrets in environment variables or in the secret settings of a service, run `check_repo` before you push, and if a secret has leaked, revoke it and create a new one. Deleting the file in a later commit does not remove it from the history.

### Thinking a portfolio must be public
**What happens:** you delay the project because you do not want a public profile. **Fix:** publication is optional. Keep the repository private and invite the people you choose, or share a PDF of the README and results. A public profile README (see *Go deeper*) is one more choice, not a duty.

### Hiding the limitations
**What happens:** the page says only good things, and a reviewer finds the weak spot in five minutes. **Fix:** write what the data is, what was not tested and where the model is likely to fail. Honest limits make the good parts believable.

### One chart too many
**What happens:** a talk with twelve charts and no message. **Fix:** one chart, one key number, one sentence that says what to conclude, and alt text for the chart.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Which README section tells a stranger how to reproduce your results?

- **A.** Limitations
- **B.** Data and licence
- **C.** How to run: install steps, the exact commands, the seed and what to expect
- **D.** Problem

<details><summary>Show answer</summary>

**Answer:** C. How to run: install steps, the exact commands, the seed and what to expect

A stranger needs the install steps, the exact commands and what the output should look like, so that they can get the same numbers. The other sections say what the project is for, what data it uses and where it fails; all are needed, but none of them makes the results repeatable.

</details>

**Question 2.** A quick section checker looks for the text '## ' plus the name anywhere in the README. What does this code print?

```python
readme = "# Demo\n## Problem\ntext\n### Limitations\ntext"
print([name for name in ["Problem", "Results", "Limitations"] if "## " + name not in readme])
```

<details><summary>Show answer</summary>

**Answer:** `['Results']`

The text '### Limitations' contains '## Limitations' (the last two # signs and the space), so this quick check does not report Limitations as missing, although it is only a level-3 heading. A reliable checker tests whether a line starts with '## '.

</details>

**Question 3.** Which of these files must never be committed to a public repository?

- **A.** requirements.txt
- **B.** LICENSE
- **C.** README.md
- **D.** .env, a file that holds an API token or password

<details><summary>Show answer</summary>

**Answer:** D. .env, a file that holds an API token or password

Anything that has been published may have been copied, even if you delete it later. Keep secrets in environment variables or in the secret settings of your service, and list the file in .gitignore. The other three files are meant to be shared.

</details>

**Question 4.** True or false: a capstone project has to be public on GitHub to count as a portfolio project.

<details><summary>Show answer</summary>

**Answer:** False

Publishing is optional. You can keep the repository private and share it only by invitation, or share a zipped copy or a PDF of the README and results. What matters is that someone you choose can read, run and judge the work.

</details>

**Question 5.** Which sentence is the most honest summary of a result for a non-technical audience? (The numbers are illustrative.)

- **A.** Our model proves that late deliveries can be predicted perfectly.
- **B.** The model is 100% accurate, so no order will ever be late.
- **C.** On invented test orders, the model found about 8 of every 10 late orders (illustrative); real shops may differ.
- **D.** The model uses gradient boosting with 200 trees.

<details><summary>Show answer</summary>

**Answer:** C. On invented test orders, the model found about 8 of every 10 late orders (illustrative); real shops may differ.

The honest sentence gives one clear number, says what it was measured on and states the limit. The first two use words such as proves, perfectly, 100% and never, which no test can support, and the last one describes the method but gives the audience no result.

</details>

## Go deeper
- [Model Cards (Hugging Face Hub documentation)](https://huggingface.co/docs/hub/model-cards) -- what model cards are, what the metadata block holds and what the card text should say. Free to read, no account needed; the Hugging Face Hub documentation is in a repository under the Apache-2.0 licence (the page itself shows no licence line). Read it as an example of the format; this lesson uses a simpler list of sections of its own.
- [About READMEs (GitHub Docs)](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) -- where GitHub looks for the README file and how it shows it, including the automatic table of contents. Free to read, no account needed; GitHub Docs content is licensed CC BY 4.0.
- [Managing your profile README (GitHub Docs)](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme) -- how to add a README to your GitHub profile page, if you choose to have a public profile. Optional: a public profile is not required for this course. Free to read, no account needed; CC BY 4.0.
