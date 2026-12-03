---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M03-L02"
title: "Plotting with Matplotlib"
module: "M03"
objectives:
  - "You will be able to create a Figure and Axes with plt.subplots and draw line, bar, scatter and histogram plots with the Axes methods."
  - "You will be able to make a plot readable and accessible: title, axis labels with units, legend, a colour-blind-safe palette with line styles or markers, and a written text description."
  - "You will be able to choose a suitable chart type for a question (trend, comparison, relationship, distribution) and arrange two related plots side by side in one figure."
duration_minutes: 80
difficulty: beginner
prerequisites: ["M03-L01"]
outcomes: ["OUT-M03-02"]
context_example: {region: global, description: "Monthly average temperature and rainfall for two cities with different climates (for example a tropical and a temperate city): a line chart for the trend, bars for rainfall."}
resources: ["RES-MATPLOTLIB-QUICK-START", "RES-MATPLOTLIB-DOCS", "RES-MATPLOTLIB-COLORMAPS"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Plotting with Matplotlib

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m03-statistics-visualisation-ml-workflow/m03-l02-plotting-with-matplotlib/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M03-L01 (descriptive statistics), which builds on M02 (pandas filtering and grouping).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces, and every figure is also described in words, so the page is complete without the images. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs libraries (NumPy, pandas and matplotlib), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; NumPy, pandas and matplotlib are preinstalled), or download it and run it in Jupyter on your own computer (needs Python, NumPy, pandas and matplotlib). It runs on any CPU in a few seconds and downloads nothing.

Reading works on a phone. Plotting and typing the exercises are easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to create a Figure and Axes with plt.subplots and draw line, bar, scatter and histogram plots with the Axes methods.
2. You will be able to make a plot readable and accessible: title, axis labels with units, legend, a colour-blind-safe palette with line styles or markers, and a written text description.
3. You will be able to choose a suitable chart type for a question (trend, comparison, relationship, distribution) and arrange two related plots side by side in one figure.

## Why it matters
Two cities have very different climates. Port Asha is tropical: warm all year, with heavy rain. Toren is temperate: cold winters, mild summers, less rain. (Both cities and all their numbers are invented for this lesson.) A travel website wants to show visitors, at a glance, when each city is warm and how wet it is.

A table of 24 temperatures and 24 rainfall totals holds all the facts, but the reader has to work to find the pattern. A good chart shows it in a second: a line rising and falling with the seasons, two bars of very different heights. A bad chart (no units, colours that some readers cannot tell apart, no legend) shows nothing, or something wrong.

In machine learning you plot all the time: to explore data before modelling, to find errors and outliers, to compare models, and to explain results to people. **Matplotlib** is the standard Python plotting library; Seaborn (M03-L03) and the pandas `.plot()` shortcut are built on top of it, so what you learn here applies to them too.

## Intuition first
A Matplotlib chart is made of objects, like a picture frame with a canvas inside:

- The **Figure** is the whole image (the frame). It can hold one or several plots.
- An **Axes** is one plot inside the Figure (one canvas): it has an x-axis and a y-axis, and it holds the lines, bars or dots. (The name is confusing: one *Axes* is a whole plot, not one axis.)
- On the Axes you add a **title**, an **x-label** and a **y-label** (with units), and a **legend** that says which line is which.

![Schematic of a Matplotlib figure: an outer Figure rectangle holds one Axes with a title, two lines (solid with circles, dashed with squares), a legend, the x-axis labelled Month and the y-axis labelled Temperature (°C). Callouts name the methods ax.set_title, ax.plot, ax.legend, ax.set_xlabel and ax.set_ylabel.](figure-anatomy.svg)

**Text description of the diagram.** A large grey rectangle is labelled "Figure (fig): the whole image". Inside it is a white rectangle labelled "Axes (ax): one plot". At the top of the Axes is the title "Monthly temperature" (set with `ax.set_title`). Inside are two lines: a solid line with circle markers and a dashed line with square markers (drawn with `ax.plot`), and a legend box that names them Toren and Port Asha (`ax.legend`). Below the Axes is the x-axis with ticks 1, 6, 12 and the label "Month" (`ax.set_xlabel`). On the left is the y-axis with ticks 0, 15, 30 and the label "Temperature (°C)" (`ax.set_ylabel`). The two lines differ in style and marker, so they can be told apart without colour.

You will always start with `fig, ax = plt.subplots()` and then call methods of `ax`. Matplotlib also has a shorter style (`plt.plot(...)`, `plt.title(...)`) that draws on "the current plot". It is fine for one quick plot, but with two plots in one figure it is easy to draw on the wrong one, so this course uses the explicit `ax` style throughout.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed (matplotlib 3.11.2, pandas 3.1.1, numpy 2.5.5). In a notebook, a figure appears below the cell; outside a notebook, `plt.show()` opens it in a window.

### Step 0 -- the data and the palette
The first cell of the notebook imports the libraries (`import matplotlib.pyplot as plt` is the usual short name), sets the font size to 11 points so every figure is readable, and builds three invented tables with fixed seeds: `climate` (two cities, 12 months, seed 13), `metro` (30 days of passengers at one invented metro station, seed 30) and `trips` (80 deliveries with distance, time and vehicle, seed 14).

It also defines `OKABE_ITO`, a list of 8 colours known as the **Okabe-Ito palette**. It was designed so that its colours stay distinguishable for most people with a colour-vision deficiency (difficulty telling some colours apart, most often red and green). The hex codes are: orange `#E69F00`, sky blue `#56B4E9`, bluish green `#009E73`, yellow `#F0E442`, blue `#0072B2`, vermillion `#D55E00`, reddish purple `#CC79A7` and black `#000000`. Matplotlib also has a built-in colour-blind-friendly style, `plt.style.use("tableau-colorblind10")`, which we do not use here.

```text
matplotlib 3.11.2
climate: (24, 4)  metro: (30, 3)  trips: (80, 3)
```

### Step 1 -- a table or a picture?
Look at the data first. `climate` has one row per city and month; `metro` one row per day (`is_weekend` is True on Saturdays and Sundays); `trips` one row per delivery.

```python
print(climate.head(3))
print()
print(metro.head(3))
print()
print(trips.head(3))
```

```text
        city  month  temp_c  rain_mm
0  Port Asha      1    27.1     82.0
1  Port Asha      2    24.4    165.1
2  Port Asha      3    27.3     74.1

   day  passengers  is_weekend
0    1        5141        True
1    2        5085        True
2    3        8481       False

   distance_km  minutes  vehicle
0          7.6     37.2  bicycle
1          3.6     24.6  bicycle
2          6.5     37.2  bicycle
```

Here are Toren's 12 monthly temperatures as numbers:

```python
asha = climate[climate["city"] == "Port Asha"]
toren = climate[climate["city"] == "Toren"]
print(toren["temp_c"].tolist())
```

```text
[3.5, 3.9, 6.3, 11.4, 14.1, 17.6, 18.6, 18.4, 15.1, 11.3, 7.2, 3.7]
```

With some effort you can see that the numbers rise and fall. In Step 3 the same 12 numbers become a line chart, and the pattern is visible at once.

### Step 2 -- Figure and Axes
`plt.subplots()` creates a Figure and one Axes and returns both. `type(...).__name__` prints only the name of an object's type.

```python
fig, ax = plt.subplots()
print(type(fig).__name__, type(ax).__name__)
plt.close(fig)          # we only wanted to look at the two objects
```

```text
Figure Axes
```

`plt.close(fig)` throws a figure away without showing it. In the notebook, figures are shown automatically at the end of a cell (`plt.show()` makes that explicit).

### Step 3 -- a line chart for a trend
`ax.plot(x, y)` draws a line through the points in order. It suits a **trend**: values in a time order. Every chart gets a title and axis labels; the y-label includes the unit. `marker="o"` adds a dot at each month, and `ax.set_xticks(range(1, 13))` shows all 12 month numbers.

```python
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.plot(toren["month"], toren["temp_c"], color=OKABE_ITO[4], marker="o")
ax.set_title("Toren: monthly average temperature")
ax.set_xlabel("Month (1 = January)")
ax.set_ylabel("Temperature (°C)")
ax.set_xticks(range(1, 13))
plt.show()

print("lines:", len(ax.get_lines()), "| title:", ax.get_title(), "| y-label:", ax.get_ylabel())
print("Alt text: line chart of Toren's monthly temperature, from about 4 °C in January up to",
      toren["temp_c"].max(), "°C in July and back down to about 4 °C in December.")
```

![Line chart of Toren's monthly average temperature: about 4 °C in January, rising to a peak of 18.6 °C in July, and falling back to about 4 °C in December. Each month is marked with a dot.](toren-temperature.png)

```text
lines: 1 | title: Toren: monthly average temperature | y-label: Temperature (°C)
Alt text: line chart of Toren's monthly temperature, from about 4 °C in January up to 18.6 °C in July and back down to about 4 °C in December.
```

**Text description of the figure.** A single blue line with a dot for each month. The x-axis shows months 1 to 12, the y-axis the temperature in °C. The line starts near 4 °C in January, rises steadily to about 18 °C in June to August (peak 18.6 °C in July) and falls back to about 4 °C in December.

The last two printed lines matter. You can **ask an Axes what it contains**: `ax.get_lines()` returns the lines on it, `ax.get_title()` and `ax.get_ylabel()` return the texts. The exercise checks in this lesson inspect your Axes this way; they never look at the picture. The alt text (a short text alternative for readers who cannot see the image) is printed next to the figure, with the key numbers taken from the data.

### Step 4 -- a bar chart to compare categories
`ax.bar(labels, heights)` draws one bar per category. Bars suit a **comparison** between separate things (cities, products, groups). A line between two cities would suggest an order or a path from one to the other that does not exist.

```python
mean_temp = climate.groupby("city")["temp_c"].mean().round(1)
print(mean_temp)

fig, ax = plt.subplots(figsize=(4.8, 3.2))
ax.bar(mean_temp.index, mean_temp.values, color=[OKABE_ITO[0], OKABE_ITO[4]])
ax.set_title("Average temperature over the year")
ax.set_ylabel("Temperature (°C)")
plt.show()

print("bars:", len(ax.patches), "| heights:", [round(float(p.get_height()), 1) for p in ax.patches])
```

![Bar chart with two bars: Port Asha 27.7 °C and Toren 10.9 °C, the average temperature over the year. The Port Asha bar is orange, the Toren bar blue.](mean-temperature-bars.png)

```text
city
Port Asha    27.7
Toren        10.9
Name: temp_c, dtype: float64
bars: 2 | heights: [27.7, 10.9]
```

**Text description of the figure.** Two vertical bars, labelled Port Asha and Toren on the x-axis; the y-axis shows temperature in °C. Port Asha's bar (orange) reaches 27.7 °C, Toren's (blue) 10.9 °C. (Compare the heights as a difference, 16.8 °C, not as a ratio: 0 °C does not mean "no temperature".) The city names under the bars, not the colours, say which bar is which.

Each bar is a rectangle, called a **patch**; `ax.patches` lists them, and `get_height()` returns a bar's height. The pandas Series from `groupby` gives the labels (`.index`) and the heights (`.values`) in the same order. (`float(...)` only makes the numbers print plainly.)

### Step 5 -- a scatter plot for a relationship
`ax.scatter(x, y)` draws one dot per row. It suits a **relationship** between two numeric columns: does one go up when the other goes up?

```python
fig, ax = plt.subplots(figsize=(5.6, 3.4))
ax.scatter(trips["distance_km"], trips["minutes"], color=OKABE_ITO[4], alpha=0.7)
ax.set_title("Longer trips take longer")
ax.set_xlabel("Distance (km)")
ax.set_ylabel("Delivery time (minutes)")
plt.show()

print("Alt text: scatter plot of 80 deliveries; time rises with distance, from about",
      round(trips["minutes"].min()), "minutes for the shortest trips to about",
      round(trips["minutes"].max()), "minutes for the longest.")
```

![Scatter plot of 80 deliveries, distance in km on the x-axis and delivery time in minutes on the y-axis. The dots form a band that rises from the lower left (trips under 2 km, about 7 to 20 minutes) to the upper right (about 9 km, up to 47 minutes).](distance-time-scatter.png)

```text
Alt text: scatter plot of 80 deliveries; time rises with distance, from about 7 minutes for the shortest trips to about 47 minutes for the longest.
```

**Text description of the figure.** 80 blue dots. The x-axis is the distance (0.5 to 9 km), the y-axis the delivery time in minutes. The dots form a rising band: longer trips take longer. At each distance the times vary by about 10 to 20 minutes, so distance explains much, but not all, of the time. `alpha=0.7` makes each dot slightly transparent so that dots on top of each other show as darker spots.

### Step 6 -- histograms, bins, and two Axes side by side
`ax.hist(values, bins=...)` shows the **distribution** of one numeric column: it splits the number line into bins and draws a bar for the count in each (as in M03-L01). `plt.subplots(1, 2)` creates **one row with two Axes** and returns them as `axes`: `axes[0]` is the left one, `axes[1]` the right one. A `for` loop gives both the same labels. `fig.suptitle` puts a title over the whole figure, and `fig.tight_layout()` stops labels from overlapping.

```python
fig, axes = plt.subplots(1, 2, figsize=(8, 3.2))
axes[0].hist(trips["minutes"], bins=4, color=OKABE_ITO[1], edgecolor="black")
axes[0].set_title("4 bins")
axes[1].hist(trips["minutes"], bins=20, color=OKABE_ITO[1], edgecolor="black")
axes[1].set_title("20 bins")
for a in axes:
    a.set_xlabel("Delivery time (minutes)")
    a.set_ylabel("Number of deliveries")
fig.suptitle("The same 80 delivery times, two bin choices")
fig.tight_layout()
plt.show()

print("Axes in the figure:", len(fig.axes), "| bars per Axes:", len(axes[0].patches), "and", len(axes[1].patches))
```

![Two histograms side by side of the same 80 delivery times. Left, 4 bins: four wide bars of about 18, 23, 26 and 13 deliveries, a smooth hump. Right, 20 bins: many narrow bars between 2 and 8 deliveries high, with gaps and spikes.](bins-comparison.png)

```text
Axes in the figure: 2 | bars per Axes: 4 and 20
```

**Text description of the figure.** Left Axes, titled "4 bins": four wide bars covering 7 to 47 minutes, with about 18, 23, 26 and 13 deliveries, so the shape looks like one smooth hump. Right Axes, titled "20 bins": twenty narrow bars of up to 8 deliveries each, with an empty bin near 42 minutes and several spikes. Both use the same blue with black edges; both have the x-label "Delivery time (minutes)" and the y-label "Number of deliveries".

**The number of bins changes the shape you see.** Too few bins hide detail; too many show random spikes that mean little with only 80 values. There is no single right number: try a few, and do not read too much into small bumps. The figure also shows that `fig.axes` lists every Axes of the Figure, and each Axes has its own `patches`.

### Step 7 -- accessible by default
Some readers cannot tell certain colours apart, others print in greyscale or read a description instead of the image. Three habits make a chart work for everyone:

1. **Colours from a colour-blind-safe palette** (here `OKABE_ITO`), not a red-green pair.
2. **Never colour alone:** also vary the marker (circle, triangle, square) or the line style (`"-"` solid, `"--"` dashed, `":"` dotted), and label every series (legend or text next to it).
3. **A text description** (alt text) next to the chart, with the key numbers.

Here bicycle and scooter deliveries are two series. `ax.plot` with `linestyle="none"` draws only the markers (no connecting line, because the points are not in a time order). `label=` gives each series its name for `ax.legend()`.

```python
bike = trips[trips["vehicle"] == "bicycle"]
scooter = trips[trips["vehicle"] == "scooter"]

fig, ax = plt.subplots(figsize=(5.6, 3.4))
ax.plot(bike["distance_km"], bike["minutes"], linestyle="none", marker="o",
        color=OKABE_ITO[0], label="bicycle")
ax.plot(scooter["distance_km"], scooter["minutes"], linestyle="none", marker="^",
        color=OKABE_ITO[4], label="scooter")
ax.set_title("Bicycles take longer per km than scooters")
ax.set_xlabel("Distance (km)")
ax.set_ylabel("Delivery time (minutes)")
ax.legend(title="Vehicle")
plt.show()

alt_text = (f"Scatter plot of delivery time against distance for {len(bike)} bicycle trips (circles) "
            f"and {len(scooter)} scooter trips (triangles); at the same distance, bicycle trips usually take longer.")
print(alt_text)
print("markers:", [line.get_marker() for line in ax.get_lines()],
      "| labels:", [t.get_text() for t in ax.get_legend().get_texts()])
```

![Scatter plot of delivery time against distance with two series: bicycle trips as orange circles and scooter trips as blue triangles. Both rise with distance, but the circles lie higher; at 8 to 9 km bicycles take about 39 to 47 minutes and scooters about 32 to 34.](vehicle-scatter.png)

```text
Scatter plot of delivery time against distance for 56 bicycle trips (circles) and 24 scooter trips (triangles); at the same distance, bicycle trips usually take longer.
markers: ['o', '^'] | labels: ['bicycle', 'scooter']
```

**Text description of the figure.** The axes are the same as in Step 5. Orange circles (bicycles, 56 trips) and blue triangles (scooters, 24 trips) both rise from the lower left to the upper right. Above about 3 km the circles lie clearly higher than the triangles: at 8 to 9 km, bicycle trips take about 39 to 47 minutes and scooter trips about 32 to 34. The legend, titled "Vehicle", names both shapes.

In greyscale you can still tell circles from triangles, and the legend says which is which. The alt text is built with an f-string from the data, so its numbers stay correct.

### Step 8 -- choosing a chart
Start from the **question**, not from the chart you like:

| Question | Chart | Matplotlib |
|---|---|---|
| How does a value change over time? (trend) | line | `ax.plot(x, y)` |
| Which category is larger? (comparison) | bar | `ax.bar(labels, heights)` |
| Does one number go up with another? (relationship) | scatter | `ax.scatter(x, y)` |
| How are the values of one column spread out? (distribution) | histogram | `ax.hist(values, bins=...)` |

When two related questions belong together, put the two charts **side by side** with `plt.subplots(1, 2)`, as in Step 6. pandas also has a shortcut, `df.plot(...)`, that calls Matplotlib for you and returns an Axes; everything in this lesson (titles, labels, legends) works on that Axes too.

## Exercises
Do these in the notebook (option 3 above): the in-browser runner is not available for this lesson. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it. The checks look at the objects behind your figure (its lines, bars, titles and labels), not at the picture.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: run the setup cell (the first code cell) and your own cell first. When your answer is right, the check prints `Correct!`.

### Warm-up
**Two cities, two lines.** On the Axes created in the starter cell, draw the monthly temperatures of **both** cities in `climate` as two lines. Add a title, the x-label `Month`, the y-label `Temperature (°C)` and a legend that names the two cities. Make the lines differ by more than colour (Step 7). The check counts the lines and tests their values, the title, the °C unit and the legend entries.

### Practice
**Rainfall bars and a passenger histogram.**

1. Compute `rain_total`: the total rainfall (the sum of `rain_mm`) of each city over the year.
2. In one figure with two Axes side by side: draw a bar chart of `rain_total` on `axes[0]`, and a histogram of `metro["passengers"]` with **10 bins** on `axes[1]`. Give each Axes a title and a y-label, with the unit mm on the rainfall chart.

The check tests that the figure has two Axes, that the left one has one bar per city with the right heights, and that the right one has 10 bins that count all 30 days. Before you look at your histogram, think: why does a histogram suit the 30 daily counts, and bars the two cities? Then look at the histogram: what do the two separate groups of bars tell you about the station? (The challenge shows the answer as a chart.)

<details><summary>Show answer</summary>

The 30 counts are many values of one number column, so a histogram shows how they are spread; the two cities are separate categories with one total each, so bars compare them. The two groups of bars in the histogram are weekdays (busy) and weekends (quiet).

</details>

### Challenge
**Weekdays against weekends.** Complete the function `plot_weekday_weekend(df)`. It receives a table like `metro` (columns `day`, `passengers`, `is_weekend`) and must:

- draw passengers against day as **two series** with `ax.plot`, one for weekdays and one for weekends,
- give the two series two **different colours from `OKABE_ITO`** and two **different markers**, each with a label, and add a legend,
- add a title and both axis labels,
- return `fig, ax`.

Use the `df` argument inside the function, not the global `metro`: the check also calls your function with a small table of its own. Then write `alt_text`: one sentence that describes the chart and includes the **mean number of passengers on weekdays and on weekends**, each rounded to whole passengers. Compute the means from `metro` with a mask; do not type them. The check tests the two series (values, markers, colours), the legend and labels, and that both rounded means appear in your alt text.

## Common mistakes

### Mixing `plt.plot` and `ax.plot`
**What happens:** with two Axes in a figure, a line or a title ends up on the wrong plot, or a new empty figure appears. **Why:** `plt.plot` and `plt.title` act on whichever Axes pyplot thinks is "current", which is usually the last one created. **Fix:** create the plots with `fig, ax = plt.subplots()` (or `fig, axes = plt.subplots(1, 2)`) and always call methods on the Axes you mean: `axes[0].bar(...)`, `axes[1].set_title(...)`.

### Thinking a chart is finished when it appears
**What happens:** the reader sees two lines and numbers from 3 to 30, but not what they measure, in which unit, or which line is which city. **Why:** Matplotlib draws what you give it; it does not know what the numbers mean. **Fix:** every chart gets a title, axis labels with units (`"Temperature (°C)"`, `"Rainfall (mm)"`) and, with several series, a legend or direct labels. Then write the alt text.

### Using a line chart for unordered categories
**What happens:** a line connects "Port Asha" to "Toren", or one product to the next, as if there were a trend between them. **Why:** a line implies an order, usually time. **Fix:** use bars to compare categories. Use lines for values in a meaningful order, such as months or days.

### Relying on red versus green
**What happens:** two series in red and green look the same to many readers with a colour-vision deficiency, and in a greyscale print. **Why:** difficulty telling red from green is the most common form of colour-vision deficiency (the Matplotlib colormaps page in "Go deeper" says so). **Fix:** take colours from a colour-blind-safe palette (Okabe-Ito, `tableau-colorblind10`), and also vary the marker or line style and label each series.

### Expecting the same histogram whatever the bins
**What happens:** one histogram looks like a smooth hump, another of the same data like a spiky comb, and you draw different conclusions. **Why:** the number of bins decides how the values are grouped (Step 6). **Fix:** try a few bin counts (`bins=5`, `10`, `20`), describe only patterns that stay visible in all of them, and say which bins you used.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** After `fig, axes = plt.subplots(1, 2)`, which call draws a line on the second (right-hand) plot?

- **A.** `plt.plot(x, y)`
- **B.** `axes[1].plot(x, y)`
- **C.** `axes[2].plot(x, y)`
- **D.** `fig.plot(x, y)`

<details><summary>Show answer</summary>

**Answer:** B. `axes[1].plot(x, y)`

`axes` holds the two Axes; counting starts at 0, so the right-hand one is `axes[1]`. `plt.plot` draws on whichever Axes pyplot thinks is current, which is easy to get wrong. `axes[2]` does not exist (IndexError), and a Figure has no `plot` method.

</details>

**Question 2.** Which chart type best answers "How did a shop's monthly sales change over one year?"

- **A.** A line chart with the months in order on the x-axis
- **B.** A histogram of the 12 monthly sales values
- **C.** A scatter plot of sales against the shop's name
- **D.** A bar chart with the months sorted from highest to lowest sales

<details><summary>Show answer</summary>

**Answer:** A. A line chart with the months in order on the x-axis

The question is about a trend over time, and a line connects values in their time order. A histogram shows how the values are distributed but loses the order of the months. Sorting the bars by size also destroys the time order.

</details>

**Question 3.** Two lines on a chart are drawn in red and green, the same style otherwise. Which change makes them distinguishable for readers who cannot tell these colours apart?

- **A.** Make both lines thicker
- **B.** Give the lines different line styles or markers, use colours from a colour-blind-safe palette, and label each line
- **C.** Add a background grid
- **D.** Use a brighter red and a brighter green

<details><summary>Show answer</summary>

**Answer:** B. Give the lines different line styles or markers, use colours from a colour-blind-safe palette, and label each line

Never let colour carry the information alone. A different line style (solid, dashed) or marker (circle, triangle) still works in greyscale, a palette such as Okabe-Ito avoids colour pairs that are hard to tell apart, and labels say which line is which. Thicker lines, grids or brighter colours do not separate red from green.

</details>

**Question 4.** What does this code print?

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.bar(["A", "B", "C"], [1, 2, 3])
print(len(ax.patches))
```

<details><summary>Show answer</summary>

**Answer:** `3`

`ax.bar` draws one rectangle (a patch) per category, so three categories give three patches. (`matplotlib.use("Agg")` only chooses a backend that draws without a screen.)

</details>

**Question 5.** A chart shows two lines (two cities). Its title is "Temperature", the x-label is "Month" and the y-label is "Temperature". What is missing?

- **A.** Nothing; the chart is complete
- **B.** A unit on the y-axis (for example °C) and a legend that says which line is which city
- **C.** A second title
- **D.** Grid lines and a thicker frame

<details><summary>Show answer</summary>

**Answer:** B. A unit on the y-axis (for example °C) and a legend that says which line is which city

Without a unit the reader cannot tell 30 °C from 30 °F, and without a legend (or direct labels) the two lines cannot be told apart. Grid lines and frames are optional decoration.

</details>


## Go deeper
- [Matplotlib documentation: Quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html) -- Matplotlib Development Team; free public documentation, no account needed; covered by the Matplotlib License (a permissive, PSF-style licence), and we only link to it. Explains the parts of a Figure, the explicit `fig, ax` style used in this lesson and the pyplot style, and styling lines and markers. Good for a second explanation of Steps 2 to 6.
- [Matplotlib documentation: Pyplot tutorial](https://matplotlib.org/stable/tutorials/pyplot.html) -- Matplotlib Development Team; free public documentation under the Matplotlib License. Introduces the shorter `plt.plot` style that you will see in many examples online, so you can recognise it and translate it into the `ax` style.
- [Matplotlib documentation: Choosing Colormaps in Matplotlib](https://matplotlib.org/stable/users/explain/colors/colormaps.html) -- Matplotlib Development Team; free public documentation under the Matplotlib License. About colour *maps* (smooth colour scales for numbers, used in later lessons), with a section on colour-vision deficiency. More advanced than this lesson; read the introduction and the colour-vision section.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
