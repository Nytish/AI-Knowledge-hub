# Curriculum inventory and count reconciliation (Milestone 0, deliverable C)

Source: `docs/inputs/BUILD_PLAN.md`, "Syllabus coverage map" (the plan has **no lesson-level table**; it gives, per module, topics and an approximate lesson count). Machine-readable form: `curriculum-proposal.yaml`. Everything below is PROPOSED, pending owner approval.

## 1. Module inventory (every row of the plan's table)

| Module | Title | Origin | Plan lesson count | Proposed lessons | Plan project |
|---|---|---|---|---|---|
| M00 | Foundations | plan-new | 5 | 5 | - |
| M01 | Python fundamentals | benchmark | 8 | 8 | Expense tracker CLI |
| M02 | NumPy and Pandas | benchmark | 6 | 6 | Clean a real public dataset (e.g. data.gov.in) |
| M03 | Statistics, visualisation and ML workflow | benchmark | 7 | 7 | Exploratory analysis report |
| M04 | Supervised learning | benchmark | 7 | 7 | House-price or loan-default model |
| M05 | Advanced ML and unsupervised learning | benchmark | 6 | 6 | Customer segmentation |
| M05B | Neural networks bridge | plan-new | 4 | 4 | Digit classifier |
| M06 | Generative AI | benchmark | 7 | 7 | RAG chatbot over a free textbook |
| M07 | Capstone | benchmark | 4 | 4 | End-to-end project with public demo |
| CX | Career extras | plan-new | 4 | 4 | - |

## 2. Count reconciliation

| Item | Plan states | Plan table actually sums to | Result |
|---|---|---|---|
| Lessons | "about 58" | 5+8+6+7+7+6+4+7+4+4 = **58** | **Consistent.** The "approximate" counts add up exactly. |
| Benchmark modules with a proposed counterpart (unverified) | 7 | Rows 1-7 carry benchmark outcomes = 7 | Consistent. |
| Additions | 3 (foundations, NN bridge, job-ready skills) | M00, M05B, Career extras = 3 | Consistent. |
| **Projects** | **"5 projects"** | **8 module projects** (M01, M02, M03, M04, M05, M05B, M06, M07); M00 and Career extras have none | **MISMATCH (8 vs 5).** |

The proposed lesson allocation (section 3) was checked by script: 10 modules, 58 unique lesson IDs, every module matches its planned count, every lesson maps to at least one outcome.

### Project mismatch: options (owner decision Q1)

**Decided 2026-11-19:** Option A, 8 projects, split into 3 guided module projects and 5 portfolio projects (D-004, D-015). The 5 portfolio projects match the plan's narrative count.

| Option | Description | Effect |
|---|---|---|
| **A (recommended)** | Treat the table as authoritative: 8 projects (7 module mini-projects + the capstone). Correct the "5" in the narrative to 8 in our own docs (the original plan file stays untouched). | Each project is more authoring and review time beyond the 58 lessons, so the schedule must budget it (see `07-milestone-plan.md`). Strongest "learn by doing" fit. |
| B | Keep 5 portfolio-grade projects (suggested set: M04, M05, M05B, M06, M07) and downgrade the other three to guided end-of-module notebooks. | Lighter load. Needs the owner to say which 5. |
| C | Keep 5 as the v1 target and ship the rest as optional later. | Contradicts the table; weaker practice for Python/Pandas modules where projects are the main skill-builders. |

## 3. Proposed lesson allocation (58 lessons)

The plan fixes topics and counts, not titles. This allocation groups the plan's listed topics to hit the plan's counts. Titles are placeholders until lesson briefs.

| Lesson | Title | Outcomes covered |
|---|---|---|
| M00-L01 | How programs run and setting up Colab | OUT-M00-01 |
| M00-L02 | Algebra and functions | OUT-M00-02 |
| M00-L03 | Vectors and matrices | OUT-M00-03 |
| M00-L04 | Probability | OUT-M00-04 |
| M00-L05 | Slopes and derivatives (intuition only) | OUT-M00-05 |
| M01-L01 | Variables and data types (PILOT) | OUT-M01-01 |
| M01-L02 | Strings | OUT-M01-01 |
| M01-L03 | Lists and tuples | OUT-M01-02 |
| M01-L04 | Dictionaries and sets | OUT-M01-02 |
| M01-L05 | Conditionals and loops | OUT-M01-03 |
| M01-L06 | Functions | OUT-M01-04 |
| M01-L07 | Files, errors and exceptions | OUT-M01-05, OUT-M01-06 |
| M01-L08 | Modules and reading others' code | OUT-M01-07, OUT-M01-08 |
| M02-L01 | NumPy arrays and vectorization | OUT-M02-01 |
| M02-L02 | Importing and inspecting DataFrames | OUT-M02-02 |
| M02-L03 | Cleaning missing values | OUT-M02-03 |
| M02-L04 | Filtering and grouping | OUT-M02-04 |
| M02-L05 | Merging and joining | OUT-M02-04 |
| M02-L06 | SQL basics with SQLite | OUT-M02-05 |
| M03-L01 | Descriptive statistics | OUT-M03-01 |
| M03-L02 | Plotting with Matplotlib | OUT-M03-02 |
| M03-L03 | Statistical plots with Seaborn | OUT-M03-02 |
| M03-L04 | Scaling and feature engineering | OUT-M03-03 |
| M03-L05 | Train/validation/test splits and data leakage | OUT-M03-05, OUT-M03-06 |
| M03-L06 | ML pipelines with scikit-learn | OUT-M03-04, OUT-M03-07 |
| M03-L07 | Storytelling with charts | OUT-M03-08 |
| M04-L01 | Linear regression | OUT-M04-01 |
| M04-L02 | Multiple regression, MSE and R-squared | OUT-M04-01, OUT-M04-02 |
| M04-L03 | Gradient descent from scratch | OUT-M04-05 |
| M04-L04 | Logistic regression | OUT-M04-03 |
| M04-L05 | Decision trees | OUT-M04-03 |
| M04-L06 | KNN and SVM | OUT-M04-06 |
| M04-L07 | Classification metrics: confusion matrix, precision, recall, F1 | OUT-M04-04 |
| M05-L01 | Bias-variance and cross-validation | OUT-M05-01 |
| M05-L02 | Random forests | OUT-M05-02 |
| M05-L03 | Gradient boosting, XGBoost and LightGBM | OUT-M05-02, OUT-M05-05 |
| M05-L04 | Hyperparameter tuning and class imbalance | OUT-M05-03, OUT-M05-07 |
| M05-L05 | K-means clustering | OUT-M05-04 |
| M05-L06 | PCA | OUT-M05-06 |
| M05B-L01 | From perceptron to MLP | OUT-M05B-01 |
| M05B-L02 | Training a network in PyTorch | OUT-M05B-02 |
| M05B-L03 | Embeddings | OUT-M05B-03 |
| M05B-L04 | Transformer intuition | OUT-M05B-04 |
| M06-L01 | Foundation models (GPT, Gemini, Llama) | OUT-M06-01 |
| M06-L02 | Prompting: chain-of-thought and few-shot | OUT-M06-02 |
| M06-L03 | Embeddings and vector databases | OUT-M06-05 |
| M06-L04 | Retrieval-augmented generation (RAG) | OUT-M06-03 |
| M06-L05 | Agents: planning and tools | OUT-M06-04 |
| M06-L06 | LLM evaluation, cost/latency, safety and responsible AI | OUT-M06-06, OUT-M06-07 |
| M06-L07 | Running open models locally | OUT-M06-08 |
| M07-L01 | Scoping, data sourcing and preparation | OUT-M07-01 |
| M07-L02 | Model selection and evaluation | OUT-M07-02, OUT-M07-03 |
| M07-L03 | Documentation, GitHub portfolio and presenting results | OUT-M07-03, OUT-M07-05, OUT-M07-06 |
| M07-L04 | Deploying a demo on Hugging Face Spaces | OUT-M07-04 |
| CX-L01 | Git and GitHub | OUT-CX-01 |
| CX-L02 | Writing a README | OUT-CX-02 |
| CX-L03 | Interview preparation | OUT-CX-03 |
| CX-L04 | Contributing to open source | OUT-CX-04 |

Note: the plan's M07 project includes a *public* demo; under Q3 the public demo is recommended, not required.

## 4. Sequencing and prerequisite findings

1. **Git is needed before it is taught.** CX-L01 (Git and GitHub) sits in "Career extras" (last), but M07-L03/L04 (GitHub portfolio, Hugging Face deploy) and any learner contribution need Git. *Proposal:* keep CX as a module for navigation but mark CX-L01/L02 as prerequisites of M07 (and recommend them from M01 on). Prerequisite edges, not physical order, solve this.
2. **Pilot lesson depends on Colab setup.** M01-L01 is the pilot, but "setting up Colab" is M00-L01. *Proposal:* the pilot brief includes a self-contained 5-minute "Open in Colab" primer, or M00-L01 is authored first. Decision for Milestone 2 brief.
3. **Embeddings appear twice** (M05B-L03 and M06-L03). *Proposal:* M05B-L03 teaches the concept (vectors with meaning); M06-L03 builds on it (vector databases, similarity search) and lists M05B-L03 as prerequisite.
4. **Maths in M00 vs where it is used.** Derivatives (M00-L05) are needed by M04-L03 (gradient descent) and M05B-L02. Probability (M00-L04) is needed by M03-L01 and M04-L04. Record these as explicit prerequisite edges in the manifest.
5. **M03-L05 covers three topics** (split, validation, data leakage) in one 45-90 minute lesson and **M06-L06 covers four topics** (evaluation, cost/latency, safety, responsible AI). These are the likeliest lessons to exceed 90 minutes; flag for brief-stage splitting (which would change the 58 count; owner approval required).
6. **Module 6 depends on volatile services** (free API tiers). Stable concepts (M06-L01..L05) must be separated from "current tools" pages, with the review cycle the plan sets (every 6 months) and a local open-model path.
7. **Capstone is a module of 4 lessons plus a project**, not 4 lessons of project work. Plan the capstone as a guided project with the same review gates.

## 5. What is deliberately NOT done here

No lesson briefs, titles-as-final, notebooks, or Markdown lessons exist. The manifest used by tooling is built in Milestone 1 from this proposal after approval.
