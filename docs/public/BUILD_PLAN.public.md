<!-- SANITISED PUBLIC VERSION (decisions D-008, D-013, D-017). Derived from the private original plan, which is kept
     unchanged and untracked. Changes: owner handle, employment-related and exam-related details removed; the named
     benchmark institution, its link and price replaced by neutral wording. Curriculum, lesson standard, workflow,
     metrics and risks are otherwise unchanged. Dates are historical; see docs/phase0/07-milestone-plan.md. -->

# Free AI/ML Knowledge Base — Build Plan

Original plan dated Sep 28, 2026 · Project Owner

## Vision and principles

Build a free, open AI/ML curriculum that covers the topics of typical university AI/ML certificate programmes (used as a benchmark) and goes deeper, for learners starting from zero. Target: a motivated learner with only a phone or cheap laptop and internet can finish it and build a portfolio-grade capstone.

- **Free forever, no login wall.** Content under CC BY-SA 4.0, code under MIT.
- **Zero background assumed.** A Module 0 teaches the maths and computer basics that such courses take for granted.
- **Runs anywhere.** Every lesson opens in Google Colab in one click; nothing to install.
- **Learn by doing.** Every concept has runnable code, graded exercises and a small project.
- **Hybrid.** Text + notebooks first; short videos only where a concept is hard to grasp from text.
- **Sustainable pace.** Designed for 4 hrs/week of your time, with Claude doing first drafts and you doing review.

## Syllabus coverage map

All 7 benchmark modules are covered one-to-one; 3 additions (foundations, a neural-network bridge, and job-ready skills) are what make it excel. Total: about 58 lessons + 5 projects.

| Our module | Covers benchmark outcomes | Lessons (approx.) | Beyond the benchmark (to excel) | Hands-on project |
| --- | --- | --- | --- | --- |
| 0. Foundations (new) | — | 5 | How programs run, Colab setup, algebra & functions, vectors/matrices, probability, slopes & derivatives (intuition only) | — |
| 1. Python fundamentals | Data types, variables, strings; lists, dicts, tuples, sets; if/else, loops; functions | 8 | Files, errors & exceptions, modules, reading others' code | Expense tracker CLI |
| 2. NumPy & Pandas | Vectorization; DataFrame import/inspection; cleaning missing values; group, filter, merge | 6 | SQL basics with SQLite (most data jobs need it) | Clean a real public dataset (e.g. data.gov.in) |
| 3. Stats, viz, ML workflow | Descriptive stats; Matplotlib/Seaborn; scaling & feature engineering; ML pipelines; train/validation/test split | 7 | Data leakage, sklearn Pipelines, storytelling with charts | Exploratory analysis report |
| 4. Supervised learning | Linear & multiple regression; MSE, R²; logistic regression, decision trees; confusion matrix, precision, recall, F1 | 7 | Gradient descent from scratch, KNN, SVM (listed on the benchmark's overview page but not in its syllabus) | House-price or loan-default model |
| 5. Advanced ML & unsupervised | Bias-variance, cross-validation; random forests, gradient boosting; hyperparameter tuning; K-means | 6 | XGBoost/LightGBM, PCA, class imbalance | Customer segmentation |
| 5B. Neural networks bridge (new) | — (named in the benchmark's marketing, not its syllabus) | 4 | Perceptron → MLP, training in PyTorch, embeddings, transformer intuition | Digit classifier |
| 6. Generative AI | Foundation models (GPT, Gemini, Llama); CoT & few-shot prompting; RAG; agents with planning & tools; embeddings & vector DBs | 7 | LLM evaluation, cost/latency, safety & responsible AI, running open models locally | RAG chatbot over a free textbook |
| 7. Capstone | Scoping, data sourcing & prep; model selection; evaluation & documentation | 4 | Deploy on Hugging Face Spaces, GitHub portfolio, presenting results | End-to-end project, public demo |
| Career extras (new) | — | 4 | Git/GitHub, writing a README, interview prep, contributing to open source | — |

Out of scope for v1: Spark, Hadoop and Tableau (named in the benchmark's marketing but absent from its syllabus); candidates for v2.

## Lesson quality standard

Every lesson follows one fixed template, so quality stays even no matter who drafts it. A lesson is 45–90 minutes of learner time.

1. **Goals** — 3 "you will be able to" statements, mapped to the syllabus outcome it covers.
2. **Why it matters** — one real Indian context example (cricket stats, UPI transactions, crop prices, railway data).
3. **Intuition first** — plain-language explanation and a diagram before any formula.
4. **Worked example** — step-by-step code in an "Open in Colab" notebook.
5. **Exercises in 3 levels** — warm-up, practice, challenge; each with `assert`-based auto-checks so learners get instant feedback without a teacher.
6. **Common mistakes** — 3–5 errors beginners actually make, with fixes.
7. **5-question quiz** — self-check at the end.
8. **Go deeper** — 2–3 free resources (e.g. NPTEL, scikit-learn docs, StatQuest).
9. **Video (only where needed)** — a 5–10 minute screen recording for concepts flagged hard in beta testing.

Definition of done: notebook runs top to bottom in fresh Colab, you have reviewed it for accuracy, and one beta learner has completed it.

## Platform and tech stack

Everything runs on free tiers, so running costs stay at €0 (optional: \~€10/year for a custom domain).

| Need | Choice | Why |
| --- | --- | --- |
| Source of truth | One public GitHub repo (Markdown + .ipynb) | Versioned, open to contributors via pull requests |
| Website | Jupyter Book or MkDocs Material on GitHub Pages | Renders notebooks natively, search built in, free hosting |
| Running code | "Open in Colab" badge per notebook | No install; works on low-end laptops |
| Quality gate | GitHub Actions executes every notebook on each change | Broken code never reaches learners |
| Q&A / community | GitHub Discussions (embedded via Giscus) + a Discord or Telegram group | Peer help without you answering everything |
| Videos | YouTube playlist, linked from each lesson | Free, subtitles, low-bandwidth options |
| Module 6 LLM access | Free API tiers (e.g. Gemini, Groq) + small open models via Ollama or Colab | Learners never need a credit card — verify current free limits before writing Module 6 |
| Offline access | Downloadable PDF per module | For learners with patchy internet |

## Production workflow at 4 hrs/week

At 4 hrs/week the target is 1 finished lesson per week: Claude drafts, the Project Owner acts as the subject-matter reviewer and editor.

**Per-lesson pipeline**

1. **Brief (15 min)** — you fill a short lesson brief: syllabus outcome, prerequisites, the one example to use.
2. **Draft (Claude)** — Claude writes the lesson Markdown + notebook + exercises + quiz to the template. A reusable "lesson-writer" skill keeps style consistent.
3. **Run (automatic)** — GitHub Actions executes the notebook; failures go back to step 2.
4. **Review (2 hrs)** — you check technical correctness, simplify wording, and fix anything a beginner would stumble on. LLM drafts can be confidently wrong; this step is non-negotiable.
5. **Beta test (async)** — one volunteer learner completes it and logs where they got stuck.
6. **Publish (15 min)** — merge; site and PDF rebuild automatically.

**Weekly 4-hour split**

| Block | Time | What |
| --- | --- | --- |
| Plan | 30 min | Brief next lesson, triage beta feedback |
| Review | 2 hrs | Edit and verify this week's draft |
| Fix | 1 hr | Apply last week's beta-tester feedback |
| Community | 30 min | Answer top discussion questions, merge contributor PRs |

Videos come in a later phase so they don't eat into the weekly lesson budget.

## Timeline and milestones

Starting Oct 5, 2026, Foundations + Python go live in Feb 2027 and the full v1.0 in Jan 2028 (about 15 months at 4 hrs/week).

&#91;embedded content: build timeline · 6 phases, 2 launches\]

Each module is published the week it's finished, so learners benefit from month 4 onward. Raising to ~8 hrs/week, or adding 2–3 volunteer co-authors, brings v1.0 to roughly mid-2027. Short videos for the hardest topics follow in Jan–Apr 2028.

## Measuring quality and outcomes

"Excels" is judged by what learners can do, not page count. Run a beta cohort of 10–20 learners (from engineering colleges, NGOs, or your LinkedIn network) through each module as it ships.

| Metric | How measured | Target |
| --- | --- | --- |
| Lesson clarity | 1–5 rating + "where did you get stuck?" form at lesson end | Avg ≥ 4.2; any lesson < 3.5 gets rewritten |
| Learning gain | Same 10-question quiz before and after each module | +30 points average |
| Completion | Beta learners finishing each module | ≥ 60% (typical free MOOCs are far lower) |
| Portfolio output | Capstones with a public demo + README | Every finisher has one |
| Accuracy | Errors reported via GitHub issues, time to fix | Fixed within 2 weeks |

## Reach, branding cautions and risks

**Branding and legal (important).** A list of syllabus topics is not protected, but an institution's name and materials are. Give the project its own name and never imply affiliation or an equivalent certificate.

- Say "covers the topics of typical university AI/ML certificate programs", not a named institution's course.
- Write all content yourselves; don't copy any institution's slides, videos or brochure text.
- Issue only a self-branded "certificate of completion" tied to a public capstone, clearly not an institutional credential.

**Reach.** Partner with NGOs and college coding clubs for beta cohorts; post each finished module on LinkedIn and Reddit (r/developersIndia); list it on GitHub topics and awesome-lists; add Hindi translations later if demand shows up.

| Risk | Mitigation |
| --- | --- |
| Burnout at 4 hrs/week over 15 months | Ship per module; skip a week guilt-free; recruit co-authors after soft launch |
| LLM-drafted errors | Mandatory review + notebooks executed in CI + beta testers |
| Module 6 goes stale (GenAI changes fast) | Separate "stable concepts" from "current tools"; review tools pages every 6 months |
| Free API tiers change or disappear | Always provide a local open-model path (Ollama/Colab) |
| Learners drop out alone | Community channel, weekly study-group template, peer review of projects |

## Next 4 weeks

Setup runs Oct 5–25 and the first real lesson ships by Nov 1.

- [ ] Pick a project name + register GitHub org and repo; add licenses (CC BY-SA 4.0, MIT) — by Oct 11, 2026
- [ ] Scaffold the site (Jupyter Book or MkDocs), Colab badges, CI that runs notebooks — by Oct 11, 2026
- [ ] Write the lesson template, style guide and lesson-brief form; build the "lesson-writer" Claude skill — by Oct 18, 2026
- [ ] Produce one pilot lesson end-to-end (M1: variables and data types) to test the pipeline and time it — by Oct 25, 2026
- [ ] Recruit 5–10 beta learners and open a community channel — by Oct 25, 2026
- [ ] Ship M0 lesson 1 publicly — by Nov 1, 2026
