---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M07-L04"
title: "Deploying a demo on Hugging Face Spaces"
module: "M07"
objectives:
  - "You will be able to package a trained model for a demo: save and reload it, list pinned requirements, and write a predict function with input validation that you test locally."
  - "You will be able to run your demo locally as the main path, and describe the files of a hosted demo (app.py, requirements.txt, README metadata) and the options for sharing it, without relying on a paid plan."
  - "You will be able to run an automated pre-deployment check for secrets, licence, model card, example inputs and clear error messages on your project files."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M07-L03", "CX-L01"]
outcomes: ["OUT-M07-04"]
context_example: {region: global, description: "A small web demo where a shop owner enters order details and sees the predicted chance of a late delivery."}
resources: ["RES-HF-SPACES-OVERVIEW", "RES-HF-SPACES-GRADIO", "RES-SKLEARN-MODEL-PERSISTENCE"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Deploying a demo on Hugging Face Spaces

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m07-capstone/m07-l04-deploying-a-demo-on-hugging-face-spaces/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes. Prerequisites: M07-L03 (README, model card, clean repository) and CX-L01 (Git and GitHub). The notebook trains a tiny model on synthetic data and needs no account. Running the demo on your own computer is the main path; sharing it online is optional and never needs a paid plan.*

## How to follow this lesson
Every lesson in this course can be followed in three ways. Choose the one that suits you. You can change your choice at any time.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser (not available for this lesson).** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (NumPy and scikit-learn), so use option 3 (Colab or local Jupyter).
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; NumPy and scikit-learn are already installed there), or download it and run it in Jupyter on your own computer (needs Python, NumPy and scikit-learn: `pip install numpy scikit-learn`). It runs on any CPU in about 15 seconds and downloads nothing.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to package a trained model for a demo: save and reload it, list pinned requirements, and write a predict function with input validation that you test locally.
2. You will be able to run your demo locally as the main path, and describe the files of a hosted demo (app.py, requirements.txt, README metadata) and the options for sharing it, without relying on a paid plan.
3. You will be able to run an automated pre-deployment check for secrets, licence, model card, example inputs and clear error messages on your project files.

## Why it matters
Your capstone model predicts which shop orders will arrive late. As a notebook it helps nobody but you. A shop owner would like to type three numbers (distance, number of items, rush order or not) and read one sentence. A **demo** is a small web page that does this: the visitor fills in a form, the page calls your model and shows the result.

Putting a model in front of people also creates new risks. A visitor types text where a number belongs, and the app crashes. A package updates overnight and the app no longer builds. Worst of all, an access token that you pasted into the code becomes visible to everybody. This lesson shows how to prepare the model and the files so that these things do not happen, and how to check them automatically before you upload anything.

The main path in this lesson is to **run the demo on your own computer**: nothing is published and no account is needed. Sharing it online is **optional**, and this course never requires a paid plan for it.

## Intuition first
Think of a demo as a small restaurant kitchen with a window. The model is the cook; the *predict function* is the waiter who checks the order slip ("table number missing?") before it reaches the kitchen; the files are the recipe cards and shopping list that another kitchen needs to reproduce the dish. The pre-deployment check is the last look at the window before opening.

![Five boxes from left to right: model, save, predict function, files, preflight check. After the fifth box, the main path: run on your own computer (nothing is published). Optional: share online (account needed; check current plans).](demo-pipeline.svg)

**Text description of the diagram.** Five steps from left to right. (1) A **trained pipeline** in a notebook. (2) **Save** it to a file, load it back, and compare the predictions of both. (3) A **predict function** that checks its input and returns either a result or an error message. (4) The **files** of the demo: `app.py`, `requirements.txt` with pinned versions, and `README.md` with a block of metadata. (5) A **preflight check** for secrets, licence, model card, examples and error messages. After step 5 the **main path** is to run the app on your own computer (nothing is published). A second, **optional** branch is to share it online (an account is needed; check the current plans).

Four ideas to keep:

- **Hugging Face Spaces** is a service where a Space is a small app stored as a Git repository on the Hugging Face website. Each time you push a new commit, the Space rebuilds and restarts. **Gradio** is a Python library that builds a web form around a function; Gradio and Streamlit are examples of such libraries at the time of writing (2026); check the current options.
- **Save the whole pipeline**, not only the model, so that the scaler and the model stay together. Always reload it and compare predictions.
- **Unpickling can run code.** Python's `pickle` format, and tools built on it, can run code when a file is loaded. Load only files that you made yourself or that come from a source you trust.
- **Pin versions and keep secrets out.** `requirements.txt` names exact versions (`package==1.2.3`); tokens go into the secret settings of the service, never into your code.

## Worked example
The notebook contains the same steps. The output under each block is what the notebook really printed; library versions and the file path will differ on your computer. This example packages a different model from the exercises: a crop-yield estimator (synthetic data) for a farmer cooperative. The notebook first trains the late-delivery `model` for the exercises (600 synthetic orders; see the notebook).

### Step 1 -- a small crop-yield model
```python
rng_c = np.random.default_rng(3)
rain = rng_c.uniform(200, 900, 300)
soil = rng_c.integers(1, 6, 300)
crop_yield = 1.0 + 0.004 * rain + 0.5 * soil + rng_c.normal(0, 0.3, 300)
X_crop = np.column_stack([rain, soil])

crop_model = Pipeline([("scale", StandardScaler()), ("reg", LinearRegression())])
crop_model.fit(X_crop, crop_yield)
print("plots:", len(crop_yield), "| example estimate (t/ha):", round(float(crop_model.predict([[500, 3]])[0]), 2))
```

```text
plots: 300 | example estimate (t/ha): 4.52
```

### Step 2 -- save it, load it, compare
```python
import os
import tempfile
import joblib

folder = tempfile.mkdtemp()                       # a throw-away folder; nothing is kept
crop_path = os.path.join(folder, "crop_model.joblib")
joblib.dump(crop_model, crop_path)                # save the whole pipeline: scaler and regression together
crop_loaded = joblib.load(crop_path)              # load it back

print("file exists:", os.path.exists(crop_path))
print("small file (under 100 kB):", os.path.getsize(crop_path) < 100_000)
print("loaded is a new object:", crop_loaded is not crop_model)
print("same predictions on 20 plots:", np.allclose(crop_model.predict(X_crop[:20]), crop_loaded.predict(X_crop[:20])))
```

```text
file exists: True
small file (under 100 kB): True
loaded is a new object: True
same predictions on 20 plots: True
```

`joblib.dump` writes the whole pipeline to one file and `joblib.load` reads it back. The loaded object is a new object, and its predictions on 20 plots are the same (`np.allclose` allows for tiny rounding differences). The file is small. The warm-up asks you to repeat this with Python's own `pickle`.

### Step 3 -- a predict function that checks its input
```python
def predict_yield(plot):
    """Return {"yield_t_per_ha": value} or {"error": message}."""
    if not isinstance(plot, dict):
        return {"error": "the plot must be a dictionary"}
    for field in ["rainfall_mm", "soil_quality"]:
        if field not in plot:
            return {"error": "missing field: " + field}
    rainfall, soil_quality = plot["rainfall_mm"], plot["soil_quality"]
    if isinstance(rainfall, bool) or not isinstance(rainfall, (int, float)):
        return {"error": "rainfall_mm must be a number"}
    if not 0 <= rainfall <= 3000:                  # written this way, a NaN also fails the test
        return {"error": "rainfall_mm must be between 0 and 3000"}
    if isinstance(soil_quality, bool) or not isinstance(soil_quality, int):
        return {"error": "soil_quality must be a whole number"}
    if not 1 <= soil_quality <= 5:
        return {"error": "soil_quality must be between 1 and 5"}
    value = float(crop_loaded.predict([[rainfall, soil_quality]])[0])
    return {"yield_t_per_ha": round(value, 2)}

print(predict_yield({"rainfall_mm": 500, "soil_quality": 3}))
print(predict_yield({"rainfall_mm": -20, "soil_quality": 3}))
print(predict_yield({"rainfall_mm": "lots", "soil_quality": 3}))
print(predict_yield({"soil_quality": 3}))
print(predict_yield(None))
```

```text
{'yield_t_per_ha': 4.52}
{'error': 'rainfall_mm must be between 0 and 3000'}
{'error': 'rainfall_mm must be a number'}
{'error': 'missing field: rainfall_mm'}
{'error': 'the plot must be a dictionary'}
```

Each problem gets a message that names the field. `isinstance(x, bool)` excludes `True` and `False`, which Python treats as the numbers 1 and 0. The range test is written as `0 <= x <= 3000`, so that a value that is `nan` ("not a number") also fails it; with `x < 0 or x > 3000` a `nan` would slip through.

### Step 4 -- pin the requirements
```python
requirements_text = "\n".join([
    "numpy==" + np.__version__,
    "scikit-learn==" + sklearn.__version__,
    "joblib==" + joblib.__version__,
    "gradio",
])
print(requirements_text)
for line in requirements_text.split("\n"):
    print(f"{line:30} pinned: {'==' in line}")
```

```text
numpy==2.5.5
scikit-learn==1.9.1
joblib==1.6.0
gradio
numpy==2.5.5                   pinned: True
scikit-learn==1.9.1            pinned: True
joblib==1.6.0                  pinned: True
gradio                         pinned: False
```

The first three lines show the versions in this notebook; yours will differ. `gradio` has no version, so a Space would install whatever is newest on the day it builds. In your project, pin every line to the version that you tested. (A Space can also name the Gradio version in its metadata; see the configuration reference linked in the Gradio page.)

### Step 5 -- why you only load files you created
```python
import pickle

class Noisy:
    """A harmless demonstration: it only prints a message."""
    def __reduce__(self):
        return (print, ("this message was printed while the file was being LOADED",))

data = pickle.dumps(Noisy())
print("pickle created:", len(data) > 0)
pickle.loads(data)
```

```text
pickle created: True
this message was printed while the file was being LOADED
```

The message was printed while the data was being *loaded*: the file made Python run a function. This one only prints, but a file from a stranger could do anything that you can do. The scikit-learn page on model persistence, linked in *Go deeper*, discusses this in its security section.

### Step 6 -- the files of a hosted demo, as text
A Gradio demo, local or hosted, needs `app.py`, `requirements.txt`, a `README.md` whose first lines are a block of metadata, and your saved model. The notebook builds the texts only; it does not install Gradio and does not use the network.

```python
app_py = """import gradio as gr
import joblib

model = joblib.load("crop_model.joblib")

def estimate(rainfall_mm, soil_quality):
    if rainfall_mm is None or not 0 <= rainfall_mm <= 3000:
        return "Error: rainfall must be a number between 0 and 3000"
    if soil_quality is None or not 1 <= soil_quality <= 5:
        return "Error: soil quality must be between 1 and 5"
    value = float(model.predict([[rainfall_mm, int(soil_quality)]])[0])
    return f"Estimated yield: {value:.1f} tonnes per hectare (synthetic model)"

demo = gr.Interface(
    fn=estimate,
    inputs=[gr.Number(label="Rainfall (mm)"), gr.Slider(1, 5, step=1, label="Soil quality (1 to 5)")],
    outputs=gr.Textbox(label="Result"),
    examples=[[500, 3], [300, 2]],
)
demo.launch()
"""

readme_md = """---
title: Crop yield demo
sdk: gradio
app_file: app.py
---

# Crop yield demo
A classroom demo with a synthetic model. Not for decisions about real farms.
"""

leaky_app = 'api_key = "abc123secret"\nprint("hello")\n'
print("app.py lines:", app_py.count("\n"), "| README starts with a metadata block:", readme_md.startswith("---"))
print("key-like assignment found:", __import__("re").search(r"api_key\s*=\s*[\"']\w+[\"']", leaky_app) is not None)
```

```text
app.py lines: 20 | README starts with a metadata block: True
key-like assignment found: True
```

The app text is shown, not run, in the notebook. Look at it as a reader: the function checks its inputs and returns an error message (the same idea as Step 3, and what the preflight check looks for), every input has a label, the output is text, and `examples=` gives visitors two inputs to click. The metadata block between the two `---` lines tells the Space which SDK (software kit) and which file to use. Keys and values can change, so check the current configuration reference on the Hugging Face website before you upload.

### Step 7 -- run the demo on your own computer (main path)
This path needs no account and no payment. It is the way to finish the capstone demo.

1. Install Gradio once, in a terminal: `pip install gradio`.
2. Put these files in one folder: `app.py`, `requirements.txt`, `README.md` and the saved model file (`crop_model.joblib` in the example; your own model file in your project).
3. In that folder run `python app.py`.
4. The terminal prints a local address (it starts with `http://127.0.0.1`). Open it in your browser. The app runs only on your computer; nobody else can reach it.
5. Try the examples, then type a wrong value on purpose (for instance a soil quality of 9) and check that you see a clear message instead of a crash.
6. Check the page with the keyboard only (Tab, Space and Enter): every input must be reachable.
7. Stop the app with Ctrl+C in the terminal.

Put a screenshot of the running app and a short description in your README. That is enough to show your demo to a reader.

### Step 8 -- (optional) share it online
Everything in this step is optional. Reading it needs no account. The facts below are examples at the time of writing (November 2026); check the current pages in *Go deeper* before you decide anything.

- **Where.** Hugging Face Spaces stores a demo as a Git repository (CX-L01), so you can upload the files on the website or push them with Git. The files are the same as in Step 7: `app.py`, `requirements.txt`, `README.md` with the metadata block, and the model file.
- **Cost.** When this lesson was written, the Spaces overview page said that static Spaces were free, and that Gradio and Docker Spaces needed a paid plan to create. **This course never requires a paid plan.** If you do not want to pay, use a free option or skip online sharing; Step 7 already meets the goal. The lesson states no prices: plans change, so read the current page.
- **A free static option.** A static Space hosts a plain web page. It cannot run your Python model, but it can show your README text, results table and screenshots of the local app, so that visitors see what you built. Other free places for such a page exist; check which are available when you read this.
- **Visibility.** The overview page lists public, protected and private visibility. Choose what you are comfortable with, and only if your plan allows it.
- **Secrets.** If an online app needs a token, add it in the **Settings** page of the service as a secret. Never write it in `app.py`.
- **After a push** the service rebuilds the app. Watch the build log for errors.

## Exercises
Do these in the notebook. If you only read, work out each answer on paper first; the task text says exactly what the check looks for.

**In the notebook.** For each exercise: replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. You do **not** need to restart the notebook. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, it stopped with an error before it finished, or your cell did not create that name (keep the names exactly as the starter shows them). If you see `SyntaxError`, look for a missing bracket, quote or comma in your own cell. When your answer is right, the check prints `Correct!`.
### Warm-up
**Save the model and load it back.** The starter gives you a file path in a temporary folder. (1) Write the trained pipeline `model` to that file with Python's `pickle` module; open the file in binary mode. (2) Read it back into a new variable `reloaded`. The check compares the predictions of both models on the first 20 orders and looks at the file. Run the cell that trains `model` first.

### Practice
**A validated predict function.** Write `predict(order)` for the late-delivery `model`. The order is a dictionary with the keys `distance_km`, `n_items` and `is_rush`. For a valid order, return `{"late_probability": p}`, where `p` is the model's probability that the order is late (the model's `predict_proba` gives one probability for each class; the late class is class 1). Otherwise return `{"error": message}`, where the message is text that names the field to fix. The rules:

- the order must be a dictionary, and all three keys must be present;
- `distance_km` is a number (not text, not `True` or `False`) from 0.5 to 100 kilometres, both ends included;
- `n_items` is a whole number (an `int`, not `True` or `False`) from 1 to 50, both ends included;
- `is_rush` is `0`, `1`, `False` or `True`.

The check sends nine invalid orders, including a distance that is `nan`, and expects an error message that names the right field for each.

### Challenge
**The pre-deployment check.** Write `preflight(files)`. `files` is a dictionary `{file name: content text}` for the files of a Space. It returns a list of problem texts, in this order (an empty list means no problem):

1. **Secrets.** For every file, in the order of the dictionary: if its content contains `hf_` followed by 20 or more letters or digits, add `"secret in <file name>"` (once per file). The token in the starter is an obviously fake example.
2. **requirements.txt.** If the file is missing: `"missing: requirements.txt"`. Otherwise, for each line (spaces at the ends removed) that is not blank, does not start with `#` and does not contain `==`: `"unpinned: <the line>"`.
3. **README.md.** If the file is missing: `"missing: README.md"`. Otherwise its metadata block must start on the **first line** with `---` and end at the next line that is `---`. For each of the keys `sdk` and `app_file` (in this order) that does not start a line inside the block: `"README metadata missing: <key>"`.
4. **Other files.** `"missing: LICENSE"` and `"missing: model_card.md"`, in this order, for each one that is missing.
5. **app.py.** If it is missing: `"missing: app.py"`. Otherwise `"app.py: no example inputs"` if the text `examples` is not in it, and then `"app.py: no error handling"` if the word `error` (in any capital letters) is not in it.

The starter has a flawed and a clean project. The check also tries tricky projects that you cannot see. Think first what the report for the flawed project must contain. A script like this catches common mistakes; it does not replace reading your files yourself.

## Common mistakes

### Putting a token in app.py
**What happens:** a private key or access token sits in the code of a repository that may be public. **Why:** it works on your computer, so it looks fine. **Fix:** keep tokens in the Space's secret settings (or an environment variable on your computer), list local secret files in `.gitignore`, and run the preflight check. If a token was ever committed, revoke it and create a new one: deleting it later does not remove it from the history.

### Unpinned packages
**What happens:** the demo worked yesterday and fails to build today. **Why:** a library released a new version that behaves differently. **Fix:** write `package==version` for every line of `requirements.txt`, using the versions you tested with.

### Believing a demo must be public
**What happens:** you skip the demo because you do not want a public page, or because hosting seems to cost money. **Fix:** run it on your own computer (Step 7); that is the main path and nothing is published. Share online only if you want to, and keep it private if your plan allows it. Check the current plans and visibility options; the lesson does not promise any price or limit.

### Loading a pickle file from a stranger
**What happens:** loading the file runs code that you did not write. **Fix:** load only files that you created or that come from a source you trust, and read the security section of the scikit-learn page on model persistence.

### No example inputs and no error messages
**What happens:** visitors do not know what to type, enter something strange and see a crash. **Fix:** give two or three examples that work, validate every input, and return a message that says which field to change.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Why should you reload a saved model and compare its predictions with the original before you deploy?

- **A.** Because loading a model makes it more accurate
- **B.** To check that the saved file really holds the whole model and gives the same predictions, so that a broken file shows up on your computer and not in front of users
- **C.** Because the file is deleted after the first load
- **D.** Because Spaces refuse models that were not reloaded first

<details><summary>Show answer</summary>

**Answer:** B. To check that the saved file really holds the whole model and gives the same predictions, so that a broken file shows up on your computer and not in front of users

A file can be incomplete, saved with the wrong object or incompatible with the library version. Comparing predictions on a few rows is a cheap test that the round trip works. Loading does not change the model.

</details>

**Question 2.** A small demo validates its input before it predicts. What does this code print?

```python
def predict_price(item):
    if "weight_kg" not in item:
        return {"error": "missing field: weight_kg"}
    if item["weight_kg"] <= 0:
        return {"error": "weight_kg must be positive"}
    return {"price": item["weight_kg"] * 2}

print(predict_price({"weight_kg": -5}))
```

<details><summary>Show answer</summary>

**Answer:** `{'error': 'weight_kg must be positive'}`

The field is present, so the first test passes; -5 is not above zero, so the second test returns an error dictionary and the price line is never reached. A function that returns a clear message instead of crashing lets the demo show the user what to fix.

</details>

**Question 3.** Which file of a Hugging Face Space holds the metadata that names the SDK and the entry file?

- **A.** app.py
- **B.** requirements.txt
- **C.** README.md, in the block between the two --- lines at the top
- **D.** LICENSE

<details><summary>Show answer</summary>

**Answer:** C. README.md, in the block between the two --- lines at the top

The Space settings are written as a YAML block at the top of README.md (keys such as title, sdk and app_file). app.py is the entry file that the metadata points to, requirements.txt lists the packages, and LICENSE holds the licence text. Check the current configuration reference for the exact keys, because they can change.

</details>

**Question 4.** True or false: you must publish a public demo to complete the capstone.

<details><summary>Show answer</summary>

**Answer:** False

Publishing is optional. Running the app on your own computer (python app.py) is the main path and meets the goal: a working demo that you can show. Sharing it online is optional, and a private Space is only an option if your plan allows it.

</details>

**Question 5.** Your demo needs an access token. Where should the token go?

- **A.** In app.py, because the repository is yours
- **B.** In the secret settings of the Space (or an environment variable on your own computer), never in the code or in a file you commit
- **C.** In README.md, so that visitors can find it
- **D.** In requirements.txt, next to the packages

<details><summary>Show answer</summary>

**Answer:** B. In the secret settings of the Space (or an environment variable on your own computer), never in the code or in a file you commit

Spaces can be public, and anything in the repository can be copied. The Hugging Face documentation tells you to put secrets in the Space's settings instead of in the code. If a token was ever committed, treat it as stolen: revoke it and create a new one.

</details>

## Go deeper
- [Spaces Overview (Hugging Face Hub documentation)](https://huggingface.co/docs/hub/spaces-overview) -- creating a Space, its visibility levels, managing secrets and environment variables, and hardware and plans. Free to read, no account needed (creating a Space needs an account). The documentation is in a repository under the Apache-2.0 licence; the page itself shows no licence line. Plans and hardware change, so use it for the current facts and do not rely on this lesson for prices.
- [Gradio Spaces (Hugging Face Hub documentation)](https://huggingface.co/docs/hub/spaces-sdks-gradio) -- a step-by-step example of creating a Gradio Space: the requirements file and the app file. Free to read, no account needed; Apache-2.0 repository licence as above. Its example uses a different, larger model than ours.
- [Model persistence (scikit-learn user guide)](https://scikit-learn.org/stable/model_persistence.html) -- the ways to save a scikit-learn model (pickle, joblib and others) and a section on security and maintainability limitations. Free to read, no account needed; BSD-3-Clause licence.
