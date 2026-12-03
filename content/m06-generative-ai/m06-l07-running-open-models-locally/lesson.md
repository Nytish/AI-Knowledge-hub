---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M06-L07"
title: "Running open models locally"
module: "M06"
objectives:
  - "You will be able to estimate whether an open-weight model fits a computer's memory from its parameter count and quantisation (bits per weight) with a small calculator."
  - "You will be able to explain the local workflow with Ollama or llama.cpp (get GGUF weights, run the model, call a local HTTP endpoint) and check a model's licence before use."
  - "You will be able to write client code that builds a request for a local model endpoint and falls back with a clear message when no server is running, with real calls guarded by RUN_OPTIONAL = False."
duration_minutes: 60
difficulty: intermediate
prerequisites: ["M06-L01"]
outcomes: ["OUT-M06-08"]
context_example: {region: global, description: "A student with an 8 GB laptop wants to summarise their own notes offline, without sending them to a hosted service."}
resources: ["RES-OLLAMA-DOWNLOAD", "RES-OLLAMA-LIBRARY", "RES-HF-GGUF"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Running open models locally

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m06-generative-ai/m06-l07-running-open-models-locally/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 60 minutes (less if you only read). Prerequisites: M06-L01 (parameters, tokens and sampling temperature), and Python functions, dictionaries and `try`/`except` from M01. You do not need a GPU, admin rights or fast internet, and you do not have to install anything: the install is an optional, clearly marked path.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only, without network access. This lesson's exercises use only standard Python, but its notebook also has an optional cell that calls a model server on your own computer over the network (with `urllib`), so the website does not offer the runner for this lesson. Use option 1 to read, and option 3 to do the exercises.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python installed).

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to estimate whether an open-weight model fits a computer's memory from its parameter count and quantisation (bits per weight) with a small calculator.
2. You will be able to explain the local workflow with Ollama or llama.cpp (get GGUF weights, run the model, call a local HTTP endpoint) and check a model's licence before use.
3. You will be able to write client code that builds a request for a local model endpoint and falls back with a clear message when no server is running, with real calls guarded by RUN_OPTIONAL = False.

## Why it matters
A student has a laptop with 8 GB of memory and a folder of lecture notes. They want a model to summarise the notes, but they do not want to upload them to a hosted service, and their internet is not always reliable. Can a language model run on the laptop itself?

Often, yes. **Open-weight models** are models whose trained numbers (the *weights*) you can download and run on your own computer. Free programs such as Ollama and llama.cpp make this possible on an ordinary laptop, without a GPU and without any account or payment. A model on your own machine keeps working offline, and your text stays on your computer. The same idea helps a school or clinic with unreliable internet, or a researcher who must keep interview transcripts on their own machine.

But a model download is several gigabytes, and a model that does not fit in memory will be very slow or will not start at all. So first do the arithmetic. This lesson shows you how, and how to write code that talks to a local model safely.

## Intuition first
A language model is mostly a very long list of numbers, its **parameters** (or weights). A "7B" model has about 7 billion of them. Each number is stored with a certain number of **bits**: 16 bits is common for the original files. **Quantisation** stores each number with fewer bits, for example 8 or 4, by rounding it to one of fewer possible values. Fewer bits mean a smaller file and less memory, but the rounding can lower the quality of the answers a little, or noticeably at very low bit counts.

So the memory for the weights is simply:

**weights in GB = parameters x bits per weight / 8 / 1,000,000,000** (8 bits make 1 byte; here 1 GB = 1e9 bytes).

The weights are not the only thing in memory. Picture the computer's memory as one bar that must hold everything at once:

![The memory of an 8 GB laptop drawn as one bar, filled from the left by the operating system and apps, the model weights, the KV cache and the runtime, with some free space left; the formula weights GB = parameters (billions) x bits / 8 is written under the weights.](memory-budget.svg)

**Text description of the diagram.** A long bar stands for all the memory of an 8 GB laptop. From the left it is filled by: *system + apps* (the operating system, the browser and other programs), *weights* (labelled with the formula parameters in billions x bits / 8), *KV cache* (drawn dashed; a note says it grows with the number of tokens in the input and the reply, the context length), and *runtime* (the model program itself). The rest on the right is *free*. A sentence under the bar says: if system + weights + KV cache + runtime is more than the whole bar, the model does not fit. The sizes are illustrative.

The **KV cache** is short for *key-value cache*. While the model writes, it keeps some numbers (keys and values, from the attention mechanism you met in M05B-L04) for every token of the context, so it does not have to recompute them. The longer the input and reply, the bigger it gets.

## Worked example
The notebook contains the same steps. The output under each block is what Python really printed.

### Step 1 -- the arithmetic for one model
Take a fictional model with 3 billion parameters and try three precisions.

```python
params = 3e9   # a fictional model with 3 billion parameters (3e9 means 3 x 10**9)
for bits in [16, 8, 4]:
    gigabytes = params * bits / 8 / 1e9     # bits -> bytes (8 bits = 1 byte) -> GB (1e9 bytes)
    print(f"{bits:2} bits per weight -> {gigabytes:.1f} GB of weights")
```

```text
16 bits per weight -> 6.0 GB of weights
 8 bits per weight -> 3.0 GB of weights
 4 bits per weight -> 1.5 GB of weights
```

A "3B" model needs 3 GB for its weights only at 8 bits. At 16 bits it needs twice as much, at 4 bits half. So "a 7B model needs 7 GB" is only true at 8 bits per weight; the bits always matter.

One detail for later: real quantised files (for example a GGUF type such as `Q4_K_M`) store some extra numbers, such as scaling factors, so they use a little more than the plain bit count suggests. Treat the formula as a lower bound and check the actual file size on the model page.

### Step 2 -- a table of fictional models
Here are the models we will compare. The names and sizes are made up for this lesson.

```python
# A table of FICTIONAL models, written for this lesson (names and sizes are made up).
MODELS = [
    {"name": "pocket-1b",    "params_billion": 1.0,  "bits": 4},
    {"name": "notes-3b",     "params_billion": 3.0,  "bits": 4},
    {"name": "notes-3b-f16", "params_billion": 3.0,  "bits": 16},
    {"name": "helper-7b",    "params_billion": 7.0,  "bits": 4},
    {"name": "helper-7b-q8", "params_billion": 7.0,  "bits": 8},
    {"name": "big-13b",      "params_billion": 13.0, "bits": 4},
    {"name": "big-13b-q8",   "params_billion": 13.0, "bits": 8},
]
for m in MODELS:
    print(f"{m['name']:13} {m['params_billion']:5} billion parameters, {m['bits']:2} bits per weight")
```

```text
pocket-1b       1.0 billion parameters,  4 bits per weight
notes-3b        3.0 billion parameters,  4 bits per weight
notes-3b-f16    3.0 billion parameters, 16 bits per weight
helper-7b       7.0 billion parameters,  4 bits per weight
helper-7b-q8    7.0 billion parameters,  8 bits per weight
big-13b        13.0 billion parameters,  4 bits per weight
big-13b-q8     13.0 billion parameters,  8 bits per weight
```

### Step 3 -- one fit check by hand
To decide whether a model fits, add an **overhead** to its weights: the memory for the operating system and other programs, the runtime and a modest KV cache. How much you need depends on your computer and on how you use it, so treat the overhead as an *assumption* you choose, not as a fact. Here is a small 4 GB computer with 1.5 GB set aside, and the two versions of `notes-3b`, worked out by hand with the Step 1 formula (parameters in billions x bits / 8 = GB):

| Model | Weights | Plus overhead | Fits in 4 GB? |
|---|---|---|---|
| notes-3b (4 bits) | 3.0 x 4 / 8 = 1.5 GB | 1.5 + 1.5 = 3.0 GB | yes: 3.0 <= 4 |
| notes-3b-f16 (16 bits) | 3.0 x 16 / 8 = 6.0 GB | 6.0 + 1.5 = 7.5 GB | no: 7.5 > 4 |

The 4-bit version fits; the 16-bit version of the same model does not. To see how much memory your own computer has free, look in Task Manager (Windows), Activity Monitor (macOS) or run `free -h` (Linux).

### Step 4 -- the KV cache grows with the context
Here is a **simplified** estimate for a fictional model design with 32 layers and a hidden size of 4096, storing each number in 2 bytes.

```python
def kv_cache_gb(layers, context_tokens, hidden_size, bytes_per_number=2):
    """SIMPLIFIED estimate of the KV cache: 2 (keys and values) x layers x tokens x hidden size x bytes."""
    return 2 * layers * context_tokens * hidden_size * bytes_per_number / 1e9

# A fictional model design with 32 layers and a hidden size of 4096.
for context_tokens in [2048, 8192, 32768]:
    print(f"{context_tokens:6} tokens of context -> KV cache about {kv_cache_gb(32, context_tokens, 4096):.2f} GB")
```

```text
  2048 tokens of context -> KV cache about 1.07 GB
  8192 tokens of context -> KV cache about 4.29 GB
 32768 tokens of context -> KV cache about 17.18 GB
```

The cache grows in direct proportion to the context: four times the tokens, four times the memory. At 32,768 tokens this simplified design would need more memory for the cache than a 4-bit 7B model needs for its weights. Many recent models share keys and values between attention heads (*grouped-query attention*) and need several times less, so treat this as a high estimate for illustration. The lesson is the shape, not the exact number: a model that fits "on paper" can still run out of memory with very long inputs. Local runtimes let you set the context length; a smaller setting uses less memory.

### Step 5 -- the local workflow (read, do not run)
Nothing in this step runs in the notebook or in the tests. The commands are shown as text so you can follow them later on your own computer, if you choose to. Tools and commands change; these are **examples at the time of writing (2026); check the current official documentation**.

**Option A: Ollama** (free; the software is open source under the MIT licence).

1. **Install.** On Windows and macOS, download the installer from the Ollama download page (see *Go deeper*) and open it. On Linux, the same page shows a one-line install command; read what a script does before you run it.
2. **Choose a small model.** Open the Ollama model library (see *Go deeper*), pick a small model (for an 8 GB laptop, start with one of the smallest, about 1-4 billion parameters), and **open its licence first** (Step 6). The download is usually one to several gigabytes; use a connection you can afford.
3. **Download it:** `ollama pull <model-name>` in a terminal (a text window for typing commands).
4. **Chat with it:** `ollama run <model-name>`. Everything runs on your computer.
5. **Use it from code.** Ollama runs a small *server* (a program that waits for requests) on your own computer, at `http://localhost:11434`. *localhost* means "this computer"; 11434 is the *port* number. If it is not already running, start it with the Ollama app or with `ollama serve`. A request to its `/api/generate` endpoint is a small JSON document:

```text
curl http://localhost:11434/api/generate -d '{"model": "<model-name>", "prompt": "Summarise: ...", "stream": false}'
```

The reply is JSON too, with the generated text under the key `"response"`. `"stream": false` asks for one complete reply instead of many small pieces.

**Option B: llama.cpp** (free, open source), the C/C++ program that many local tools are built on, runs a model file in **GGUF** format (for example from the Hugging Face Hub; see *Go deeper*) with its command-line tool or its built-in HTTP server. Its command names and settings have changed between versions, so follow the project's current README rather than a copied command.

**What is GGUF?** A single-file format for model weights plus the information needed to run them (such as the tokenizer and settings), designed for llama.cpp. One model is often offered as several GGUF files with different quantisation types, from 16-bit to 4-bit or lower. Smaller files need less memory but may answer less well.

**CPU or GPU?** A GPU is not required: small quantised models run on an ordinary CPU, only more slowly, so try a small model first. A GPU with enough memory of its own makes generation much faster.

**Local is not automatically safe.** Running locally keeps your text on your computer, but you still need to: download only from the official sites; check the model's licence; and know what the software sends over the network (for example, update checks, or optional cloud features some tools offer).

### Step 6 -- check the licence before you use a model
"Open weights" means the weights are available, **not** that every use is allowed. Each model has its own licence. Here is a short **fictional** licence and three questions to ask of every licence.

```python
FICTIONAL_LICENCE = """Example Model Licence 1.0 (fictional, written for this lesson)
1. You may use, copy and modify the model for research and personal projects.
2. Commercial use requires written permission from the publisher.
3. You must not use the model or its outputs to give medical diagnoses.
4. Keep this licence text with every copy of the model or of files made from it."""

QUESTIONS = {"Can I use it commercially?": "commercial",
             "What uses are forbidden?": "must not",
             "What must I do when I share it?": "keep this licence"}
for question, keyword in QUESTIONS.items():
    lines = [line for line in FICTIONAL_LICENCE.splitlines() if keyword in line.lower()]
    print(question, "->", lines)
```

```text
Can I use it commercially? -> ['2. Commercial use requires written permission from the publisher.']
What uses are forbidden? -> ['3. You must not use the model or its outputs to give medical diagnoses.']
What must I do when I share it? -> ['4. Keep this licence text with every copy of the model or of files made from it.']
```

A keyword search only helps you *find* the relevant lines; always read the whole licence and the model card. Questions to ask: may I use it commercially? Which uses are forbidden? What must I do when I share the model or its outputs? Are there limits such as a maximum number of users? For a personal summary tool this fictional licence is fine; for a paid product it is not, without permission.

### Step 7 -- client code you can test without a server
Code that talks to a server has to cope with the server being absent. A clean way is to pass the part that does the network call, the **transport**, into your function as an argument. In tests you pass a *fake* transport that never touches the network; in real use you pass one that makes an HTTP request.

```python
OLLAMA_URL = "http://localhost:11434"   # Ollama's default local address, as documented at the time of writing

def list_local_models(transport):
    """Ask the local server which models are installed. `transport(url, body)` does the actual HTTP call."""
    try:
        reply = transport(OLLAMA_URL + "/api/tags", None)
    except ConnectionError:
        return "No local model server is running, so no models can be listed."
    return [m["name"] for m in reply["models"]]

def fake_server(url, body):
    """A pretend server for testing: it returns a fixed reply and never touches the network."""
    return {"models": [{"name": "notes-3b:latest"}, {"name": "pocket-1b:latest"}]}

def no_server(url, body):
    """A pretend failure: what happens when nothing is listening on the port."""
    raise ConnectionError("connection refused")

print(list_local_models(fake_server))
print(list_local_models(no_server))
```

```text
['notes-3b:latest', 'pocket-1b:latest']
No local model server is running, so no models can be listed.
```

`list_local_models` works the same with both transports, and it never crashes when no server is running: it catches `ConnectionError` and returns a clear message. (`/api/tags` is the Ollama endpoint that lists installed models, at the time of writing.) A real HTTP transport is in the notebook's optional cell, switched off with `RUN_OPTIONAL = False`. One detail there: Python's `urllib` reports "nothing is listening" as a `URLError`, so the real transport turns that into `ConnectionError`, and your client code only needs to catch one kind of error.

## Exercises
Do these in the notebook. Each one has an automatic check that tells you if you are right. None of them touches the network.

**How to do the exercises.** In the notebook (Colab or Jupyter), replace every `...` in the *Your turn* cell, run it with *Shift + Enter*, then run the check cell below it. If your answer is not right yet, the check cell shows an error whose **last line** starts with `AssertionError: Not yet. Hint:`. (The in-browser runner is not offered for this lesson; see *How to follow this lesson*.)

A "Not yet" message is normal. Read the hint, change your code, run your cell again and run the check again. If you see `NameError`, Python does not know one of the names: run the cells above first (and your own cell), and check that your code really creates the name the task asks for. When your answer is right, the check prints `Correct!`.

### Warm-up
**Memory for the weights.** Write `weights_gb(params_billion, bits_per_weight)` that returns the memory for the weights in GB (1 GB = 1e9 bytes, 8 bits = 1 byte). `params_billion` is in billions: `7` means 7 billion parameters. The check tries three models.

### Practice
**Which models fit?** Write `fits(models, ram_gb, overhead_gb)` that returns a list of the **names** of the models whose weights (use your `weights_gb`) plus `overhead_gb` are **at most** `ram_gb`, in the order of the `models` list. The check uses `MODELS` from Step 2 on two machines (8 GB and 16 GB, with 3.5 GB overhead) and two edge cases. If you did not finish the warm-up, do it first: `fits` uses `weights_gb`.

### Challenge
**A local-model client with a fallback.** Write two functions:

- `build_request(model, prompt, temperature)` returns the request body as a dict: `{"model": ..., "prompt": ..., "stream": False, "options": {"temperature": ...}}`. (This is the shape this lesson documents; it matches Ollama's `/api/generate` at the time of writing, where `temperature` goes inside `"options"`.)
- `ask_local(prompt, transport, model=MODEL, temperature=0.2)` sends that body with `transport(OLLAMA_URL + "/api/generate", body)`. If the transport raises `ConnectionError`, it returns the given `FALLBACK` text. If the reply has the key `"error"`, it returns `"The local server answered with an error: "` followed by the message. Otherwise it returns the text under `"response"`.

The check uses fake transports only: one that raises `ConnectionError`, one that records what you sent and replies `"Hello!"`, and one that replies with an error.

## Common mistakes

### Thinking "7B means 7 GB"
**What happens:** you download a 16-bit file of a 7B model for an 8 GB laptop, and it does not start or is extremely slow. **Why:** memory depends on bits per weight: the same model needs twice as much at 16 bits as at 8 bits. **Fix:** compute parameters x bits / 8 first, then add an overhead, and choose a quantised file that fits.

### Forgetting the KV cache and the rest of the computer
**What happens:** the weights fit with a little room to spare, but long documents crash the run or make the computer swap and freeze. **Why:** the operating system, other programs, the runtime and the KV cache need memory too, and the cache grows with the context. **Fix:** leave generous headroom, close other programs, and lower the context length or pick a smaller model.

### Assuming quantisation is free
**What happens:** a very low-bit file fits easily, but its answers are clearly worse. **Why:** fewer bits mean coarser numbers. **Fix:** use the highest precision that fits comfortably, and compare a few answers on your own task (M06-L06 shows how to evaluate).

### Treating open weights as "any use allowed" and local as "automatically private"
**What happens:** a model is used in a paid product against its licence, or files are downloaded from an unofficial copy. **Why:** each model has its own licence, and local software can still download or send data. **Fix:** read the licence and model card first, download from official sources, and check the tool's settings for network features.

### Letting a missing server crash your program
**What happens:** your script stops with a long `ConnectionRefusedError` or `URLError` traceback when the local server is not running. **Why:** the network call raised an exception and nothing caught it. **Fix:** catch the connection error in one place, return a clear message that says how to start the server, and test this path with a fake transport.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A model has 13 billion parameters, stored at 4 bits per weight. What does this code print (the weights in GB)?

```python
params_billion = 13
bits_per_weight = 4
print(params_billion * bits_per_weight / 8)
```

<details><summary>Show answer</summary>

**Answer:** `6.5`

13 billion weights x 4 bits = 52 billion bits; divided by 8 that is 6.5 billion bytes, which is 6.5 GB. That is only the weights: the KV cache, the runtime and the rest of the computer need memory too, so a 13-billion-parameter model at 4 bits does not fit comfortably on an 8 GB laptop.

</details>

**Question 2.** A model's weights fit in memory with 1 GB to spare. When you paste a long document, it runs out of memory. What is the most likely reason?

- **A.** The weights become bigger when the input is longer
- **B.** Quantisation switches itself off for long inputs
- **C.** The KV cache grows with the number of tokens in the input and reply, and needs extra memory
- **D.** The model downloads extra weights for long documents

<details><summary>Show answer</summary>

**Answer:** C. The KV cache grows with the number of tokens in the input and reply, and needs extra memory

While it generates text, the model keeps keys and values for every token so far (the KV cache). Its size grows with the context length, so a long document can need several extra gigabytes. The weights themselves stay the same size, quantisation does not switch off, and nothing is downloaded during a run. Fixes: a shorter input, a smaller context setting, or a smaller model.

</details>

**Question 3.** What is GGUF?

- **A.** A file format that stores a model's weights (often quantised) together with metadata, used by llama.cpp and tools built on it
- **B.** A licence that allows any use of open models
- **C.** A brand of graphics card for running models
- **D.** A hosted API for calling models in the cloud

<details><summary>Show answer</summary>

**Answer:** A. A file format that stores a model's weights (often quantised) together with metadata, used by llama.cpp and tools built on it

GGUF is a single-file format for model weights plus information such as the tokenizer and settings, designed for llama.cpp and used by tools such as Ollama. A GGUF file can hold weights at different precisions, for example 16-bit or 4-bit. It is not a licence: each model keeps its own licence, which you must still read. It is not hardware and not a cloud service.

</details>

**Question 4.** True or false: if a model's weights can be downloaded for free (open weights), you may use it for any purpose.

<details><summary>Show answer</summary>

**Answer:** False

Open weights only means that the weights are available. Each model has its own licence, which may forbid some uses (for example certain commercial or high-risk uses), require attribution, or add other conditions. Read the licence and the model card before you use a model, especially for anything you share or sell.

</details>

**Question 5.** Your program calls a local model server, but the server is not running. What should the client code do?

- **A.** Retry forever until the server starts
- **B.** Catch the connection error and return a clear message that says how to start the server
- **C.** Crash with a long traceback, so the user sees the details
- **D.** Return an empty string, so the program can continue

<details><summary>Show answer</summary>

**Answer:** B. Catch the connection error and return a clear message that says how to start the server

A clear fallback message tells the user what went wrong and what to do (start the app or the server), and the rest of the program keeps working. Retrying forever hangs the program; a traceback confuses non-programmers; an empty string hides the problem and looks like a real (empty) answer.

</details>

## Go deeper
- [Download Ollama](https://ollama.com/download) -- Ollama; free to access, no account needed to download (the site also offers sign-in and cloud features, which this lesson does not use). The Ollama software is open source (MIT licence), but the website's own content has no open licence, so we only link to it. Installers for Windows, macOS and Linux. The page changes often: follow the instructions shown there.
- [Ollama model library](https://ollama.com/library) -- Ollama; free to browse, no account needed; website content not openly licensed (link only). A searchable list of models you can pull, with their sizes. Each model has its own licence: open the model's page and read it before you download.
- [GGUF (Hugging Face Hub documentation)](https://huggingface.co/docs/hub/gguf) -- Hugging Face; free to read, no account needed; Apache-2.0 licence (per its source repository). Explains the GGUF format and its quantisation types, and links to llama.cpp and other local tools that read GGUF files.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
