---
lesson_id: M03-L03
title: Statistical plots with Seaborn
module: M03
brief_status: approved
outcomes: [OUT-M03-02]
objectives:
  - "You will be able to reshape a wide table into long (tidy) format with pd.melt so that each row is one observation, ready for Seaborn."
  - "You will be able to draw distribution and comparison plots (histplot, kdeplot, boxplot, violinplot) and relationship plots (scatterplot with hue) from a DataFrame using x, y and hue."
  - "You will be able to read a box plot and a histogram correctly (median, quartiles, whiskers, outliers, shape) and state one comparison between groups in words, using a colour-blind-safe palette."
prerequisites: [M03-L02]
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: "Wheat yields (tonnes per hectare) from farm plots in four regions, with irrigation type (canal, well, rain-fed): compare distributions by region and by irrigation."
  alternatives:
    - region: global
      description: "Commute times by transport mode (bus, bicycle, car, walking) in one city: which mode is most predictable?"
    - region: global
      description: "Exam scores of students in three schools stored in a wide table (one column per school) that must be melted before plotting."
datasets:
  - name: "Synthetic farm-plot yields (400 plots)"
    source: "Generated in the notebook with np.random.default_rng(40): normal yields with region and irrigation effects; invented regions; not real agricultural statistics"
    license_status: synthetic-original
  - name: "Synthetic commute times (300 trips) and wide exam-score table (3 schools x 40 students)"
    source: "Generated in the notebook with np.random.default_rng(41) and np.random.default_rng(42); invented values"
    license_status: synthetic-original
resources_to_verify: [RES-SEABORN-DISTRIBUTIONS, RES-SEABORN-CATEGORICAL, RES-SEABORN-PALETTES]
misconceptions:
  - "Passing a wide table (one column per group) and expecting hue to work; Seaborn's x/y/hue interface expects long format, one row per observation."
  - "Reading the line inside a box as the mean; it is the median, and the box spans the middle 50 percent (Q1 to Q3)."
  - "Treating a smooth KDE curve as more 'true' than the data; the bandwidth choice can invent bumps or hide them, especially with few points."
  - "Thinking Seaborn replaces Matplotlib; it returns Matplotlib Axes, so titles and labels are still set with ax.set_title and ax.set_xlabel."
  - "Assuming sns.load_dataset works offline; it downloads data from the internet, so this course builds its own data instead."
exercise_plan:
  warm-up: "Melt the wide exam-score table into long format with columns school and score. Check: list(long_scores.columns) == ['school', 'score'], long_scores.shape == (120, 2), and set(long_scores['school']) equals the three school names. (Objective 1)"
  practice: "Draw a box plot of yield by region with hue = irrigation, using palette='colorblind', and set a title and a y-label with units. Check: the returned object is a Matplotlib Axes, 't/ha' in ax.get_ylabel(), ax.get_title() != '', and the legend lists the three irrigation types. (Objective 2)"
  challenge: "From the commute data compute, per mode, the median and IQR, then set most_predictable = the mode with the smallest IQR and finding = one sentence comparing it with the least predictable mode; also draw a histplot of commute time with hue = mode and element='step'. Check: most_predictable equals the reference mode, both mode names appear in finding, and the Axes has one legend entry per mode. (Objective 3)"
quiz_focus:
  - "Which table shape does sns.boxplot(data=df, x='region', y='yield') need? (single-choice; long versus wide) -- objective 1"
  - "In a box plot, what does the line inside the box show? (single-choice; median, not mean) -- objective 3"
  - "A KDE of 8 points shows two bumps. Which conclusion is safe? (single-choice; bandwidth and sample size) -- objective 3"
  - "Predict the output of the shape of pd.melt applied to a 4-row, 3-column wide table (predict-output, executed by the validator) -- objective 1"
  - "Which call colours groups with a colour-blind-safe palette? (single-choice; hue + palette='colorblind') -- objective 2"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas, matplotlib, seaborn]
  colab_primer: false
  estimated_runtime_seconds: 30
accessibility:
  - "Every plot has alt text in the lesson and a printed summary table (per-group median, Q1, Q3, n) beside it, so the comparison can be made without seeing the image."
  - "All plots use Seaborn's 'colorblind' palette; groups are also separated by position (x axis) or by line/step style, never by colour alone."
  - "The annotated box-plot anatomy diagram (median, quartiles, whiskers, outliers) has a full text description."
  - "Figures are PNG under 80 KB each; readable on a phone, plotting easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M03-L03 Statistical plots with Seaborn

## Summary
After this lesson a learner can reshape data into tidy long format and use Seaborn to compare distributions across groups, then read those plots correctly. It follows Matplotlib (M03-L02) because Seaborn draws on Matplotlib Axes, and it leads to storytelling (M03-L07).

## Learner profile and prerequisites
- Arrives knowing Figure/Axes, labels, legends and an accessible palette (M03-L02), and median, quartiles and IQR (M03-L01).
- Must not assume: statistical modelling, KDE mathematics, or knowledge of `sns.load_dataset` (avoided because it downloads data).

## Learning objectives
1. Reshape wide to long with `pd.melt`. Evidence: warm-up; quiz q1, q4.
2. Draw distribution, comparison and relationship plots with x/y/hue. Evidence: practice; quiz q5.
3. Read box plots and histograms and state a comparison in words. Evidence: challenge; quiz q2, q3.

## Context examples
- **Primary (India):** wheat yields by region and irrigation type (worked example, practice); synthetic.
- **Alternative (global):** commute times by transport mode (challenge).
- **Alternative (global):** a wide exam-score table that must be melted (warm-up).

## Teaching sequence
1. **Hook (5 min):** two groups with the same mean but very different spreads; the mean alone hides it.
2. **Tidy data (10 min):** wide versus long, `pd.melt`, one row per observation.
3. **Worked examples (25 min):** `histplot` (bins, `hue`, `element='step'`), `kdeplot` (bandwidth warning), `boxplot` anatomy, `violinplot`, `scatterplot` with `hue`; setting labels through the returned Axes.
4. **Reading plots (10 min):** box-plot anatomy diagram; writing one comparison sentence with numbers from a printed summary table.
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. The "Common mistakes" section covers wide data with hue, median versus mean in boxes, KDE over-reading, Seaborn versus Matplotlib roles, and `load_dataset` downloads.

## Exercise plan
- **Warm-up (obj. 1):** melt; check columns, shape and group names.
- **Practice (obj. 2):** grouped box plot with safe palette and labels; check Axes, label unit, title and legend entries.
- **Challenge (obj. 3):** compute medians/IQRs, pick the most predictable mode, write a finding, draw a step histogram; check answer, sentence and legend.
Checks inspect values and Matplotlib objects, not images.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1, q4), objective 2 (q5), objective 3 (q2, q3). q4 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas`, `matplotlib`, `seaborn` (all preinstalled in Colab); no `sns.load_dataset`, no downloads.
- First code cell builds the datasets (generators in `datasets`) and calls `sns.set_theme(palette='colorblind')`.
- Cells: setup, tidy data, worked plots, reading plots, three exercise pairs, quiz, summary. Runtime under 30 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-SEABORN-DISTRIBUTIONS -- seaborn tutorial: Visualizing distributions of data (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-SEABORN-CATEGORICAL -- seaborn tutorial: Visualizing categorical data (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-SEABORN-PALETTES -- seaborn tutorial: Choosing color palettes (proposed) | public documentation | BSD-3-Clause expected | link |

Datasets are synthetic. The linked tutorials use `sns.load_dataset` (downloads); the lesson says so. All resources need verification.

## Accessibility and low-bandwidth
See the front matter. At most six figures; each comparison is also printed as a numeric table.

## Risks and open questions
1. Seaborn 0.13 changed some defaults (e.g. `hue` handling in categorical plots); the notebook passes `hue` and `palette` explicitly. Colab's version must be checked.
2. The catalogue entry RES-SEABORN-TUTORIAL (overview page) is not listed, to keep to three resources with specific pages; confirm.
3. Violin plots may confuse beginners; they could become optional.

## Owner approval
Pending.
