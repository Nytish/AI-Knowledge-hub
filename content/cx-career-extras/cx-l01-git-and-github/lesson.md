---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "CX-L01"
title: "Git and GitHub"
module: "CX"
objectives:
  - "You will be able to explain Git's model (working directory, staging area, commits, branches) and predict which changes a short sequence of git commands records."
  - "You will be able to write the correct git command sequence for common tasks: clone or init, add, commit with a clear message, create and switch branches, merge, pull and push."
  - "You will be able to use GitHub collaboration ideas (fork, pull request, review, issue) and write a .gitignore that keeps secrets, large data and generated files out of a repository."
duration_minutes: 75
difficulty: beginner
prerequisites: [M00-L01, M01-L04]
outcomes: ["OUT-CX-01"]
context_example: {region: global, description: "Keeping a history of a data-analysis notebook so you can go back to the version that worked last Tuesday."}
resources: ["RES-PROGIT-BOOK", "RES-GITHUB-DOCS-HELLO-WORLD", "RES-GIT-DOCS-REFERENCE"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Git and GitHub

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/cx-career-extras/cx-l01-git-and-github/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes. Prerequisites: M00-L01 (how programs run). You need Python lists and dictionaries (M01) for the exercises. You do not need Git, a terminal or a GitHub account: real `git` commands are shown as text, and the exercises use a small Python model of Git.*

## How to follow this lesson
Every lesson in this course can be followed in three ways. Choose the one that suits you. You can change your choice at any time.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Available for lessons that use only standard Python, like this one. It needs no account and no installation: Python runs inside your web browser. You find it as the *Exercise runner* in the section **Try it in your browser**, below the exercises on the lesson page. It runs the exercises only: choose an exercise, type your answer in the box, press **Run** to see what it prints and **Check my answer** to check it. The first time you press Run, the browser downloads the Python *runtime* (the program that runs Python in your browser). This is several megabytes, so it may be slow on a weak or paid-per-megabyte connection. If that is a problem, choose option 1.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer. Jupyter is free notebook software; it needs Python installed on your computer.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to explain Git's model (working directory, staging area, commits, branches) and predict which changes a short sequence of git commands records.
2. You will be able to write the correct git command sequence for common tasks: clone or init, add, commit with a clear message, create and switch branches, merge, pull and push.
3. You will be able to use GitHub collaboration ideas (fork, pull request, review, issue) and write a .gitignore that keeps secrets, large data and generated files out of a repository.

## Why it matters
On Tuesday your rainfall-analysis notebook works: the chart is right. On Thursday you try a new idea, change several cells, and now the chart is broken. You cannot remember what you changed. Maybe your folder already looks like this:

```text
rain_analysis.ipynb
rain_analysis_v2.ipynb
rain_analysis_final.ipynb
rain_analysis_final_v3_really_final.ipynb
```

Which one worked on Tuesday? Nobody knows. Now imagine three classmates in three cities sending these files to each other by e-mail. Each one edits a different copy, and somebody has to combine the changes by hand.

**Version control** solves this. A version-control tool keeps a history of your project: every saved version, who made it, when, and why. You can go back to any version, try ideas safely on the side, and combine work from several people. **Git** is the version-control tool almost every software and data team uses. **GitHub** is a website where people store Git projects online and work on them together. Almost every open-source tool in this course, and the capstone project in M07, uses them.

## Intuition first
Git and GitHub are not the same thing:

- **Git** is a program on your own computer. It works without internet and without any account.
- **GitHub** is one website (there are others) that keeps a copy of a Git project online and adds tools for teamwork.

A Git project is called a **repository** (or *repo*): a folder whose history Git records. Think of your changes moving through four places, from left to right:

![Four boxes from left to right: working directory, staging area, repository with a chain of commits c1, c2, c3 and a label main on c3, and GitHub. Arrows: git add, git commit, git push and git pull.](git-areas.svg)

**Text description of the diagram.** Box 1, the **working directory**, is your normal folder: the files as you edit them now. An arrow labelled `git add` goes to box 2, the **staging area**: the versions you have chosen for the next snapshot. An arrow labelled `git commit` goes to box 3, the **repository**, which holds a chain of **commits** c1, c2 and c3. Each commit points back to the one before it. A label called `main` points at the newest commit, c3: this label is a **branch**. Box 4 is **GitHub**, a remote copy online. `git push` sends commits from your repository to GitHub; `git pull` brings new commits back. Boxes 1 to 3 are on your computer; only box 4 is online.

Four ideas to keep:

1. **A commit is a snapshot.** It records the full state of every tracked file (a file Git already knows about), plus a message, the author, the time and the previous commit (its *parent*). Each commit gets an ID made from its content.
2. **The staging area lets you choose.** `git add` copies a file's *current* version into the staging area. Only what is staged goes into the next commit. If you edit the file again after `git add`, the new edit is not staged.
3. **A branch is a label, not a copy.** A branch is a name that points at one commit. When you commit, the label of the current branch moves forward to the new commit. Creating a branch copies no files.
4. **Commits stay on your computer until you push.** A commit is not "saved on GitHub". It is saved in your local repository until you run `git push`.

## Worked example
The notebook contains a tiny **Git simulator**: a few Python functions named after Git commands (`edit`, `add`, `commit`, `status`, `log`, `branch`, `switch`, `merge`). It is a simplified teaching model, not real Git: there are no conflicts, and `merge` handles only the simplest case. You do not need to understand the code inside the functions, only what each one does. The output under each block is what the notebook really printed.

### Step 1 -- edit, add, commit
Tuesday: the notebook works. We save that moment as a commit.

```python
repo = new_repo()
edit(repo, "rain_analysis.ipynb", "chart works")
edit(repo, "README.md", "how to run")
status(repo)
add(repo, "rain_analysis.ipynb")
add(repo, "README.md")
status(repo)
first = commit(repo, "Add rainfall notebook and README")
print("commit", first, "contains", repo["commits"][first]["files"])
```

```text
On branch main | staged: [] | changed, not staged: ['README.md', 'rain_analysis.ipynb']
On branch main | staged: ['README.md', 'rain_analysis.ipynb'] | changed, not staged: []
commit c367ff1 contains {'rain_analysis.ipynb': 'chart works', 'README.md': 'how to run'}
```

Before `add`, both files are *changed, not staged*. After `add`, both are staged. The commit stores both files and gets the ID `c367ff1`. The ID is made from the files, the message and the parent commit, so any change gives a different ID. Real Git makes its IDs in a similar way (they are much longer, and yours will be different).

### Step 2 -- edit after add
Predict first: the notebook is added, then edited **again**, and then committed. Which version does the commit record?

```python
edit(repo, "rain_analysis.ipynb", "monthly totals")
add(repo, "rain_analysis.ipynb")
edit(repo, "rain_analysis.ipynb", "monthly totals + experiment")   # edited AGAIN after add
status(repo)
second = commit(repo, "Add monthly totals")
print("commit", second, "contains", repo["commits"][second]["files"])
status(repo)
```

```text
On branch main | staged: ['rain_analysis.ipynb'] | changed, not staged: ['rain_analysis.ipynb']
commit 9a3eca8 contains {'rain_analysis.ipynb': 'monthly totals', 'README.md': 'how to run'}
On branch main | staged: [] | changed, not staged: ['rain_analysis.ipynb']
```

The commit recorded `"monthly totals"`: the version that was in the staging area. The later edit, `"monthly totals + experiment"`, is still only in your folder, so `status` lists it as *changed, not staged* both before and after the commit. Notice also that the second commit contains `README.md`, which did not change. A commit is a full snapshot of the project, not a list of changes.

### Step 3 -- the history
First we give up the unfinished experiment by putting the file back to its committed content (real Git has `git restore <file>` for this). Then `log` lists the commits from newest to oldest, the way `git log --oneline` does.

```python
edit(repo, "rain_analysis.ipynb", "monthly totals")   # give up the unstaged experiment
log(repo)
print("Last Tuesday's version:", repo["commits"][first]["files"]["rain_analysis.ipynb"])
```

```text
9a3eca8 Add monthly totals
c367ff1 Add rainfall notebook and README
Last Tuesday's version: chart works
```

Every commit remembers its parent, so the whole history is kept. Tuesday's working version is still there, inside commit `c367ff1`. In real Git, `git switch --detach c367ff1` or `git restore --source c367ff1 rain_analysis.ipynb` would bring it back (you do not need these commands for this lesson).

### Step 4 -- a branch is a label
You want to try a bar chart without risking the working version. You create a branch, commit on it, and merge it when it works.

```python
branch(repo, "try-new-chart")
print("labels after git branch:", repo["branches"])
switch(repo, "try-new-chart")
edit(repo, "rain_analysis.ipynb", "bar chart")
add(repo, "rain_analysis.ipynb")
third = commit(repo, "Try a bar chart")
print("labels after a commit on the branch:", repo["branches"])
switch(repo, "main")
print("main still shows:", repo["working"]["rain_analysis.ipynb"])
merge(repo, "try-new-chart")
print("labels after git merge:", repo["branches"])
print("main now shows:", repo["working"]["rain_analysis.ipynb"])
```

```text
labels after git branch: {'main': '9a3eca8', 'try-new-chart': '9a3eca8'}
labels after a commit on the branch: {'main': '9a3eca8', 'try-new-chart': '85e7164'}
main still shows: monthly totals
labels after git merge: {'main': '85e7164', 'try-new-chart': '85e7164'}
main now shows: bar chart
```

Read the labels line by line:

- `branch` added a second label, `try-new-chart`, on the **same** commit as `main` (`9a3eca8`). No files were copied.
- The commit on the branch moved only the current label, `try-new-chart`, to `85e7164`. `main` stayed where it was, so switching back to `main` shows the old file.
- `merge` moved `main` forward to the branch's commit. This simple case is called a **fast-forward**: `main` had no new commits of its own. If both branches have new commits, real Git creates a *merge commit* with two parents. If both changed the same lines, it reports a *merge conflict* and asks you to choose. The simulator does not model these cases.

### Step 5 -- the same work with real Git commands
Here is a short real session in a terminal (a text window where you type commands). Lines starting with `$` are what you type; you do not type the `$`. The other lines are what Git 2.43 printed when we ran it. Your commit IDs will be different.

```text
$ git init -b main rain-project
Initialized empty Git repository in .../rain-project/.git/
$ cd rain-project
(create README.md and analysis.py in your editor)
$ git status --short
?? README.md
?? analysis.py
$ git add README.md
$ git status --short
A  README.md
?? analysis.py
$ git commit -m "Add README"
[main (root-commit) 1b8ae0a] Add README
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
```

`??` means *untracked* (Git does not know the file yet); `A` means *added to the staging area*. After two more commits (one on a branch called `new-chart`), this is how the branch was merged:

```text
$ git switch main
Switched to branch 'main'
$ git merge new-chart
Updating df011f8..da69c83
Fast-forward
 analysis.py | 1 +
 1 file changed, 1 insertion(+)
$ git log --oneline
da69c83 Try a new chart
df011f8 Add analysis
1b8ae0a Add README
```

The everyday commands, and what each one does:

| Command | What it does |
|---|---|
| `git init` | turn the current folder into a new, empty repository |
| `git clone <url>` | download a copy of an existing repository, with its whole history, into a new folder |
| `git status` | show staged files and changed files that are not staged |
| `git add <file>` | copy the file's current version into the staging area |
| `git commit -m "<message>"` | save the staging area as a new commit on your computer |
| `git log --oneline` | list commits, newest first |
| `git switch -c <name>` | create a new branch and switch to it (`git branch <name>` only creates it) |
| `git switch <name>` | switch to an existing branch |
| `git merge <name>` | bring the commits of branch `<name>` into the current branch |
| `git pull` | download new commits from the remote and merge them into your branch (if your branch and the remote both have new commits, Git may ask you to choose merge or rebase first) |
| `git push -u origin <name>` | send your branch's commits to the remote called `origin`; `-u` remembers the link, so next time `git push` is enough |

A **remote** is another copy of the repository, usually on a website such as GitHub. When you clone, Git names it `origin` automatically. Two more habits:

- **Commit messages** say *what* changed and, if it is not obvious, *why*, in a short line that starts with a verb: `Fix wrong unit in rainfall chart`, not `update` or `stuff`.
- **`git status` is your friend.** Run it before `git add` and before `git commit` to see exactly what will be recorded.

Installing Git is optional for this lesson. If you want to try it, the Pro Git book in *Go deeper* explains how on every operating system.

### Step 6 -- working together on GitHub
GitHub adds teamwork tools on top of Git:

- **Fork:** your own copy of someone else's repository, on GitHub. You use a fork when you are not allowed to push to the original project, for example when you suggest a typo fix to a public tutorial.
- **Pull request (PR):** a request to merge the commits of one branch into another, usually into `main`. A PR shows the changes line by line, and the CI checks (automatic tests) if the project has them.
- **Review:** teammates or maintainers read the PR, comment on lines, ask for changes or approve it. Only then is it merged.
- **Issue:** a numbered discussion item for a bug, a question or an idea. A PR can say `Fixes #12` to link itself to issue 12.

The usual pattern is: one branch per change, a pull request for each branch, a review, then a merge. For a team project where you may push, you push your branch to the shared repository. For a project where you may not push, you fork it first, push to your fork, and open the pull request from there.

### Step 7 -- keep files out with .gitignore
Some files must never be committed:

- **secrets**: passwords, API keys and tokens (for example in a file called `.env`);
- **large or private data**: raw data files, personal data;
- **generated files**: things your computer creates automatically, such as `__pycache__` folders and `.pyc` files from Python, or logs and trained models you can recreate.

A file called `.gitignore` in the project folder lists *patterns* for files Git should not track. A pattern can contain `*`, which matches any characters except `/`. The notebook has a simplified version of Git's rules. We checked it against real Git (2.43) on every path in this lesson, and it agrees, but real Git has more rules for edge cases.

- A pattern **without** `/` matches a file name at any depth: `*.log` matches `logs/today.log`.
- A pattern **ending in** `/` matches a folder with that name, at any depth, and everything in it.
- A pattern **with** `/` before the end matches a path from the project folder: `output/*.png` matches PNG files directly inside `output`.
- A pattern starting with **`!`** brings a file back. When several patterns match one path, the **last** matching pattern decides. Exception: Git cannot bring back a file whose folder is ignored (after `models/`, the line `!models/keep.pkl` has no effect). Ignore the files in the folder instead, for example `models/*`. The simplified model in the notebook does not include this exception, and its `*` also matches `/`.

```python
def is_ignored(path, patterns):
    """Simplified .gitignore rules: the LAST pattern that matches the path decides."""
    ignored = False
    parts = path.split("/")
    for pattern in patterns:
        if pattern == "" or pattern.startswith("#"):
            continue                          # empty lines and comments do nothing
        negate = pattern.startswith("!")      # "!" brings a file back
        if negate:
            pattern = pattern[1:]
        if pattern.endswith("/"):             # "name/" = a folder with this name, at any depth
            hit = any(fnmatch(folder, pattern[:-1]) for folder in parts[:-1])
        elif "/" in pattern:                  # contains "/" = a path from the project folder
            hit = fnmatch(path, pattern.lstrip("/"))
        else:                                 # no "/" = a file name, at any depth
            hit = fnmatch(parts[-1], pattern)
        if hit:
            ignored = not negate
    return ignored

demo_patterns = ["*.log", "models/", "output/*.png", "!output/logo.png", "secrets.toml"]
demo_paths = ["run.log", "logs/today.log", "models/forest.pkl", "src/models.py",
              "output/chart.png", "output/logo.png", "secrets.toml", "config/secrets.toml", "README.md"]
for path in demo_paths:
    print(f"{path:22}", "ignored" if is_ignored(path, demo_patterns) else "kept")
```

```text
run.log                ignored
logs/today.log         ignored
models/forest.pkl      ignored
src/models.py          kept
output/chart.png       ignored
output/logo.png        kept
secrets.toml           ignored
config/secrets.toml    ignored
README.md              kept
```

`src/models.py` is kept: `models/` matches only a *folder* named `models`, not a file whose name starts with `models`. `output/logo.png` is kept because `!output/logo.png` comes after `output/*.png`. `config/secrets.toml` is ignored because `secrets.toml` has no `/`, so it matches at any depth.

**If a secret was committed.** Deleting the file in a new commit does not remove it: the old commits still contain it, and anyone who copied the repository has it. Follow this checklist:

1. **Revoke** the secret first: make the key or password invalid with the service that issued it, and create a new one.
2. Then remove it from the history with a history-rewriting tool (GitHub's documentation explains the current way), or start a fresh repository.
3. Add the file to `.gitignore` so it cannot happen again.

## Exercises
Do these in the notebook (option 3) or in the exercise runner below (option 2). If you only read, work out each answer on paper first; the task text says exactly what the check looks for.

**In the notebook.** For each exercise: replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. You do **not** need to restart the notebook. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). If you see `SyntaxError`, look for a missing bracket, quote or comma in your own cell. When your answer is right, the check prints `Correct!`.

**In the in-browser runner** (the *Exercise runner* in the section *Try it in your browser* below): choose the exercise, type your answer in the box, and press **Check my answer**. There is no separate check cell. A wrong answer shows `Not yet. Hint: ...`; a mistake in your code shows `Problem on line ... of your code:` and the error. Every run starts fresh, so keep all the starter lines in the box (each starter already contains everything the exercise needs). You can press **Run** first to see what your code prints. Code that runs longer than 5 seconds is stopped, and you can press **Stop** at any time. When your answer is right, you see `Correct!`.

### Warm-up
**Predict two commits.** Someone runs these steps in a new, empty repository. `v1` and `v2` stand for two versions of a file's content.

1. edit `clean.py` (content `"v1"`) and edit `notes.md` (content `"v1"`)
2. `git add clean.py`
3. `git commit -m "Add cleaning script"` (the first commit)
4. edit `clean.py` again (content `"v2"`)
5. `git add notes.md`
6. `git commit -m "Add notes"` (the second commit)

Write what each commit records as a dictionary `{file name: content}`: `first_commit` and `second_commit`. Think about two things: which content does `git add` copy, and does a commit store only the new changes or a full snapshot?

### Practice
**Order the commands for a team change.** You work on a team project whose repository is on GitHub, and you have permission to push to it. You want to fix a typo in its README and ask your teammates to review the fix. The steps below are shuffled, and one of them does not belong at all.

Write `order`, a list of the letters in the order you would do them. Leave out the step that is not needed. The commands are text: nothing is run.

The steps are:

```text
A  git push -u origin fix-typo
B  git clone https://github.com/example-org/weather-notes.git
C  git commit -m "Fix typo in installation steps"
D  git switch -c fix-typo
E  git add README.md
F  (edit README.md in your text editor and save it)
G  cd weather-notes
H  (on GitHub) open a pull request from fix-typo into main
X  git init
```

(`example-org/weather-notes` is a made-up address; nothing is downloaded.)

### Challenge
**Write a `.gitignore` for a data project.** The project folder contains the 12 files listed in the starter. Write `gitignore_lines`, a list of `.gitignore` patterns (one string per line of the file), so that:

- the secrets file `.env` is ignored, wherever it is;
- every CSV file directly inside the `data` folder is ignored (raw data is large and may be private) **except** `data/sample.csv`, a tiny example file the team wants to share;
- every `__pycache__` folder and every compiled `.pyc` file is ignored (Python creates them automatically);
- everything else is kept, including `data/README.md` and `results/metrics.csv`.

The check runs the simplified matcher from the `.gitignore` step of the worked example on the 12 paths. Two of its rules matter here: a pattern without `/` matches a file name at any depth, and when several patterns match, the **last** one decides. Write general patterns, not the file paths one by one: your list may have at most 6 lines, and the check also tries five other file names of the same kinds (for example another CSV file in `data`).

The 12 paths are: `.env`, `config/.env`, `data/sales.csv`, `data/stations.csv`, `data/sample.csv`, `data/README.md`, `README.md`, `src/app.py`, `src/old_helpers.pyc`, `src/__pycache__/app.cpython-312.pyc`, `results/metrics.csv` and `notebooks/analysis.ipynb`.

## Common mistakes

### Thinking a commit is already on GitHub
**What happens:** you commit, close your laptop, and your teammate cannot see your work. **Why:** `git commit` records a snapshot only in the repository on your computer. **Fix:** run `git push` to send your commits to GitHub. `git status` tells you when your branch is "ahead of" the remote, which means you have commits that are not pushed yet.

### Editing a file after `git add` and expecting the commit to include the edit
**What happens:** the commit contains an older version of the file. **Why:** `git add` copies the file's content *at that moment*; later edits are not staged. **Fix:** run `git status` before committing. If a file is listed as both staged and *not staged*, run `git add` on it again.

### Adding a file to `.gitignore` after it was committed
**What happens:** you add `data/raw.csv` to `.gitignore`, but Git still tracks it and still shows its changes. **Why:** `.gitignore` only affects files Git does not track yet. **Fix:** tell Git to stop tracking the file but keep it on your disk with `git rm --cached data/raw.csv`, then commit. The old commits still contain the file, which matters if it is private.

### Deleting a leaked secret with a new commit
**What happens:** you delete a committed `.env` file in a new commit and think the key is safe. **Why:** every earlier commit is still in the history, on your computer, on GitHub and in every clone. **Fix:** revoke the key and create a new one first; then clean the history; then add `.env` to `.gitignore`.

### Thinking a branch is a copy of all your files
**What happens:** you avoid branches because they seem to double your project, or you expect files to appear twice on disk. **Why:** a branch is only a label pointing at a commit; creating one copies no files. **Fix:** create a branch for every change you try (`git switch -c <name>`). It is cheap, and `main` stays safe.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Which sentence describes Git and GitHub correctly?

- **A.** Git and GitHub are two names for the same program.
- **B.** Git is a version-control tool that runs on your computer; GitHub is a website that hosts Git repositories.
- **C.** GitHub is the tool that records versions; Git is the website where you share them.
- **D.** You need a GitHub account before you can use Git.

<details><summary>Show answer</summary>

**Answer:** B. Git is a version-control tool that runs on your computer; GitHub is a website that hosts Git repositories.

Git records the history of a folder on your own computer and works without any account or internet. GitHub is one of several websites that store copies of Git repositories online and add collaboration tools such as pull requests and issues. So they are not the same program, the roles are not the other way round, and Git needs no GitHub account.

</details>

**Question 2.** You run git add report.py, then edit report.py again and save it, then run git commit -m "Update report" without another git add. What does the commit record for report.py?

- **A.** The version from the moment you ran git add
- **B.** The newest version, with your last edit
- **C.** Both versions
- **D.** Nothing, because the file changed after git add

<details><summary>Show answer</summary>

**Answer:** A. The version from the moment you ran git add

git add copies the file's content at that moment into the staging area, and git commit records the staging area. Your later edit is still only in your folder; git status would list report.py as changed but not staged. Run git add again if you want the newest version in the commit.

</details>

**Question 3.** You made two commits on your computer. Which command sends them to the repository on GitHub?

- **A.** git commit
- **B.** git pull
- **C.** git push
- **D.** git add

<details><summary>Show answer</summary>

**Answer:** C. git push

git push sends your local commits to the remote repository. git commit only records a snapshot on your computer, git add only stages files, and git pull does the opposite of push: it brings other people's commits from GitHub to your computer.

</details>

**Question 4.** This code models branches the way the lesson's simulator does: a branch is a label (a dictionary entry) that points at a commit ID. What does it print?

```python
branches = {"main": "a1f"}
head = "main"
branches["feature"] = branches[head]   # git branch feature
head = "feature"                       # git switch feature
branches[head] = "b72"                 # git commit creates commit b72
print(branches)
```

<details><summary>Show answer</summary>

**Answer:** `{'main': 'a1f', 'feature': 'b72'}`

git branch feature adds a new label pointing at the same commit as main (a1f); no files are copied. After git switch feature, the current label is feature, so the new commit b72 moves only that label. main still points at a1f until you merge.

</details>

**Question 5.** You notice that last week you committed and pushed a file containing a real API key. What should you do first?

- **A.** Delete the file in a new commit and push again
- **B.** Add the file name to .gitignore
- **C.** Revoke the key (make it invalid) and create a new one
- **D.** Make the repository private and continue as before

<details><summary>Show answer</summary>

**Answer:** C. Revoke the key (make it invalid) and create a new one

Anyone may already have copied the key, and old commits still contain it, so first make the key useless: revoke it with the service that issued it and create a new one. Deleting the file in a new commit leaves the key in the history. .gitignore only affects files that are not yet tracked. Making the repository private does not undo copies others already made. After revoking, you can clean the history and keep the new key out of the repository.

</details>

## Go deeper
- [Pro Git (2nd edition)](https://git-scm.com/book/en/v2) -- a complete book about Git by Scott Chacon and Ben Straub, hosted on git-scm.com; free to read online or download, no account needed. It is licensed CC BY-NC-SA 3.0 (non-commercial), so we only link to it. Chapters 1 to 3 cover installing Git, the basics and branching, at a slower pace and in more depth than this lesson.
- [Hello World (GitHub Docs)](https://docs.github.com/en/get-started/start-your-journey/hello-world) -- GitHub's own beginner tutorial (the link may forward you to the page's current address). Free to read, no account needed to read it; doing its steps needs a free GitHub account, which this lesson does not require. You create a repository, a branch, a commit and a pull request in the browser. GitHub Docs content is licensed CC BY 4.0.
- [Git Reference documentation](https://git-scm.com/docs) -- the official reference manual for every Git command, from the Git project; free, no account needed. It is a reference, not a tutorial: use it to look up one command, such as `git switch`, when you need the details.
