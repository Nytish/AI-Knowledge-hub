---
lesson_id: M03-L02
title: Plotting with Matplotlib
module: M03
brief_status: approved
outcomes: [OUT-M03-02]
objectives:
  - "You will be able to create a Figure and Axes with plt.subplots and draw line, bar, scatter and histogram plots with the Axes methods."
  - "You will be able to make a plot readable and accessible: title, axis labels with units, legend, a colour-blind-safe palette with line styles or markers, and a written text description."
  - "You will be able to choose a suitable chart type for a question (trend, comparison, relationship, distribution) and arrange two related plots side by side in one figure."
prerequisites: [M03-L01]
recommended: []
duration_minutes: 80
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "Monthly average temperature and rainfall for two cities with different climates (for example a tropical and a temperate city): a line chart for the trend, bars for rainfall."
  alternatives:
    - region: india
      description: "Daily passenger counts at a metro station across a month: a line for the trend and a histogram for the distribution of daily counts, with weekdays and weekends compared."
    - region: global
      description: "Delivery distance versus delivery time as a scatter plot, reusing the delivery data idea from M03-L01."
datasets:
  - name: "Synthetic monthly climate for two cities"
    source: "Generated in the notebook with np.random.default_rng(13): sine-shaped temperature cycles with different means and amplitudes plus noise, gamma rainfall; illustrative, not real climate records"
    license_status: synthetic-original
  - name: "Synthetic metro passenger counts (30 days)"
    source: "Generated in the notebook with np.random.default_rng(30): Poisson counts with a lower weekend mean; invented station"
    license_status: synthetic-original
resources_to_verify: [RES-MATPLOTLIB-QUICK-START, RES-MATPLOTLIB-DOCS, RES-MATPLOTLIB-COLORMAPS]
misconceptions:
  - "Mixing plt.plot (pyplot state) and ax.plot (explicit Axes) and then wondering which subplot was changed; the lesson uses fig, ax = plt.subplots() throughout."
  - "Thinking a chart is finished when it appears; without a title, units and a legend the reader cannot interpret it."
  - "Using a line chart for unordered categories (cities, products); lines imply order or time, bars compare categories."
  - "Relying on red versus green to separate series; many readers have a colour-vision deficiency (prevalence figure to be sourced before drafting), so use a colour-blind-safe palette plus line style or markers."
  - "Expecting the same histogram regardless of bins; the number of bins changes the shape you see."
exercise_plan:
  warm-up: "Draw the two cities' monthly temperatures as two lines on one Axes, with a title, 'Month' x-label, 'Temperature (°C)' y-label and a legend. Check: len(ax.get_lines()) == 2, ax.get_title() != '', '°C' in ax.get_ylabel(), ax.get_legend() is not None. (Objectives 1 and 2)"
  practice: "Make a bar chart of total rainfall per city and a histogram of metro daily counts with 10 bins, side by side via plt.subplots(1, 2). Check: len(fig.axes) == 2, the bar Axes has 2 bar patches with heights equal to the reference totals, and the histogram Axes has 10 patches. (Objectives 1 and 3)"
  challenge: "Write plot_weekday_weekend(counts, dates) returning (fig, ax) with weekday and weekend counts as two distinguishable series using the colour-blind-safe palette given in the lesson and different markers, plus alt_text, a one-sentence description that includes both group means rounded to whole passengers. Check: two series with different markers, colours taken from the given palette, and both means appear in alt_text. (Objectives 2 and 3)"
quiz_focus:
  - "Which call draws on the second of two side-by-side Axes? (single-choice; axes[1].plot versus plt.plot) -- objective 1"
  - "Which chart type for 'how did monthly sales change over a year'? (single-choice) -- objective 3"
  - "Which change makes two lines distinguishable without colour? (single-choice; line style or markers plus direct labels) -- objective 2"
  - "Predict the output of len(ax.patches) after ax.bar(['A', 'B', 'C'], [1, 2, 3]) (predict-output, executed by the validator) -- objective 1"
  - "What is missing from this chart: no y-axis unit and no legend for two lines? (spot-the-problem) -- objective 2"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas, matplotlib]
  colab_primer: false
  estimated_runtime_seconds: 25
accessibility:
  - "Every figure has alt text in the lesson and a printed one-sentence description in the notebook; key values are also printed as numbers."
  - "All plots use a colour-blind-safe palette (Okabe-Ito colours, listed by hex code in the lesson) and never rely on colour alone: series also differ by line style or marker and are labelled."
  - "Font sizes at least 10 pt in saved figures; figures are PNG under 80 KB each so the page stays light."
  - "Readable on a phone; plotting is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M03-L02 Plotting with Matplotlib

## Summary
After this lesson a learner can draw the four basic chart types with Matplotlib's Figure/Axes interface and make them readable and accessible. It follows descriptive statistics (M03-L01) because a plot shows the same centre and spread visually, and it is the base for Seaborn (M03-L03) and storytelling (M03-L07).

## Learner profile and prerequisites
- Arrives knowing pandas filtering and grouping (M02) and descriptive statistics (M03-L01); saw one given histogram in M03-L01.
- Must not assume: any plotting library, design training, or knowledge of colour-vision deficiency.

## Learning objectives
1. Create Figure/Axes and the four basic plot types. Evidence: warm-up, practice; quiz q1, q4.
2. Make plots readable and accessible (labels, units, legend, safe palette, text description). Evidence: warm-up, challenge; quiz q3, q5.
3. Choose a chart type and combine two plots. Evidence: practice, challenge; quiz q2.

## Context examples
- **Primary (global):** monthly temperature and rainfall in two cities with different climates.
- **Alternative (India):** daily metro passenger counts, weekdays versus weekends (practice, challenge); synthetic.
- **Alternative (global):** delivery distance versus time as a scatter plot (worked example of relationship).

## Teaching sequence
1. **Hook (5 min):** the same 12 numbers as a table and as a line chart; which shows the trend faster?
2. **Anatomy (10 min):** Figure, Axes, axis, title, legend; labelled diagram with text description; `fig, ax = plt.subplots()`.
3. **Worked examples (25 min):** `ax.plot`, `ax.bar`, `ax.scatter`, `ax.hist` (bins), each with labels and units; `plt.subplots(1, 2)`.
4. **Accessible by default (10 min):** Okabe-Ito palette, line styles and markers, direct labels, alt text written next to the code.
5. **Choosing a chart (5 min):** question-to-chart table (trend, comparison, relationship, distribution).
6. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. The colour-vision figures are stated as commonly cited approximations and linked to the Matplotlib colormaps page rather than presented as our own data.

## Exercise plan
- **Warm-up (obj. 1, 2):** two labelled lines; check line count, title, unit and legend through the Axes object.
- **Practice (obj. 1, 3):** bar plus histogram side by side; check Axes count, bar heights and bin count.
- **Challenge (obj. 2, 3):** a function returning an accessible two-series figure and alt text; check markers, palette and text.
Checks inspect Matplotlib objects (`ax.get_lines()`, `ax.patches`, `ax.get_ylabel()`), never images; figures are closed after each check.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1, q4), objective 2 (q3, q5), objective 3 (q2). q4 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas`, `matplotlib` (preinstalled in Colab); no downloads, no style files.
- First code cell builds the data (generators in `datasets`) and defines `OKABE_ITO`, a list of 8 hex colours.
- Cells: setup, anatomy, four worked plots, accessibility, chart choice, three exercise pairs, quiz, summary. Under `kb validate-notebooks --execute` the backend is non-interactive; runtime under 25 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-MATPLOTLIB-QUICK-START -- Matplotlib Quick start guide (proposed) | public documentation | Matplotlib License expected | link |
| RES-MATPLOTLIB-DOCS -- Matplotlib Pyplot tutorial (catalogue: licence-source-verified) | public documentation | custom:Matplotlib-License | link |
| RES-MATPLOTLIB-COLORMAPS -- Choosing Colormaps in Matplotlib (proposed) | public documentation | Matplotlib License expected | link |

Datasets are synthetic and generated in the notebook. All resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. The page shows at most six small PNG figures; each is described in text so the lesson is complete without images.

## Risks and open questions
1. The colour-vision prevalence figures (about 1 in 12 men, 1 in 200 women) are widely cited but must be sourced or softened to "many people" before drafting; unverified here.
2. The Okabe-Ito palette is a published colour set; listing its hex codes is factual, but the original source should be cited once verified.
3. pandas `.plot()` is mentioned only as a shortcut built on Matplotlib; confirm.

## Owner approval
Pending.
