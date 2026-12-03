---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "CX-L02"
title: "Writing a README"
module: "CX"
objectives:
  - "You will be able to list the sections a good project README needs (title and one-line purpose, how to install and run, example, data and licence, results or status, contact or contributing) and say who each section serves."
  - "You will be able to write a README in Markdown with headings, a fenced code block with the run command, a link and a licence line."
  - "You will be able to check a README string automatically for required sections, empty sections and placeholder text, and improve a weak README until it passes."
duration_minutes: 45
difficulty: beginner
prerequisites: [CX-L01, M01-L06]
outcomes: ["OUT-CX-02"]
context_example: {region: global, description: "A README for a small weather-data analysis project that a stranger should be able to run in five minutes."}
resources: ["RES-GITHUB-DOCS-ABOUT-READMES", "RES-GITHUB-DOCS-BASIC-WRITING", "RES-GITHUB-DOCS-LICENSING"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

<!-- kb:allow-placeholder-words -->

# Writing a README

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/cx-career-extras/cx-l02-writing-a-readme/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 45 minutes. Prerequisites: CX-L01 (Git and GitHub). You need Python strings, lists, loops and functions (M01) for the checker exercises. No GitHub account is needed.*

## How to follow this lesson
Every lesson in this course can be followed in three ways. Choose the one that suits you. You can change your choice at any time.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. It needs no account and no installation: Python runs inside your web browser. You find it as the *Exercise runner* in the section **Try it in your browser**, below the exercises on the lesson page. It runs the exercises only: choose an exercise, type your answer in the box, press **Run** to see what it prints and **Check my answer** to check it. The first time you press Run, the browser downloads the Python *runtime* (the program that runs Python in your browser). This is several megabytes, so it may be slow on a weak or paid-per-megabyte connection. If that is a problem, choose option 1.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer. Jupyter is free notebook software; it needs Python installed on your computer.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to list the sections a good project README needs (title and one-line purpose, how to install and run, example, data and licence, results or status, contact or contributing) and say who each section serves.
2. You will be able to write a README in Markdown with headings, a fenced code block with the run command, a link and a licence line.
3. You will be able to check a README string automatically for required sections, empty sections and placeholder text, and improve a weak README until it passes.

## Why it matters
You wrote a small weather-data analysis: it reads a file of daily temperatures and rainfall and prints monthly averages. A stranger finds it on GitHub. They have five minutes. Within those five minutes they want to know three things: *What does this do? Can I run it? May I use it?*

The **README** answers these questions. It is the text file, usually called `README.md`, that GitHub shows below the list of files. Compare two READMEs for the same project:

- **A:** `weather stuff` and one section with `run it`.
- **B:** a title, one sentence saying what the project does, the exact command to run it, an example of its output, where the data comes from, the licence, and what works so far.

Most people will try B and close A. Without run steps, a stranger has to guess, and many give up before they start. A README is also the first thing a reviewer or an employer reads in your portfolio (M07-L03).

## Intuition first
A README is **for a stranger**, not for you. Each part serves a different reader:

![A README drawn as a page with six parts, each joined to the reader it serves: title and purpose for everyone; installation and usage for a stranger who wants to run it; example for a user; data and licence for someone who wants to reuse it; results or status for a reviewer; contributing or contact for a helper.](readme-sections.svg)

**Text description of the diagram.** The page has six parts, from top to bottom. (1) **Title and one-line purpose**: for everyone; they decide in seconds whether to read on. (2) **Installation and usage**: for a stranger who wants to run the project; it contains the exact run command. (3) **Example**: for a user who wants to know what goes in and what comes out. (4) **Data and licence**: for someone who wants to reuse the code or the data. (5) **Results or status**: for a reviewer or employer judging the work, including what does *not* work yet. (6) **Contributing or contact**: for someone who wants to help or ask a question.

Two ideas to keep:

- **Short and linked beats complete.** A README should get a stranger started quickly. Long explanations go into other files or the documentation, and the README links to them.
- **A licence is permission.** If your code has no licence, others have *no* permission to reuse it, even if they can see it. Name the licence in the README and add a `LICENSE` file. (This is general information, not legal advice. GitHub's licensing page in *Go deeper* explains the choices.) Section names vary: many projects use the American spelling `License` for this heading, as GitHub's `LICENSE` file does, so this lesson does too.

**Markdown** is plain text with a few signs for formatting, which GitHub turns into a formatted page:

| You type | You get |
|---|---|
| `# Title` | the page title (level-1 heading; use one) |
| `## Usage` | a section heading (level 2) |
| `- item` | a bullet list |
| `[Python tutorial](https://docs.python.org/3/tutorial/)` | a link whose text says where it goes |
| `![Bar chart of monthly rainfall](rain.png)` | an image with alt text (a description for people who cannot see it) |
| three backticks on a line, the code, three backticks again | a *fenced code block*: code shown exactly as typed |

Accessible READMEs use headings in order (do not jump from `#` to `###`), link text that makes sense on its own (not "click here"), alt text for every image, and code as text, never as a screenshot, so it can be copied and read by screen readers.

## Worked example
The notebook contains the same steps. The output under each block is what the notebook really printed. In the notebook, each README is a Python string inside triple quotes `"""`.

### Step 1 -- a good README
This README belongs to a cricket-statistics notebook shared with a college coding club. Here it is as Markdown:

````markdown
# cricket-stats

Batting averages and strike rates for a college cricket club, from a season's scorecards.

## Installation
You need Python 3.10 or newer (free from the [Python downloads page](https://www.python.org/downloads/)). No other packages are needed.

## Usage
Run the analysis from the project folder:

```bash
python batting.py scorecards.csv
```

## Example
For the sample file `scorecards.csv`, the script prints one line per player, such as:
`Asha: average 41.5, strike rate 128.4`

## Data
`scorecards.csv` was typed in by club members from our own match sheets. It contains no personal data except first names, which the players agreed to share.

## Results
Status: works for the 2025 season of our club. Planned next: one chart per player.

## License
Code: MIT License (see `LICENSE`). Data: CC BY 4.0.

## Contributing
Questions and fixes are welcome: open an issue first.
````

Every section answers one reader's question. The Usage section has the exact command in a fenced code block (the word `bash` after the backticks tells GitHub to colour it as a terminal command). The Results section says honestly what works and what is planned. The License section names the licences for the code and for the data separately. The Installation section has a link whose text says where it goes.

### Step 2 -- a weak README
```python
weak_readme = """# stats
my project

## Usage
TODO
"""
print(weak_readme)
```

```text
# stats
my project

## Usage
TODO
```

`stats` and `my project` tell a stranger nothing, and the only section contains `TODO`: a note meaning "still to do". This README fails every reader in the diagram.

### Step 3 -- split a README into sections
To check READMEs automatically, we first split one into sections. `sections()` returns a dictionary: each `## ` heading is a key, and its value is the list of non-blank lines below it, up to the next heading.

```python
def sections(markdown):
    """Return {heading text: [non-blank lines below it]} for every '## ' heading, in order."""
    result = {}
    current = None                        # lines before the first '## ' heading belong to no section
    for line in markdown.split("\n"):
        if line.startswith("## "):
            current = line[3:].strip()
            result[current] = []
        elif line.startswith("# "):
            current = None                # the title line starts no section
        elif current is not None and line.strip():
            result[current].append(line.strip())
    return result

for name, lines in sections(cricket_readme).items():
    print(f"{name:13} lines: {len(lines)}")
print(sections(weak_readme))
```

```text
Installation  lines: 1
Usage         lines: 4
Example       lines: 2
Data          lines: 1
Results       lines: 1
License       lines: 1
Contributing  lines: 1
{'Usage': ['TODO']}
```

`line.startswith("## ")` tests for two `#` signs and a space, so the title (`# `) and smaller headings (`### `) do not start a section. `line[3:]` removes the first three characters, `## `, and `.strip()` removes spaces at the ends. The weak README has one section, *Usage*, whose only line is `TODO`.

### Step 4 -- one automatic check
Does the Usage section contain a fenced code block? In Markdown, a line that starts with three backticks opens or closes one.

```python
def usage_has_command(markdown):
    """True if the Usage section contains a fenced code block (a line starting with three backticks)."""
    usage = sections(markdown).get("Usage", [])
    return any(line.startswith("```") for line in usage)

print("cricket:", usage_has_command(cricket_readme))
print("weak:   ", usage_has_command(weak_readme))
```

```text
cricket: True
weak:    False
```

One check answers one question about one section. In the exercises you combine several checks into a report, then use it to improve a weak README until it passes. Real projects run checks like these automatically, for example a link checker in CI. Different communities use different section names (for example *Usage* or *How to run*); our checker uses one fixed list to stay simple.

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). If you only read, work out each answer on paper first; the task text says exactly what the check looks for.

**In the notebook.** For each exercise: replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. You do **not** need to restart the notebook. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). If you see `SyntaxError`, look for a missing bracket, quote or comma in your own cell. When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so keep all the starter lines in the box (each starter already contains everything the exercise needs). You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**List the headings.** Write a function `headings(markdown)` that returns a list with the text of every level-2 heading (a line that starts with `## `), in order, without the `## ` and without spaces at the ends. Lines that start with `# ` (the title) or `### ` (a smaller heading) are not level-2 headings.

For example, for the text `"# Tool\n## Setup\nsteps\n### Detail\n## Help"` the result is `["Setup", "Help"]`. The check tries two more README strings. This is a warm-up: you can reuse the idea of the `sections()` function from Step 3.

### Practice
**Report the problems in a README.** Write `readme_report(markdown, required)`. It returns a dictionary with three lists:

- `"missing"`: the names in `required` that are not a `## ` heading of the README (compare without caring about upper or lower case), in the order of `required`;
- `"empty"`: the `## ` headings whose section has no non-blank line, in the order they appear;
- `"placeholders"`: every line that contains `TODO` or `lorem` (in any upper or lower case), with spaces at the ends removed, in the order they appear.

The starter gives you `sections()` from the worked example and a weak README, `rain_readme`. For `required = ["Installation", "Usage", "Data", "Results", "License"]`, think first: which two sections are missing, which section is empty, and which two lines are placeholders? The check also tries a second README.

The weak README in the starter is:

```text
# rain-stats
Some scripts for rain data.

## Installation

## usage
TODO: explain how to run
## Results
Lorem ipsum dolor sit amet.
```

*Lorem ipsum* is meaningless filler text that designers use as a placeholder.

### Challenge
**Rewrite the weather README until it passes.** The starter contains a weak README for a small weather-data project, `weather_readme`, and the list `required`. Rewrite the text of `weather_readme` (keep the name) so that:

1. the practice's `readme_report` would find no problem: every name in `required = ["Installation", "Usage", "Data", "Results", "License"]` is a `## ` heading, no section is empty, and no line contains `TODO` or `lorem`;
2. the **Usage** section contains a fenced code block (three backticks on their own line before and after) with a command that starts with `python`;
3. the **License** section names a licence, for example MIT, Apache-2.0, BSD-3-Clause, GPL-3.0 or CC BY 4.0;
4. the README contains at least one link written as `[descriptive text](https://...)`, where the text says where the link goes: not "here", "click here" or "link".

The project: `weather.py` reads `daily_weather.csv` (one row per day: date, temperature in degrees Celsius, rainfall in millimetres) and prints the monthly averages. The data is synthetic: it was generated by the script `make_data.py`. You may invent sensible details (this is practice), but keep them honest: no results you do not have. Inside a Python string, write the three backticks as they are; only the closing three double quotes end the string.

The weak README in the starter is:

```text
# weather
weather stuff

## Usage
run it

## License
TODO
```

## Common mistakes

### Writing the README for yourself
**What happens:** the README says `my project` or lists notes such as `fix plot later`. A stranger cannot tell what the project does. **Why:** you already know the project, so the missing information is invisible to you. **Fix:** read your README as a stranger would, or ask a friend to follow it without your help. Start with one sentence that says what the project does and for whom.

### Skipping the install and run steps
**What happens:** people clone the project, cannot run it, and give up. **Why:** steps such as "install Python 3.10" or "run from the project folder" feel obvious to the author. **Fix:** write the exact command in a fenced code block, and test it in a fresh folder.

### Leaving out the licence
**What happens:** others cannot legally reuse your code, even if they want to. **Why:** without a licence, the default is that nobody else has permission. **Fix:** choose a licence, add a `LICENSE` file, and name the licence in a License section.

### Showing code or results only as images
**What happens:** a screenshot of a command cannot be copied, and screen readers cannot read it. **Fix:** put code in fenced code blocks. If you show a chart, add alt text that states its main message, and give the key numbers in the text too.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A stranger finds your project and wants to run it on their own computer. Which README section helps them most?

- **A.** Results
- **B.** Installation and Usage, with the exact run command
- **C.** Contributing
- **D.** License

<details><summary>Show answer</summary>

**Answer:** B. Installation and Usage, with the exact run command

Installation and Usage tell a stranger what to install and the exact command to type. Results help a reviewer judge the work, Contributing helps people who want to help, and License tells people what they may reuse. All are useful, but none of them gets the project running.

</details>

**Question 2.** True or false: if code on GitHub has no licence, anyone may reuse it freely.

<details><summary>Show answer</summary>

**Answer:** False

Without a licence, the default copyright rules apply: others may usually look at the code, but they have no permission to copy, change or share it. If you want others to reuse your work, add a licence file and name the licence in the README. (This is general information, not legal advice; GitHub's licensing page in Go deeper explains more.)

</details>

**Question 3.** Which Markdown line makes a level-2 heading called Results?

- **A.** # Results
- **B.** ## Results
- **C.** **Results**
- **D.** Results:

<details><summary>Show answer</summary>

**Answer:** B. ## Results

Two # signs and a space make a level-2 heading. One # makes the level-1 title, **Results** only makes bold text (screen readers and checkers do not treat it as a heading), and Results: is an ordinary line.

</details>

**Question 4.** A first attempt at a heading finder keeps every line that starts with #. What does this code print?

```python
readme = "# Rain\n## Install\ntext\n### Details\n## Usage"
print([line for line in readme.split("\n") if line.startswith("#")])
```

<details><summary>Show answer</summary>

**Answer:** `['# Rain', '## Install', '### Details', '## Usage']`

startswith("#") is true for headings of every level, so the title (#) and the level-3 heading (###) are kept too, and the # signs stay in the text. A level-2 finder must test for "## " (two # and a space) and then remove those three characters.

</details>

**Question 5.** Which README line would the lesson's checker flag as a placeholder?

- **A.** TODO: add install steps
- **B.** python batting.py scorecards.csv
- **C.** Data: typed in from the club's own match sheets
- **D.** Code: MIT License (see LICENSE)

<details><summary>Show answer</summary>

**Answer:** A. TODO: add install steps

The checker flags any line that contains TODO or lorem, in any case. A TODO line tells the reader that something is still missing. The other three lines are real content: a run command, a data source and a licence.

</details>


## Go deeper
- [About the repository README file (GitHub Docs)](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) -- GitHub's explanation of where a README goes and how GitHub displays it, including automatic tables of contents and relative links. Free to read, no account needed; GitHub Docs content is licensed CC BY 4.0.
- [Basic writing and formatting syntax (GitHub Docs)](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) -- the Markdown reference for GitHub: headings, lists, links, images, code blocks and more, each with an example. Free to read, no account needed; CC BY 4.0.
- [Licensing a repository (GitHub Docs)](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) -- why a licence matters, what happens without one, and how to add one on GitHub. Free to read, no account needed; CC BY 4.0. It is general information, not legal advice.
