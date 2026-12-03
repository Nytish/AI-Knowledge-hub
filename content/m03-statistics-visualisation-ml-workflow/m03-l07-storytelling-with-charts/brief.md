---
lesson_id: M03-L07
title: Storytelling with charts
module: M03
brief_status: approved
outcomes: [OUT-M03-08]
objectives:
  - "You will be able to state the single message a chart must deliver and choose a chart type and sort order that make that message easy to see."
  - "You will be able to improve a cluttered chart by removing non-data ink, writing a takeaway title, labelling lines directly, highlighting one series in an accessible colour against grey, and adding one annotation."
  - "You will be able to write alt text for a chart that states the chart type, the variables and the key finding with numbers, and spot misleading choices such as a truncated bar-chart axis."
prerequisites: [M03-L03]
recommended: []
duration_minutes: 70
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "Share of electricity from solar and wind in five countries over ten years: one country's rapid growth is the story, the others are context."
  alternatives:
    - region: india
      description: "Monthly punctuality of a regional railway zone before and after a timetable change, told as 'on-time share rose after March' with one annotation."
    - region: global
      description: "A bar chart of average delivery times per city with a y-axis starting at 30 minutes, which makes a 2-minute difference look huge."
datasets:
  - name: "Synthetic renewable electricity shares (5 invented countries x 10 years)"
    source: "Generated in the notebook with np.random.default_rng(99): logistic growth curves with different speeds plus noise; countries are named Country A-E so no real-world claim is implied"
    license_status: synthetic-original
  - name: "Synthetic railway punctuality (24 months)"
    source: "Generated in the notebook with np.random.default_rng(98): on-time share with a step increase after month 12; invented zone; not real railway data"
    license_status: synthetic-original
resources_to_verify: [RES-MATPLOTLIB-ANNOTATIONS, RES-MATPLOTLIB-COLORMAPS, RES-SEABORN-PALETTES]
misconceptions:
  - "Thinking a chart's title should name the variables ('Solar share by year'); a story chart's title states the finding ('Country C tripled its solar share in five years')."
  - "Using a different bright colour for every series; when everything is highlighted nothing is, so use grey for context and one accessible accent colour."
  - "Starting a bar chart's value axis above zero to 'show the difference'; bar length must be proportional to value."
  - "Writing alt text such as 'a line chart'; useful alt text gives the type, the variables and the key finding with numbers."
  - "Believing more decoration (3-D, shadows, gridlines, legends far from the lines) makes a chart more professional; it makes it slower to read."
exercise_plan:
  warm-up: "Given four candidate titles for the renewable-share chart, set best_title to the one that states the finding, and set chart_type for 'compare ten cities' average delivery times' from a list of options. Check: best_title and chart_type equal the reference answers. (Objective 1)"
  practice: "Write story_chart(df, focus) that returns (fig, ax): the focus country's line in the accent colour given in the lesson and the other four in grey, a takeaway title containing the focus country's name, no legend (direct text labels at line ends instead), top and right spines hidden, and one ax.annotate call. Check: exactly one line has the accent colour and four are grey, ax.get_legend() is None, len(ax.texts) >= 5, the focus name is in ax.get_title(), and ax.spines['top'].get_visible() is False. (Objective 2)"
  challenge: "A starter bar chart of delivery times per city starts its y-axis at 30. Fix the axis so bars start at 0, and write alt_text that names the chart type, the variable, the slowest city and its value rounded to whole minutes. Check: ax.get_ylim()[0] == 0, and alt_text contains 'bar', the slowest city name and its rounded value computed from the data. (Objective 3)"
quiz_focus:
  - "Which title tells a story: 'Rainfall 2015-2024' or 'Rainfall fell for five years in a row'? (single-choice) -- objective 1"
  - "Best way to make one series stand out for all readers, including those with colour-vision deficiency? (single-choice; grey plus one accent plus direct label) -- objective 2"
  - "A bar chart's axis starts at 95 percent. What is the risk? (spot-the-problem) -- objective 3"
  - "Which alt text is most useful? (single-choice among four; type, variables, finding with numbers) -- objective 3"
  - "Predict the output of len(ax.texts) after two ax.text calls and one ax.annotate call on a new Axes (predict-output, executed by the validator) -- objective 2"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas, matplotlib, seaborn]
  colab_primer: false
  estimated_runtime_seconds: 25
accessibility:
  - "Every before/after chart pair has alt text written by the method the lesson teaches (type, variables, finding with numbers), and the alt text is shown in the page next to the image."
  - "Highlight colour is chosen from a colour-blind-safe palette (Okabe-Ito or seaborn 'colorblind') and always combined with a direct text label and a thicker line, so colour is never the only signal."
  - "Text in figures is at least 10 pt; figures are PNG under 80 KB each."
  - "Readable on a phone; editing charts is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M03-L07 Storytelling with charts

## Summary
After this lesson a learner can turn a correct but cluttered chart into one that delivers a single clear message honestly and accessibly, and describe it in alt text. It follows Seaborn (M03-L03) because it builds on Matplotlib and Seaborn skills, and it is used in every module project write-up.

## Learner profile and prerequisites
- Arrives knowing Figure/Axes, labels and accessible palettes (M03-L02) and Seaborn statistical plots on tidy data (M03-L03).
- Must not assume: design training, dashboard tools, or presentation software.
- Statistics needed are only means and medians from M03-L01, which M03-L03 already requires.

## Learning objectives
1. State a chart's message and choose type and order. Evidence: warm-up; quiz q1.
2. Declutter, highlight, label directly and annotate. Evidence: practice; quiz q2, q5.
3. Write useful alt text and avoid misleading axes. Evidence: challenge; quiz q3, q4.

## Context examples
- **Primary (global):** renewable electricity shares for five invented countries (A-E), so no real-world claim is made.
- **Alternative (India):** railway-zone punctuality before and after a timetable change; synthetic.
- **Alternative (global):** delivery times per city with a truncated axis (challenge).

## Teaching sequence
1. **Hook (5 min):** the same data as a default "spaghetti" chart and as a story chart; which one can you explain in one sentence?
2. **Message first (10 min):** write the one-sentence finding before plotting; choose chart type and sort order.
3. **Worked makeover (20 min):** remove legend and extra spines, grey context lines, one accessible accent colour, direct labels, takeaway title, one `ax.annotate`.
4. **Honesty and access (10 min):** zero-based bars, consistent scales, alt-text formula (type + variables + finding with numbers).
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. Each has a before/after example in the lesson.

## Exercise plan
- **Warm-up (obj. 1):** pick the finding-style title and the right chart type; check answers.
- **Practice (obj. 2):** a story-chart function; check colours, legend, text labels, title and spines through the Axes object.
- **Challenge (obj. 3):** fix a truncated axis and write alt text; check the y-limit and the alt-text contents.
Checks inspect Matplotlib objects and strings, never images.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1), objective 2 (q2, q5), objective 3 (q3, q4). q5 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas`, `matplotlib`, `seaborn` (all preinstalled in Colab); no downloads.
- First code cell builds both datasets (generators in `datasets`) and defines `ACCENT` (one Okabe-Ito colour) and `GREY`.
- Cells: setup, before chart, message first, makeover step by step, honesty and alt text, three exercise pairs, quiz, summary. Runtime under 25 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-MATPLOTLIB-ANNOTATIONS -- Matplotlib: Annotations (proposed) | public documentation | Matplotlib License expected | link |
| RES-MATPLOTLIB-COLORMAPS -- Matplotlib: Choosing Colormaps (proposed) | public documentation | Matplotlib License expected | link |
| RES-SEABORN-PALETTES -- seaborn: Choosing color palettes (proposed) | public documentation | BSD-3-Clause expected | link |

Datasets are synthetic and generated in the notebook. All resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. The lesson is itself a model of accessible charts: it shows at most three before/after pairs.

## Risks and open questions
1. No resource is specifically about data storytelling: well-known books on the topic are not openly licensed, and none is proposed. A free, verifiable storytelling resource (e.g. from Our World in Data's guidance pages) could be researched as a fourth option.
2. Invented country names (A-E) avoid implying real energy statistics; real OWID data (CC BY 4.0, RES-OWID-CO2-DATA) would need a download, which D-050 forbids at run time.
3. "Takeaway title" style is a convention; the lesson presents it as a recommendation, not a rule.

## Owner approval
Pending.
