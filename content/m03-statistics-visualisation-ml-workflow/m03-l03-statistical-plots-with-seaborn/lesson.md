---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M03-L03"
title: "Statistical plots with Seaborn"
module: "M03"
objectives:
  - "You will be able to reshape a wide table into long (tidy) format with pd.melt so that each row is one observation, ready for Seaborn."
  - "You will be able to draw distribution and comparison plots (histplot, kdeplot, boxplot, violinplot) and relationship plots (scatterplot with hue) from a DataFrame using x, y and hue."
  - "You will be able to read a box plot and a histogram correctly (median, quartiles, whiskers, outliers, shape) and state one comparison between groups in words, using a colour-blind-safe palette."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M03-L02"]
outcomes: ["OUT-M03-02"]
context_example: {region: india, description: "Wheat yields (tonnes per hectare) from farm plots in four regions, with irrigation type (canal, well, rain-fed): compare distributions by region and by irrigation."}
resources: ["RES-SEABORN-DISTRIBUTIONS", "RES-SEABORN-CATEGORICAL", "RES-SEABORN-PALETTES"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Statistical plots with Seaborn

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m03-statistics-visualisation-ml-workflow/m03-l03-statistical-plots-with-seaborn/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M03-L02 (plotting with Matplotlib). It also uses median, quartiles and the IQR from M03-L01 and pandas tables from M02.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces, and every figure is also described in words and backed by a printed table, so the page is complete without the images. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs libraries (NumPy, pandas, matplotlib and seaborn), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; NumPy, pandas, matplotlib and seaborn are preinstalled), or download it and run it in Jupyter on your own computer (needs Python and those four libraries). It runs on any CPU in a few seconds and downloads nothing.

Reading works on a phone. Plotting and typing the exercises are easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to reshape a wide table into long (tidy) format with pd.melt so that each row is one observation, ready for Seaborn.
2. You will be able to draw distribution and comparison plots (histplot, kdeplot, boxplot, violinplot) and relationship plots (scatterplot with hue) from a DataFrame using x, y and hue.
3. You will be able to read a box plot and a histogram correctly (median, quartiles, whiskers, outliers, shape) and state one comparison between groups in words, using a colour-blind-safe palette.

## Why it matters
An agriculture department wants to know how wheat yields differ between regions and between ways of watering the fields: canal, well, or rain alone ("rain-fed"). It has the yield of 400 farm plots, in tonnes per hectare (t/ha). (The plots, regions and numbers are invented for this lesson; they say nothing about real farms.)

The average yield of each group is one number per group, and it hides a lot. Two groups can have the same average and still be very different: in one every plot gives about the same, in the other some plots give a great deal and others almost nothing. A farmer or a planner needs the whole picture: where the typical plot lies, how much plots differ, and whether a few plots are unusual.

In machine learning the same question comes up all the time: before you train a model you look at how each feature is distributed, how groups compare and which columns relate to each other. **Seaborn** is a Python library that draws these statistical plots in a line or two from a pandas table. It is built on Matplotlib, so what you learned in M03-L02 still applies.

## Intuition first
Three ideas, in this order.

**1. Seaborn wants one row per observation.** A *wide* table has one column per group (for example one column per school, with a student's score in each cell). A *long* (also called *tidy*) table has one row per observation and a column that says which group the row belongs to. Seaborn's `x=`, `y=` and `hue=` arguments each name a column, so a group has to be a *value in a column*, not a column name. Converting wide to long is called *melting*.

```text
wide                                long (melted)
 week  Hilltop  Valley               week  station  rain_mm
    1       12       5                  1  Hilltop       12
    2       30      14                  2  Hilltop       30
                                        1  Valley         5
                                        2  Valley        14
```
This small picture shows 2 weeks and 2 stations; the worked example below does it with real code.

**2. A distribution plot shows all the values, a box plot summarises them.** A histogram (M03-L01, M03-L02) counts values in bins. A KDE is a smooth outline of the same shape. A box plot squeezes the distribution into five numbers and the unusual values:

![Schematic of a vertical box plot: a grey box from Q1 to Q3 holds the middle half of the values, a thick line inside it marks the median, thin whiskers run from the box to the smallest and largest ordinary values, and three separate dots (two above, one below) are outliers. Labels with leader lines name each part; a bracket at the left marks the IQR.](boxplot-anatomy.svg)

**Text description of the diagram.** A tall grey box stands in the middle. A thick horizontal line inside it, a little below its centre, is labelled "median: the middle value". The top edge of the box is labelled "Q3: a quarter of values above" and the bottom edge "Q1: a quarter of values below"; a bracket on the left, labelled "IQR (middle 50%)", spans the box. A thin vertical line (a whisker) runs up from the box to a short cap labelled "upper whisker end" and another runs down to a cap labelled "lower whisker end". Above the upper whisker two separate open dots are labelled "outliers: far beyond the whisker", and one open dot below the lower whisker is labelled "an outlier below".

Seaborn's whiskers reach the furthest value that lies within 1.5 x IQR of the box, the same rule as in M03-L01; values beyond that are drawn as separate dots. The line in the box is the **median, not the mean**.

**3. A plot is only finished when you can say it in words.** For every comparison you want one sentence with numbers, for example "Group A's median is higher than group B's by 0.5 t/ha". The pictures help you see it; the sentence is what you tell somebody else, and the printed table is what makes the sentence checkable.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed (seaborn 0.13.2, matplotlib 3.11.2, pandas 3.1.1, numpy 2.5.5). In a notebook, a figure appears below the cell.

### Step 0 -- the data
The first cell of the notebook imports the libraries (`import seaborn as sns` is the usual short name) and builds three invented tables with fixed seeds: `farms` (400 plots; seed 40), `commute` (300 trips by one of four transport modes; seed 41) and `scores_wide` (exam scores of 40 students in each of 3 schools, one column per school; seed 42). We never use `sns.load_dataset`, because it downloads data from the internet and many online examples use it; our data is created in the notebook.

```text
seaborn 0.13.2 | matplotlib 3.11.2
farms: (400, 4)  commute: (300, 2)  scores_wide: (40, 3)
```

### Step 1 -- why the mean is not enough
Two tiny invented groups with exactly the same mean:

```python
group_a = pd.Series([48, 49, 50, 51, 52])
group_b = pd.Series([20, 35, 50, 65, 80])
print("means:", group_a.mean(), group_b.mean())
print("std:  ", round(group_a.std(), 1), round(group_b.std(), 1))
```

```text
means: 50.0 50.0
std:   1.6 23.7
```

Group A is packed tightly around 50, group B is spread from 20 to 80, but both means are 50.0. The standard deviation (M03-L01) shows the difference in one number, and the plots in this lesson show it as a picture.

### Step 2 -- look at the data
`farms` and `commute` are already long: one row per plot or per trip, with the group in a column (`region`, `irrigation`, `mode`). `scores_wide` is wide: one column per school.

```python
print(farms.head(4))
print()
print(commute.head(3))
print()
print(scores_wide.head(3))
```

```text
  region irrigation  season_rain_mm  yield_t_ha
0   East       well           686.0        3.62
1   East   rain-fed           656.0        2.61
2  North   rain-fed           524.0        2.65
3   East      canal           565.0        3.34

      mode  minutes
0      car     25.7
1  walking     41.8
2  walking     40.1

   Hillside  Riverside  Lakeview
0      71.0       76.0      70.0
1      58.0       75.0      55.0
2      76.0       68.0      59.0
```

### Step 3 -- wide to long with pd.melt
Here is a different small wide table: weekly rainfall in mm at three stations, with a `week` column that identifies each row.

```python
rain_wide = pd.DataFrame({
    "week": [1, 2, 3, 4],
    "Hilltop": [12, 30, 8, 22],
    "Valley": [5, 14, 9, 11],
    "Coast": [40, 35, 52, 44],
})
print(rain_wide)
print("shape:", rain_wide.shape)
```

```text
   week  Hilltop  Valley  Coast
0     1       12       5     40
1     2       30      14     35
2     3        8       9     52
3     4       22      11     44
shape: (4, 4)
```

`pd.melt` stacks the station columns into two new columns. `id_vars="week"` keeps `week` as it is; `var_name="station"` names the new column that receives the old column names; `value_name="rain_mm"` names the column that receives the numbers.

```python
rain_long = pd.melt(rain_wide, id_vars="week", var_name="station", value_name="rain_mm")
print(rain_long.head(6))
print("shape:", rain_long.shape)
```

```text
   week  station  rain_mm
0     1  Hilltop       12
1     2  Hilltop       30
2     3  Hilltop        8
3     4  Hilltop       22
4     1   Valley        5
5     2   Valley       14
shape: (12, 3)
```

Three stations times four weeks make 12 rows, each with a week, a station and a number: **one row per observation**. If a wide table has no identifier column, leave out `id_vars` and every column is melted. Without `var_name` and `value_name` the new columns are called `variable` and `value`, which is a poor name for a chart label.

### Step 4 -- histplot with hue
`sns.histplot(data=..., x=..., hue=...)` draws one histogram per value of the `hue` column. `data` is the DataFrame, `x` names a column of it. `element="step"` draws outlines instead of solid bars, so groups that overlap stay visible, and `palette="colorblind"` selects Seaborn's colour-blind-safe colours. The function returns the Matplotlib Axes, so the title and labels are set with the same `ax.set_title` and `ax.set_xlabel` as in M03-L02.

```python
fig, ax = plt.subplots(figsize=(6.4, 3.6))
sns.histplot(data=farms, x="yield_t_ha", hue="irrigation", hue_order=["canal", "well", "rain-fed"],
             element="step", bins=20, palette="colorblind", ax=ax)
ax.set_title("Wheat yield of 400 plots, by irrigation type")
ax.set_xlabel("Yield (t/ha)")
ax.set_ylabel("Number of plots")
plt.show()

print(type(ax).__name__, "| legend:", [t.get_text() for t in ax.get_legend().get_texts()])
print(farms.groupby("irrigation")["yield_t_ha"].agg(["size", "mean"]).round(2))
```

![Three overlapping step histograms of wheat yield in t/ha for 400 plots. Canal (blue) is centred near 3.7 t/ha, well (orange) near 3.3 and rain-fed (green) is shifted left near 2.5 and spreads furthest to the left, down to about 1 t/ha.](yield-histogram.png)

```text
Axes | legend: ['canal', 'well', 'rain-fed']
            size  mean
irrigation            
canal        140  3.67
rain-fed     117  2.47
well         143  3.31
```

**Text description of the figure.** Three semi-transparent outlined histograms share one x-axis (yield from about 0.8 to 5.1 t/ha) and one y-axis (number of plots, up to about 25). The canal histogram (blue) is the furthest to the right; its tallest bars are between about 3.5 and 4 t/ha. The well histogram (orange) lies a little to the left of it, with its tallest bar near 3 t/ha. The rain-fed histogram (green) sits clearly to the left, with most plots between 1.5 and 3.2 t/ha and a tail down to about 0.8 t/ha. A legend titled "irrigation" names the three colours. The printed table repeats the picture in numbers: mean yield 3.67 t/ha for 140 canal plots, 3.31 for 143 well plots and 2.47 for 117 rain-fed plots. (When several groups overlap, colour is the only thing that separates them here; the table and the box plot below carry the same information without colour.)

### Step 5 -- kdeplot and its bandwidth
`sns.kdeplot` draws a **KDE** (kernel density estimate): a smooth outline of where the values are dense, like a histogram with the steps rubbed off. The smoothing is controlled by a *bandwidth*; `bw_adjust` makes it smaller (less smoothing) or larger (more smoothing). `sns.rugplot` adds a small tick for every real value. To show the danger we use only 8 values (the first 8 canal yields):

```python
few = farms.loc[farms["irrigation"] == "canal", "yield_t_ha"].head(8)
print(few.tolist())

fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.2), sharex=True)
for ax, bw in zip(axes, [0.25, 1.0]):
    sns.kdeplot(x=few, bw_adjust=bw, color=sns.color_palette("colorblind")[0], fill=True, ax=ax)
    sns.rugplot(x=few, color="black", ax=ax)
    ax.set_title(f"bw_adjust = {bw}")
    ax.set_xlabel("Yield (t/ha)")
    ax.set_ylabel("Density")
fig.suptitle("The same 8 yields, two smoothing choices")
fig.tight_layout()
plt.show()
```

![Two density curves of the same 8 yield values, with a short tick for each value on the x-axis. Left, bw_adjust 0.25: four separate bumps between 3.0 and 4.1 t/ha. Right, bw_adjust 1.0: one smooth hump centred near 3.5 t/ha.](kde-bandwidth.png)

```text
[3.34, 3.64, 3.38, 3.04, 3.98, 3.55, 3.61, 3.15]
```

**Text description of the figure.** Both panels show the same eight values (ticks between 3.04 and 3.98 t/ha) with a filled blue curve. In the left panel, `bw_adjust = 0.25`, the curve has four bumps: a low double bump near 3.1, a taller bump near 3.4, the tallest near 3.6, and a small one near 4.0. In the right panel, `bw_adjust = 1.0`, the same data gives a single smooth hump with its peak near 3.5 t/ha.

The bumps on the left are an effect of the small bandwidth around individual points, not real structure. **Do not read a KDE as "the true shape"**, especially with few points: look at the data points (the rug) and try another bandwidth.

### Step 6 -- boxplot, with the numbers beside it
`sns.boxplot(data=..., x=<group column>, y=<number column>)` draws one box per group. `order=` fixes the order of the boxes (otherwise they follow the order the groups first appear in the data). The table printed below the plot holds the numbers behind the boxes: the count `n`, the first quartile `q1`, the `median` and the third quartile `q3` of each group.

```python
order = ["canal", "well", "rain-fed"]
fig, ax = plt.subplots(figsize=(5.6, 3.6))
sns.boxplot(data=farms, x="irrigation", y="yield_t_ha", order=order,
            color=sns.color_palette("colorblind")[0], ax=ax)
ax.set_title("Wheat yield by irrigation type")
ax.set_xlabel("Irrigation type")
ax.set_ylabel("Yield (t/ha)")
plt.show()

table = (farms.groupby("irrigation")["yield_t_ha"]
         .agg(n="size", q1=lambda s: s.quantile(0.25), median="median", q3=lambda s: s.quantile(0.75))
         .round(2).loc[order])
print(table)
```

![Box plot of wheat yield in t/ha for three irrigation types. Canal has the highest box (median 3.62, Q1 to Q3 from 3.28 to 4.03), well is lower (median 3.28) and rain-fed is lowest (median 2.53, Q1 to Q3 from 1.96 to 2.96). No outlier dots are shown.](yield-boxplot.png)

```text
              n    q1  median    q3
irrigation                         
canal       140  3.28    3.62  4.03
well        143  2.84    3.28  3.72
rain-fed    117  1.96    2.53  2.96
```

**Text description of the figure.** Three blue boxes side by side, one per irrigation type (canal, well, rain-fed), with yield in t/ha on the y-axis (about 0.8 to 5.1). The median line of the canal box is at 3.62, the box runs from 3.28 to 4.03. The well box is lower: median 3.28, box from 2.84 to 3.72. The rain-fed box is lowest and tallest: median 2.53, box from 1.96 to 2.96, with the whisker reaching down to about 0.8. There are no separate outlier dots in this data. The medians fall in the order canal, well, rain-fed, and the boxes overlap, so the groups differ on average but many individual plots do not.

Reading the table with the picture: half of all canal plots (the box) yield between 3.28 and 4.03 t/ha. The box of the rain-fed plots is also wider (IQR 1.00 against 0.75 for canal), so the rain-fed yields are less predictable.

### Step 7 -- violinplot
A **violin plot** is a mirrored KDE: the wider the violin at some height, the more values near that height. `inner="quartile"` draws the three quartile lines inside it (Q1, median, Q3). Violins show the shape that a box hides, and they inherit the KDE warning of Step 5.

```python
region_order = ["North", "East", "South", "West"]
fig, ax = plt.subplots(figsize=(5.6, 3.6))
sns.violinplot(data=farms, x="region", y="yield_t_ha", order=region_order, inner="quartile",
               color=sns.color_palette("colorblind")[1], ax=ax)
ax.set_title("Wheat yield by region")
ax.set_xlabel("Region")
ax.set_ylabel("Yield (t/ha)")
plt.show()

print(farms.groupby("region")["yield_t_ha"].agg(n="size", median="median").round(2).loc[region_order])
```

![Four violin plots of wheat yield in t/ha for the regions North, East, South and West. North is highest (median 3.84), then East (3.33), South (3.12) and West lowest (2.85); West has the longest thin tail towards low yields.](yield-violin.png)

```text
          n  median
region             
North    92    3.84
East     96    3.33
South   107    3.12
West    105    2.85
```

**Text description of the figure.** Four orange violins, one per region, in the order North, East, South, West, each with three dotted lines for Q1, median and Q3. North's violin is the highest and widest around 3.5 to 4.2 t/ha; West's is the lowest, centred near 2.9 t/ha with a long thin tail towards low yields (the smoothed outline reaches below the smallest real value, 0.82 t/ha, because a KDE spreads each point out). The medians from the printed table, 3.84, 3.33, 3.12 and 2.85 t/ha, fall steadily from North to West. Each region has about 90 to 107 plots, so none of the violins rests on very few points.

### Step 8 -- scatterplot with hue (and a marker style)
`sns.scatterplot` shows a relationship between two numeric columns, one dot per row. `hue` colours the dots by group; `style` also changes the marker shape, so the groups differ by more than colour.

The **correlation** (pandas `.corr()`) is one number from -1 to 1 that says how closely two columns follow a straight line: near 1, they rise together; near -1, one falls as the other rises; near 0, there is no straight-line pattern. It cannot see curved patterns, so always look at the plot as well. Below, `.corr()` is used for the rain and the yield.

```python
fig, ax = plt.subplots(figsize=(6.0, 3.8))
sns.scatterplot(data=farms, x="season_rain_mm", y="yield_t_ha", hue="irrigation", style="irrigation",
                hue_order=order, style_order=order, palette="colorblind", alpha=0.8, ax=ax)
ax.set_title("Yield against growing-season rain")
ax.set_xlabel("Rain in the growing season (mm)")
ax.set_ylabel("Yield (t/ha)")
plt.show()

rainfed = farms[farms["irrigation"] == "rain-fed"]
print("rain-fed plots:", len(rainfed), "| correlation of rain and yield:",
      round(rainfed["season_rain_mm"].corr(rainfed["yield_t_ha"]), 2))
print("canal plots:   ", (farms["irrigation"] == "canal").sum(), "| correlation:",
      round(farms.loc[farms["irrigation"] == "canal", "season_rain_mm"].corr(farms.loc[farms["irrigation"] == "canal", "yield_t_ha"]), 2))
```

![Scatter plot of yield in t/ha against growing-season rain in mm for 400 plots. Canal plots (blue circles) and well plots (orange crosses) fill the upper part, mostly 2.5 to 5 t/ha, with no clear slope. Rain-fed plots (green squares) lie lower, mostly 1 to 3 t/ha, and tend to rise slightly with rain.](yield-vs-rain.png)

```text
rain-fed plots: 117 | correlation of rain and yield: 0.33
canal plots:    140 | correlation: 0.06
```

**Text description of the figure.** The x-axis is the rain in the growing season (about 280 to 1000 mm), the y-axis the yield (about 0.8 to 5.1 t/ha). Blue circles (canal) and orange crosses (well) are mixed together in the upper half of the plot, mostly between 2.5 and 5 t/ha, with no visible slope. Green squares (rain-fed) lie mainly in the lower part, between about 1 and 3 t/ha. The printed correlations agree: for rain-fed plots 0.33 (a weak upward trend: more rain, somewhat higher yield), for canal plots 0.06 (almost none). A correlation of 0 means no straight-line relationship, 1 a perfect rising one, -1 a perfect falling one.

**A correlation does not show a cause.** Here we invented the data, so we know that rain helps rain-fed plots. With real data, a third factor (for example soil or region) can make two columns move together; a correlation alone cannot tell you why.

### Step 9 -- state one comparison in words, with numbers
End every analysis with a sentence that anyone could check against a table. Here the region with the highest and the lowest median yield (`idxmax()` and `idxmin()` give the label of the largest and smallest value of a Series):

```python
region_median = farms.groupby("region")["yield_t_ha"].median()
best, worst = region_median.idxmax(), region_median.idxmin()
print(region_median.round(2).sort_values(ascending=False))
print(f"Finding: {best} plots have the highest median yield ({region_median[best]:.2f} t/ha) "
      f"and {worst} the lowest ({region_median[worst]:.2f} t/ha); the difference is {region_median[best] - region_median[worst]:.2f} t/ha.")
```

```text
region
North    3.84
East     3.33
South    3.12
West     2.85
Name: yield_t_ha, dtype: float64
Finding: North plots have the highest median yield (3.84 t/ha) and West the lowest (2.85 t/ha); the difference is 0.99 t/ha.
```

Checklist for reading a plot: What is on each axis, and in which unit? What is the middle (median line, the peak of the histogram)? How wide is the spread (box, whiskers, width of the histogram)? Are there outliers? Is there a pattern or a difference between groups, and is it bigger than the spread within each group? Then write the sentence, with the numbers from the table.

## Exercises
Do these in the notebook (option 3 above): the in-browser runner is not available for this lesson. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it. The plot checks look at the objects behind your figure (boxes, legend, labels), not at the picture.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: run the setup cell (the first code cell) and your own cell first. When your answer is right, the check prints `Correct!`.

### Warm-up
**Melt the exam scores.** `scores_wide` has one column per school and 40 students each. Make `long_scores`: a table with the columns `school` and `score` and one row per student. There is no identifier column, so you do not need `id_vars`. The check tests the column names, the shape, the school names and that every score stayed with its school.

### Practice
**A grouped box plot of yield.** Draw a box plot of yield (`yield_t_ha`) by `region`, with one box per irrigation type (`hue`), using `palette="colorblind"`. Set a title and a y-axis label that includes the unit t/ha. Keep the Axes that Seaborn returns in `ax`. The check counts the boxes (4 regions x 3 irrigation types), tests the legend entries, the medians behind the boxes, the colours, the title and the unit.

Before you check: which irrigation type has the lowest yields in every region? Write your answer in a comment, then open the answer below.

<details><summary>Show answer</summary>

Rain-fed: in all four regions its median is the lowest of the three. The check does not test this question.

</details>

### Challenge
**The most predictable way to commute.** Using `commute` (long format: `mode`, `minutes`):

1. Build `mode_summary`: one row per mode (index = mode) with the columns `median` and `iqr`.
2. Set `most_predictable` to the mode whose times vary least (smallest IQR).
3. Write `finding`: one sentence that names the most and the least predictable mode and gives both IQRs rounded to 1 decimal. Take every name and number from `mode_summary`; do not type them.
4. Draw a histogram of `minutes` with one `step` outline per mode, with a title and labels. Colour is the only thing that separates the outlines, so print `mode_summary` and your `finding` under the chart as its text equivalent.

Careful: the fastest mode is not necessarily the most predictable one. The check tests the summary values, the answer, the two modes and IQRs in your sentence, and the Axes (step outlines, one legend entry per mode, title and x-label).

## Common mistakes

### Passing a wide table and expecting `hue` to work
**What happens:** you want one box per bus line, but Seaborn raises an error (a column is not found) or draws something strange. **Why:** `x`, `y` and `hue` name columns, and in a wide table the groups are column names, not values in a column. **Fix:** melt first: `pd.melt(wide, var_name="line", value_name="minutes")`, then `sns.boxplot(data=long, x="line", y="minutes")`.

### Reading the line in a box as the mean
**What happens:** you say "the average yield of canal plots is 3.62" while looking at a box plot. **Why:** the line in the box is the **median**; the box spans Q1 to Q3 and holds the middle half of the values. The mean is not drawn, and for skewed data it can lie far from the median. **Fix:** say "median", and compute the mean separately if you need it.

### Treating a smooth KDE as the truth
**What happens:** a curve of 8 values shows four bumps and you report four groups. **Why:** the KDE depends on the bandwidth, and few points cannot show a real shape (Step 5). **Fix:** show the points too (`sns.rugplot`, or a strip of dots), try `bw_adjust` values, and only describe patterns that survive changes.

### Reading a correlation as a cause
**What happens:** you see a correlation of 0.33 between rain and yield and write "more rain causes higher yield" (or you explain a correlation near 0 by a cause). **Why:** the correlation only measures how closely two columns follow a straight line; it says nothing about why. A third factor, such as soil or region, can make both move together. **Fix:** write what the numbers show ("in rain-fed plots, yield and rain rise together, correlation 0.33") and name a cause only when you have evidence beyond the correlation.

### Expecting Seaborn to do everything, or copying tutorial habits
**What happens:** you look for a Seaborn function to set the title or change the unit of an axis and get a plot with no labels; or you copy a tutorial's `sns.load_dataset("tips")` and your code fails without an internet connection. **Why:** Seaborn draws on a Matplotlib Axes and returns it, so titles, labels and sizes are still Matplotlib's; and `load_dataset` downloads its table from the internet. **Fix:** `ax = sns.boxplot(...)`, then `ax.set_title(...)` and `ax.set_ylabel("Yield (t/ha)")`, as in M03-L02; build or load your own table (we create invented tables in the first cell) and treat tutorial datasets as examples you can recreate.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Which table shape does `sns.boxplot(data=df, x="region", y="yield")` need?

- **A.** Wide: one column per region, holding that region's yields
- **B.** Long (tidy): one row per observation, with a `region` column and a `yield` column
- **C.** Any shape; Seaborn reshapes the table itself
- **D.** A single column of yields and nothing else

<details><summary>Show answer</summary>

**Answer:** B. Long (tidy): one row per observation, with a `region` column and a `yield` column

Seaborn's `x`, `y` and `hue` arguments name columns of `df`, so each of those must be a column: `region` says which group a row belongs to and `yield` holds its value. A wide table has one column per group, so there is no `region` column to name; `pd.melt` converts it.

</details>

**Question 2.** In a box plot, what does the line inside each box show?

- **A.** The mean of the group
- **B.** The median of the group
- **C.** The most common value
- **D.** The middle of the whiskers

<details><summary>Show answer</summary>

**Answer:** B. The median of the group

The line is the median (the middle value). The box spans Q1 to Q3, so it holds the middle half of the values. The mean is not drawn at all; for a skewed group it can lie far from the median line.

</details>

**Question 3.** A KDE curve (a smooth outline of a distribution) drawn from only 8 values shows two bumps. Which conclusion is safe?

- **A.** The data has two separate groups
- **B.** The bumps might come from the smoothing setting and the tiny sample, so look at the 8 points themselves (a rug or strip plot) before concluding
- **C.** The data is normally distributed
- **D.** The smooth curve is more accurate than a histogram, so the bumps are real

<details><summary>Show answer</summary>

**Answer:** B. The bumps might come from the smoothing setting and the tiny sample, so look at the 8 points themselves (a rug or strip plot) before concluding

A KDE smooths the points with a bandwidth (the width of the smoothing); a small bandwidth makes bumps around single points, and 8 points cannot show a real shape. The curve is a drawing choice, not extra information. Look at the raw points and try another bandwidth.

</details>

**Question 4.** What does this code print?

```python
import pandas as pd
wide = pd.DataFrame({"day": [1, 2, 3, 4], "north": [5, 6, 7, 8], "south": [1, 2, 3, 4], "east": [9, 8, 7, 6]})
long = pd.melt(wide, id_vars="day", var_name="side", value_name="count")
print(long.shape)
```

<details><summary>Show answer</summary>

**Answer:** `(12, 3)`

`id_vars="day"` keeps the day column. The other 3 columns (north, south, east) are stacked: 4 rows x 3 columns = 12 rows, each with day, side and count, so the shape is (12, 3).

</details>

**Question 5.** Which call colours the groups in a Seaborn plot with a colour-blind-safe palette?

- **A.** `sns.histplot(data=df, x="v", hue="group", palette="colorblind")`
- **B.** `sns.histplot(data=df, x="v", color="red,green")`
- **C.** `sns.histplot(data=df, x="v", palette="colorblind")`
- **D.** `sns.histplot(data=df, x="v", hue="group", alpha="colorblind")`

<details><summary>Show answer</summary>

**Answer:** A. `sns.histplot(data=df, x="v", hue="group", palette="colorblind")`

`hue` says which column splits the data into coloured groups, and `palette` says which colours to use for them. Without `hue` there are no groups to colour, so the palette has nothing to do (in `histplot` it is ignored, with a warning), and `color` and `alpha` do not select a palette.

</details>


## Go deeper
- [seaborn tutorial: Visualizing distributions of data](https://seaborn.pydata.org/tutorial/distributions.html) -- Michael Waskom; free public documentation, no account needed; Seaborn is BSD-3-Clause licensed and we only link to this page. Covers histograms, KDEs, bandwidth and `hue` in more depth than this lesson (Steps 4 and 5). The examples call `sns.load_dataset`, which downloads data, so run them only with an internet connection.
- [seaborn tutorial: Visualizing categorical data](https://seaborn.pydata.org/tutorial/categorical.html) -- Michael Waskom; free public documentation. Box plots, violin plots, bar plots and strip plots for comparing groups (Steps 6 and 7). It also uses `sns.load_dataset` examples.
- [seaborn tutorial: Choosing color palettes](https://seaborn.pydata.org/tutorial/color_palettes.html) -- Michael Waskom; free public documentation. About palettes in more depth, including the `"colorblind"` palette used here; more advanced than this lesson, so read the introduction and the sections on qualitative palettes.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
