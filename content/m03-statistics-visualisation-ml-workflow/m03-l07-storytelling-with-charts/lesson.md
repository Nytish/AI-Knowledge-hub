---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M03-L07"
title: "Storytelling with charts"
module: "M03"
objectives:
  - "You will be able to state the single message a chart must deliver and choose a chart type and sort order that make that message easy to see."
  - "You will be able to improve a cluttered chart by removing non-data ink, writing a takeaway title, labelling lines directly, highlighting one series in an accessible colour against grey, and adding one annotation."
  - "You will be able to write alt text for a chart that states the chart type, the variables and the key finding with numbers, and spot misleading choices such as a truncated bar-chart axis."
duration_minutes: 70
difficulty: intermediate
prerequisites: ["M03-L03"]
outcomes: ["OUT-M03-08"]
context_example: {region: global, description: "Share of electricity from solar and wind in five countries over ten years: one country's rapid growth is the story, the others are context."}
resources: ["RES-MATPLOTLIB-ANNOTATIONS", "RES-MATPLOTLIB-COLORMAPS", "RES-SEABORN-PALETTES"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Storytelling with charts

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m03-statistics-visualisation-ml-workflow/m03-l07-storytelling-with-charts/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 70 minutes (less if you only read). Prerequisites: M03-L03 (statistical plots with Seaborn), which builds on M03-L02 (Matplotlib).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces, and every chart is also described in words, so the page is complete without the images. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs libraries (NumPy, pandas and matplotlib), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; NumPy, pandas and matplotlib are preinstalled), or download it and run it in Jupyter on your own computer (needs Python, NumPy, pandas and matplotlib). It runs on any CPU in a few seconds and downloads nothing. All data are invented, and the countries, zones and cities are made up, so no real-world claim is made.

Reading works on a phone. Editing charts is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to state the single message a chart must deliver and choose a chart type and sort order that make that message easy to see.
2. You will be able to improve a cluttered chart by removing non-data ink, writing a takeaway title, labelling lines directly, highlighting one series in an accessible colour against grey, and adding one annotation.
3. You will be able to write alt text for a chart that states the chart type, the variables and the key finding with numbers, and spot misleading choices such as a truncated bar-chart axis.

## Why it matters
A correct chart is not yet a useful chart. Imagine a report on the share of electricity that five countries get from solar and wind. The first draft shows five lines in five bright colours and a legend in a corner. Every number is right. A busy reader still has to match colours to names and hunt for the point. A second version shows one country in blue, the other four in grey, names written at the line ends and a title that says what happened. The reader gets the message in a few seconds.

Charts also reach people who do not see them the way you do: readers with colour-vision deficiency, readers using a screen reader, readers who only skim. Every project report you write in this course ends with charts, so this lesson gives you a short checklist to use each time.

## Intuition first
Think of a chart as a one-sentence argument with a picture. Before drawing, finish this sentence: **"The reader should see that ..."**. If you cannot finish it, the chart has no message yet. If you can, every choice follows from it:

- **Chart type and order.** Change over time: lines. Comparing categories: bars, **sorted by value** so the ranking is visible. Two measured values against each other: a scatter plot.
- **What to keep.** Keep the ink that shows data. Remove the rest (extra borders, heavy grid lines, 3-D, shadows, a legend far from the lines).
- **What to emphasise.** One series is the story; the others are context. Context goes in grey; the story gets one accent colour from a colour-blind-safe palette (the Okabe-Ito colours from M03-L02, or seaborn's `"colorblind"` palette). Add a thicker line and a direct text label so colour is never the only signal.
- **Words.** The title states the finding ("Country C rose from 1.5% to 34.4%"), not the variables ("Solar share by year"). One annotation points at the key moment.
- **Honesty.** A bar's length stands for its value, so the axis of a bar chart starts at 0.
- **Access.** Write alt text: chart type, variables, key finding with numbers.

For a real example of this style, the Our World in Data article ["Global electricity generation has tripled since 1985 -- most of this growth came from Asia"](https://ourworldindata.org/data-insights/global-electricity-generation-has-tripled-since-1985-most-of-this-growth-came-from-asia) has a headline that states the finding, one chart and four short paragraphs. That is an observation about this one page, not a rule from a style guide. Its charts and text are covered by a CC BY licence, but third-party material on that site can have other licences, so we only link to it.

Note that a takeaway title is a *convention*, not a law. Some audiences prefer neutral titles. This lesson recommends the takeaway style for charts that exist to make a point.

## Worked example
The notebook contains the same steps. The data are invented: `renew` has the share of electricity from solar and wind in five invented countries A to E for 2015 to 2024. The other tables (`rail`, `delivery`) appear in the exercises.

### Step 1 -- the default chart
```python
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for country, rows in renew.groupby("country"):
    ax.plot(rows["year"], rows["share_pct"], label=f"Country {country}")
ax.set_title("Share of electricity from solar and wind")
ax.set_xlabel("Year")
ax.set_ylabel("Share of electricity (%)")
ax.legend()
fig.tight_layout()
plt.show()
print("lines:", len(ax.get_lines()), "| legend:", ax.get_legend() is not None, "| texts on the Axes:", len(ax.texts))
```

```text
lines: 5 | legend: True | texts on the Axes: 0
```

![Line chart with five coloured lines for Countries A to E, years 2015 to 2024 on the x-axis and share of electricity in percent on the y-axis, with a legend box in the upper left. All lines rise; the green line (Country C) starts lowest and ends highest.](story-before.png)

**Alt text for this image (type, variables, finding):** Line chart of the share of electricity from solar and wind, 2015 to 2024, for five invented countries A to E, in five colours with a legend. All five rise; Country C starts lowest and ends highest, but the chart does not point this out.

**Text description of the figure.** Five coloured lines, one per country, rise from left (2015) to right (2024) and cross each other. A legend box in the upper left names the colours. Country C starts lowest (1.5 percent) and ends highest (34.4 percent), but nothing in the chart points this out.

This chart is not wrong. It just makes the reader work: five colours to remember, a legend to look up, and no sentence to take away.

### Step 2 -- message first
Look at the numbers before touching the style.

```python
wide = renew.pivot(index="year", columns="country", values="share_pct")
summary = pd.DataFrame({"2015": wide.loc[2015], "2024": wide.loc[2024]})
summary["change (points)"] = (summary["2024"] - summary["2015"]).round(1)
print(summary.sort_values("2024", ascending=False))
print("lowest in 2015:", wide.loc[2015].idxmin(), "| highest in 2024:", wide.loc[2024].idxmax())
lead = wide.index[(wide["C"] >= wide.max(axis=1))][0]
print("Country C is the highest from the year", lead)
```

```text
         2015  2024  change (points)
country                             
C         1.5  34.4             32.9
B         5.6  27.8             22.2
E         9.7  21.3             11.6
A         6.0  17.7             11.7
D         3.1  13.3             10.2
lowest in 2015: C | highest in 2024: C
Country C is the highest from the year 2021
```

Now we can finish the sentence: **"The reader should see that Country C went from the lowest share in 2015 to the highest in 2024."** The other four countries are context. Lines suit change over time. (If the question were "which product sold the most units last year?", we would draw bars, sorted by value. Sorting is one line of pandas: `series.sort_values(ascending=False)` puts the biggest first.)

### Step 3 -- the makeover
Do these in order. Each has a reason:

1. **Grey for context, one accent colour for the focus, and a thicker focus line.** Attention goes to one series, and the thickness works even in greyscale.
2. **Direct labels instead of a legend.** The reader reads the name where the line ends, with no looking back and forth.
3. **Hide the top and right spines** (the box lines). They carry no data.
4. **A takeaway title** that states the finding.
5. **One annotation** at the key moment.

```python
focus = "C"
fig, ax = plt.subplots(figsize=(7.4, 3.9))
for country, rows in renew.groupby("country"):
    is_focus = country == focus
    ax.plot(rows["year"], rows["share_pct"],
            color=ACCENT if is_focus else GREY, linewidth=3 if is_focus else 1.5)        # grey context, one accent
    ax.text(2024.2, rows["share_pct"].iloc[-1], f"Country {country}", va="center",
            color=ACCENT if is_focus else "#555555", fontweight="bold" if is_focus else "normal")   # direct label
ax.spines[["top", "right"]].set_visible(False)                                           # less non-data ink
ax.set_xlim(2015, 2027)
ax.set_xticks(range(2015, 2025, 3))                                                       # ticks only where there are data
ax.set_title("Country C went from the lowest share in 2015 to the highest in 2024", loc="left")   # a takeaway title
ax.set_xlabel("Year")
ax.set_ylabel("Share of electricity (%)")
ax.annotate(f"C leads from {lead}", xy=(lead, wide.loc[lead, "C"]), xytext=(2016, 28),
            arrowprops={"arrowstyle": "->"})                                             # one annotation
fig.tight_layout()
plt.show()
print("accent lines:", sum(to_hex(l.get_color()) == ACCENT.lower() for l in ax.get_lines()),
      "| grey lines:", sum(to_hex(l.get_color()) == GREY.lower() for l in ax.get_lines()),
      "| legend:", ax.get_legend() is not None, "| texts on the Axes:", len(ax.texts))
```

```text
accent lines: 1 | grey lines: 4 | legend: False | texts on the Axes: 6
```

![The same data: one thick blue line for Country C rising from the bottom left to the top right end, four thinner grey lines, a name at the right end of every line, no legend, and an arrow labelled "C leads from 2021" pointing at the point where the blue line crosses the others.](story-after.png)

**Text description of the figure.** Five lines from 2015 to 2024 on a share-of-electricity axis. Country C is the thick blue line: it starts lowest (1.5 percent in 2015) and ends highest (34.4 percent in 2024). The other four lines are thin and grey. Each line has its country name at its right end, there is no legend, and one arrow labelled "C leads from 2021" points at the point where the blue line passes the others. The x-axis shows only the years 2015, 2018, 2021 and 2024.

The six texts are five direct labels plus the one annotation (an annotation is a text with an arrow, so `ax.texts` counts it). `ACCENT` is the Okabe-Ito blue `#0072B2`, chosen because it stays distinguishable for most readers with colour-vision deficiency; `GREY` is `#9A9A9A`. The accent works even without colour: the line is thicker, bold-labelled and annotated.

### Step 4 -- alt text
Alt text is the text a screen reader reads in place of the picture, and it helps anyone who cannot see the image. A useful formula: **chart type + variables + the key finding with numbers.** Build it from the data, so the numbers cannot drift from the chart.

```python
first, last = wide.loc[2015], wide.loc[2024]
others = last.drop("C")
alt_text = (f"Line chart of the share of electricity from solar and wind, 2015 to 2024, for five invented countries. "
            f"Country C, highlighted, rises from {first['C']} percent, the lowest of the five, to {last['C']} percent, "
            f"the highest; the other four end between {others.min()} and {others.max()} percent.")
print(alt_text)
```

```text
Line chart of the share of electricity from solar and wind, 2015 to 2024, for five invented countries. Country C, highlighted, rises from 1.5 percent, the lowest of the five, to 34.4 percent, the highest; the other four end between 13.3 and 27.8 percent.
```

Compare with "a line chart" (type only), "chart about energy" (topic only) and "colourful lines going up" (describes the look, not the message). Only the one above lets a listener learn what a sighted reader learns.

### Step 5 -- honest axes
A bar's length is the value, so the axis must start at 0. Here are four invented railway lines with on-time shares between 96.1 and 97.2 percent. On the left the axis starts at 95.5; on the right at 0.

```python
fig, axes = plt.subplots(1, 2, figsize=(8, 3.2))
for ax, (low, high, title) in zip(axes, [(95.5, 97.5, "Axis starts at 95.5"), (0, 100, "Axis starts at 0")]):
    ax.bar(line_ontime.index, line_ontime.values, color=ACCENT)
    ax.set_ylim(low, high)
    ax.set_title(title)
    ax.set_ylabel("Trains on time (%)")
fig.tight_layout()
plt.show()

shown = (line_ontime["Line 3"] - 95.5) / (line_ontime["Line 4"] - 95.5)
true = line_ontime["Line 3"] / line_ontime["Line 4"]
print(f"Line 3 bar looks {shown:.1f} times as long as Line 4 on the left; the real ratio is {true:.3f}.")
```

```text
Line 3 bar looks 1.9 times as long as Line 4 on the left; the real ratio is 1.008.
```

![Two bar charts of the same four railway lines. Left: the axis runs from 95.5 to 97.5, so the Line 3 bar is much taller than the Line 4 bar. Right: the axis runs from 0 to 100, and all four bars look almost equal.](bars-axis-comparison.png)

**Alt text for this image:** Two bar charts of the on-time share of four invented railway lines, between 96.1 and 97.2 percent. With the axis starting at 95.5 (left) the Line 3 bar looks almost twice as long as Line 4; with the axis starting at 0 (right) all four bars look nearly equal, which is the truth.

**Text description of the figure.** Two bar charts side by side with the same four bars (96.1, 96.8, 97.2 and 96.4 percent). On the left the axis starts at 95.5, so Line 3 looks about twice as long as Line 4. On the right the axis starts at 0 and the four bars look almost equal.

If a small difference matters, show it another way (for example a dot plot, whose position, not length, carries the value, or the difference itself in a label), and say how big it really is. Line charts do not need a zero baseline, because position and slope carry the value, not length.

## Exercises
Do these in the notebook (option 3 above): the in-browser runner is not available for this lesson. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it. The checks look at the chart *objects* (lines, colours, texts, axis limits) and at text, never at the picture.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:` and tells you what to look at. Change your answer, run your cell again, then run the check again. If you see `NameError`, run the cells above first, including the setup cell. When your answer is right, the check prints `Correct!`.

### Warm-up
**Pick the title and the chart type.** The starter prints four candidate titles for a railway punctuality chart and five chart types, each with a number. Set `best_title` to the title that states the finding, and `chart_type` to the best chart for comparing the average delivery time of ten cities. Copy each value from its list (for example `titles[0]`).

### Practice
**Write a story chart function.** In the notebook, write `story_chart(df, focus)` for the table `rail` (invented on-time shares of five railway zones over 24 months; the columns are `zone`, `month` and `on_time_pct`). It must: draw the focus zone's line in `ACCENT` with `linewidth=3` and the other four in `GREY`; write the zone names at the right end of the lines with `ax.text` instead of a legend; hide the top and right spines; give a takeaway title that names the focus zone and contains a number from the data; and make exactly one `ax.annotate` call pointing at month 13 on the focus line with the text "timetable change". It returns `(fig, ax)`. The check also tries another focus zone, so use the parameter `focus`, not a typed name.

### Challenge
**An honest bar chart function.** Write `honest_bar_chart(df, value_col, label_col, unit)` and return `(fig, ax, alt_text)`. The function must: sort the bars by value, largest first; start the y-axis at 0 and leave room above the tallest bar; colour the tallest bar `ACCENT` and all others `GREY`; write each bar's value above it, rounded to 1 decimal; give a title and a y-label that contains the unit; and build `alt_text` (chart type, the variable with its unit, and the key finding with numbers: the label with the largest value and that value rounded to a whole number). Everything must be computed from `df`: the check also calls your function on a second table. The starter calls it on `delivery`, the average delivery time of six invented cities.

## Common mistakes

### A title that names the variables
**What happens:** the title is "Solar share by year". **Why it matters:** the reader still has to find the message. **Fix:** state the finding: "Country C went from the lowest share in 2015 to the highest in 2024". Before, the chart in Step 1 had a title of the first kind; after, Step 3 has the second.

### Too much colour and decoration
**What happens:** five series in five bright colours with a legend, or 3-D bars, shadows, heavy grids and a legend far from the lines. **Why:** when everything is highlighted, nothing is; some colour pairs look alike to some readers; and each extra element is more to read before the message. **Fix:** grey for context, one colour from a colour-blind-safe palette for the focus, a thicker line and a direct label, and remove everything that does not show data or help the message, as the makeover does.

### Starting a bar chart's axis above zero
**What happens:** a difference of 0.8 percentage points looks like a factor of two (Step 5). **Why:** bar length is read as the value. **Fix:** start the axis at 0; if the small difference matters, show it another way and state its size in words.

### A takeaway title that claims a cause
**What happens:** the title says "Country C rose because of its subsidy". **Why it is wrong:** "Country C rose fastest" is a finding the data show; a cause is something the chart cannot show (see M03-L03: a correlation or a trend does not show a cause). **Fix:** state what the data show; name a cause only when you have evidence for it, and say where that evidence comes from.

### Alt text such as "a line chart"
**What happens:** a screen-reader user learns that a picture exists, and nothing else. **Fix:** type, variables and the key finding with numbers, as in Step 4.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Which title tells a story?

- **A.** Rainfall 2015-2024
- **B.** Rainfall by year
- **C.** Rainfall fell for five years in a row
- **D.** A chart of rainfall

<details><summary>Show answer</summary>

**Answer:** C. Rainfall fell for five years in a row

A story title states the finding in one sentence, so a reader gets the message before looking at the lines. The other three only name the variable or the chart, and the reader has to find the message alone.

</details>

**Question 2.** What is the best way to make one series stand out for every reader, including readers with colour-vision deficiency?

- **A.** Give each series its own bright colour
- **B.** Draw the other series in grey and the focus series in one colour from a colour-blind-safe palette, thicker, with a direct text label
- **C.** Draw the focus series in red and the others in green
- **D.** Make all lines thicker

<details><summary>Show answer</summary>

**Answer:** B. Draw the other series in grey and the focus series in one colour from a colour-blind-safe palette, thicker, with a direct text label

Grey for context and one accent colour keep attention on a single series. Making the line thicker and labelling it directly means colour is not the only signal. Red and green are the pair most often confused, and many bright colours highlight nothing.

</details>

**Question 3.** A bar chart of four railway lines, all with on-time shares between 96 and 97.5 percent, has a y-axis that starts at 95 percent. What is the risk?

- **A.** None; a bar chart can start anywhere
- **B.** Small differences look huge, because bar length no longer matches the value
- **C.** The bars will be hidden
- **D.** The chart will have no title

<details><summary>Show answer</summary>

**Answer:** B. Small differences look huge, because bar length no longer matches the value

Bar length stands for the value, so the axis of a bar chart must start at 0. If it starts at 95, a bar for 97.5 looks 2.5 times as long as a bar for 96, although the real ratio is about 1.02.

</details>

**Question 4.** Which alt text is the most useful for a line chart of daily temperature?

- **A.** A line chart
- **B.** Temperature chart for the city
- **C.** Line chart of daily temperature in July: it rises from 18 degrees on 1 July to a peak of 31 degrees on 19 July and falls back to 22 degrees on 31 July
- **D.** A colourful picture that shows how the weather changed during the month

<details><summary>Show answer</summary>

**Answer:** C. Line chart of daily temperature in July: it rises from 18 degrees on 1 July to a peak of 31 degrees on 19 July and falls back to 22 degrees on 31 July

Good alt text gives the chart type, the variables and the key finding with numbers. The first two options name only the type or the topic, and the last one describes the look and says nothing a reader could use.

</details>

**Question 5.** What does this code print?

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.text(0.1, 0.1, "A")
ax.text(0.5, 0.5, "B")
ax.annotate("C", xy=(0.8, 0.8), xytext=(0.2, 0.9), arrowprops={"arrowstyle": "->"})
print(len(ax.texts))
```

<details><summary>Show answer</summary>

**Answer:** `3`

ax.texts holds every piece of text placed on the Axes. An annotation is a text with an arrow, so it is counted too: two ax.text calls plus one ax.annotate call give 3. (matplotlib.use("Agg") only chooses a backend that draws without a screen.)

</details>

## Go deeper
- [Matplotlib documentation: Annotations](https://matplotlib.org/stable/users/explain/text/annotations.html) -- Matplotlib Development Team; free public documentation, no account needed; Matplotlib License, and we only link to it. A long page; read the first section on basic annotation (`annotate` with `xy`, `xytext` and `arrowprops`), which is all this lesson used.
- [Matplotlib documentation: Choosing Colormaps in Matplotlib](https://matplotlib.org/stable/users/explain/colors/colormaps.html) -- Matplotlib Development Team; free public documentation under the Matplotlib License. About colour *maps* (smooth colour scales for numbers) and their behaviour for readers with colour-vision deficiency. More advanced than this lesson; read the introduction and the colour-vision section.
- [seaborn tutorial: Choosing color palettes](https://seaborn.pydata.org/tutorial/color_palettes.html) -- Michael Waskom; free public documentation under the BSD-3-Clause licence. Shows qualitative, sequential and diverging palettes, including the `"colorblind"` palette, and how to pick one for the job.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
