# Figures and tables

Code

Published

Last modified: 2027-01-02 04:21:27 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

This chapter gives the rules for the figures and tables of any document, such as a paper, a report, a talk, or a set of lecture notes. They cover five subjects:

- when to draw a figure, and where to place it;
- how to draw a figure that a reader can check without the text;
- how to write labels and captions;
- how to combine panels, and when to draw a graph in three dimensions;
- how to arrange the columns and the numbers of a table.

The [Illustrating teaching materials](../chapters/teaching-illustrations.llms.md) chapter adds rules for lecture notes, and the [Preparing a manuscript for submission](../chapters/manuscript-submission.llms.md) chapter adds rules for a manuscript that you submit to a journal.

# 1 Show the result in a figure

A figure often shows a pattern, an outlier or a comparison faster and more reliably than a sentence or a table can describe it. So when a result can be drawn, draw it, and use the text to point the reader to what the figure shows.

- Show the data before summarizing them. Summary statistics can hide structure that a plot of the data reveals.
- Put the key result of each section in a figure, and write the section’s text around that figure.
- Make the figure show the comparison the text claims, with the groups, fitted curve or interval on the same axes.
- Say in the text what to look at in the figure.
- Use a table instead when readers need exact values to look up or compute with.

> **NOTE:**
>
> **Example 1 (Four datasets with the same summaries)** Anscombe ([1973](#ref-anscombe1973)) constructed four small datasets of $(x, y)$ pairs ([Wikipedia: Anscombe’s quartet](https://en.wikipedia.org/wiki/Anscombe%27s_quartet)). All four have the same mean of $x$ (9), the same mean of $y$ (7.5), the same correlation (0.82 to two decimal places) and the same least-squares line, with slope 0.5. A table of these summaries cannot tell the datasets apart. A scatterplot of each can, as [Figure 1](#fig-anscombe) shows:
>
> - Dataset 1 is roughly linear, with scatter.
> - Dataset 2 follows a smooth curve.
> - Dataset 3 is an exact line with a single outlier.
> - Dataset 4 has the same x-coordinate in all but one of its pairs.
>
> [![Four scatterplots of 11 points each, on the same axes, with the same rising line. In dataset 1, the points scatter around the line. In dataset 2, they follow an arch that rises, peaks, and then falls slightly. In dataset 3, ten points lie on a slightly flatter line and one lies far above it. In dataset 4, ten points share x = 8 and one lies at x = 19, on the line.](figures-and-tables_files/figure-html/fig-anscombe-1.png)](figures-and-tables_files/figure-html/fig-anscombe-1.png "Figure 1: Four datasets with the same means, correlation, and least-squares line look nothing alike. Each panel plots one of Anscombe’s datasets, with its fitted line in orange.")
>
> Figure 1: Four datasets with the same means, correlation, and least-squares line look nothing alike. Each panel plots one of Anscombe’s datasets, with its fitted line in orange.

# 2 Place each figure and table near its text

In a reading copy (a website, a preprint, or a draft circulated to coauthors), place figures and tables near the relevant text that describes them. A journal submission often needs a different layout (see the [Manuscript layout for journal submission](../chapters/manuscript-submission.llms.md#sec-submission-layout) section). Either way, number figures and tables sequentially and reference them in the text before they appear.

Each figure and table should have a clear, informative caption that allows readers to understand it without reading the main text.

# 3 Scientific figures

Include a figure wherever one helps a reader see a definition, an example, or a result. Draw a graph for a relationship between quantities, a diagram for a structure or a process, and a plot of the data for a fitted model or an estimate. Add figures to new work as you write it, and add them to existing chapters that lack them. On a website or slide deck, draw a graph as an interactive [plotly](https://plotly.com/r/) figure where feasible, and as a 3D plotly figure where a third dimension shows the idea, such as a surface over two parameters. In static formats, such as PDF, Word, and PowerPoint, still render every 3D plot and other interactive figure, as a noninteractive version of it (Ezra, 2026-11-10). A note that sends readers to the HTML version does not replace the figure.

When a definition or example graphs a model whose parameters are chosen rather than fitted to data, such as a density function with a given mean and covariance, make the graph interactive in HTML output, slide decks included (Ezra, 2026-11-10). Give each parameter a slider, a numeric entry box, or both, and redraw the graph as the reader changes them. Start each control at the value the text uses, so the prose about that value describes the graph as it first appears, and in static formats draw the graph at those starting values. A graph of a model fitted to data stays fixed, because its parameters come from the data. In Quarto, build the graph with [Observable JS](https://quarto.org/docs/interactive/ojs/) cells, which run in both the website and the slides:

- Make a slider with a numeric box beside it with `Inputs.range`, and a numeric box alone with `Inputs.number`.
- Draw a 2D graph with [Observable Plot](https://observablehq.com/plot/), and a 3D surface with [plotly.js](https://plotly.com/javascript/3d-surface-plots/).
- Put the cells in a `.content-visible when-format="html"` div.
- Draw the static version with an R chunk that runs only outside HTML output.

Give every figure alt text, a numbered caption, and a code chunk that comments what the code does and why.

Open each caption with a sentence that says what the figure or table shows, so a reader who sees only the figure or table learns its point without following a link. A cross-reference to the example or section that the figure or table illustrates may support that sentence, either after the sentence or in parentheses within the sentence, but the cross-reference never replaces the sentence. Two captions for the same figure show the difference:

- Pointer only: “The symmetry of `@exm-x`.” The reader learns nothing until following the link.
- Self-contained: “The logistic function at $-2$ is as high as $1$ minus its value at $2$ (`@exm-x`).” The reader learns the point at once.

A caption does not rely on another figure’s caption (Ezra, 2026-11-03): do not describe a figure as “the surface of `@fig-x`” or “the same paths as `@fig-x`”. State what this figure shows, as if it were the only figure on the page. A figure that adds a view of another, such as a surface for a contour plot, gets a caption that names its own quantities and its own point.

Lead with a well-labeled figure or table instead of a long paragraph that describes a pipeline or compares groups. Use a diagram for a conceptual model, such as a directed acyclic graph (DAG), and for a process, such as a participant flow (CONSORT) diagram or a workflow schematic. Let the text interpret what the figure shows instead of listing every number the reader can already see in it. Give the key estimates in the text and point to the figure for the rest.

A clear figure lets a reader check a result without help from the text. Before you share a figure:

- Label the x-axis and y-axis clearly. Name each quantity in plain words, and add its symbol only as an option: “Probability, $\prob$” and “Log-odds, $\logodds$”, not “$\prob$” or “$\logodds$” alone, and not “f(x)” or “x1”. A reader should not have to look up a symbol to know what an axis shows. Wrap a long y-axis title onto two lines so that it stays horizontal and readable, rather than rotating it or shortening it to a symbol.

- Plot a quantity that depends on another variable against that variable (Ezra, 2026-12-24). A conditional mean, a [fitted value](../chapters/functions-variables.llms.md#def-fitted-value), or a predicted probability is a function of its input, so put the input on an axis, or on facets or colors when it takes only a few values. A strip plot or histogram of the values alone hides which input produced each value and what shape the dependence has. When the figure also shows the outcome, as in a conditional mean beside the observed outcomes, plot both against the same input. Such a figure still shows that the conditional mean varies less than the outcome, so comparing their spreads is no reason to drop the input. When a model has more inputs than a figure can show, plot against the input that the text discusses, or use a diagnostic plot, such as fitted against observed values. A plot with one axis fits only a quantity whose dependence on its input is not the point, as in a histogram of residuals.

  - **Writer**: for each quantity a figure plots, name the variables it depends on. Then check that each one the text discusses appears on an axis, a facet, or a legend.
  - **Reviewer**: read the rendered figure, its caption, and the text that cites the figure. Report each plotted quantity whose dependence on a variable the caption or that text discusses does not appear in the figure.

- Use panel labels when a figure has several subplots.

- Include enough tick marks and tick labels.

- Put the ticks in the original measurement scale of each variable, however the model is parametrized and the axis is spaced. If a fit uses scaled or standardized values, place the ticks at round original values and label them with those, so a horsepower axis reads 0, 100, 200, and 300, not 0 to 1. Report numbers such as an error in the response’s units too.

- Print tick labels as plain or comma-separated numbers, such as 0.001 or 10,000, not in [scientific notation](../chapters/reporting-statistics.llms.md#def-scientific-notation). A logarithmic axis is fine. Only the label format matters, so write 1, 10, 100 and 1,000, not 1e+00 through 1e+03. When the numbers are huge or tiny, rescale the units and say so in the axis title, such as “dollars (millions)”.

- Use a pseudo-log axis when the data include zero or negative values that a logarithmic axis cannot show. A pseudo-log axis is [linear](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-linear-function) near zero and logarithmic far from zero, so every real number has a position. The `transform_pseudo_log()` [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the R package [scales](https://scales.r-lib.org/reference/transform_log.html) maps a value $x$ to $\operatorname{asinh}\paren{x / (2 \sigma)}$ divided by the natural logarithm of its `base`, and the argument $\sigma$ (`sigma`) sets the width of the linear part around zero. Pass it to a ggplot2 scale, as in `scale_y_continuous(transform = scales::transform_pseudo_log(sigma = 0.1))`. Say in the axis title or the caption that the axis is pseudo-log.

- Use font sizes that are easy to read without dominating the plot.

- Use colorblind-friendly palettes (see [ColorBrewer](http://colorbrewer2.org/) or [iwanthue](https://medialab.github.io/iwanthue/)). Pair color with shape or line type, so that color is never the only way to tell groups apart. This matters most with more than 3 or 4 groups, because even a colorblind-friendly palette then has pairs of colors that are close together.

- Define colors, shapes, and line types in a legend. The rule holds for every figure, diagrams included: when a flowchart or topic map draws dashed and solid arrows, colors its boxes, or sets some boxes in bold, say what each style means on the figure or in its caption. A key on another page does not count, because a reader who finds the figure by itself never sees it. When code writes the figure, write the key from the same data, so a new style cannot appear without its meaning.

  - **Writer**: list each style the figure uses (line type, color, weight, and shape). Then check that the legend or caption names each one.
  - **Reviewer**: read only the rendered figure and its caption. Report each style you cannot decode from those two.

  [gha#2568](https://github.com/Morrison-Lab/gha/issues/2568) proposes a [Morrison-Lab/gha](https://github.com/Morrison-Lab/gha) check that flags a Mermaid diagram that draws a styled encoding with no key beside it.

- Put the plot’s legend (the key to colors, shapes and line types) at the bottom of the plot, unless you have a reason to put it elsewhere. A bottom legend leaves the full plot width for the data and gives every figure the same layout.

- In R, draw the static version of a figure with [ggplot2](https://ggplot2.tidyverse.org/), and the interactive version with plotly as described in [Section 3](#sec-scientific-figures). [Present R results with modern packages](../chapters/teaching-code.llms.md#present-r-results-with-modern-packages) gives the reasons.

- Draw a tree (a parse tree, decision tree, dendrogram, or any other hierarchy) as a diagram figure, not only as nested bullets. A nested list hides how the branches relate and makes a reader count indentation to find a node’s parent. Keep the list too when it adds information the diagram lacks. Draw the diagram from the tree’s data and fill leaves and internal nodes differently, with the legend at the bottom. Wrap the diagram in a `#fig-` div with a caption, and set alt text that reads out the structure with `fig-alt`. The [Morrison-Lab/gha](https://github.com/Morrison-Lab/gha) check `check-tree-lists` flags a pull request that adds a definition, example, or other labeled div that mentions a tree, holds a list nested three or more levels deep, and has no figure; a `<!-- no-tree-figure: reason -->` comment inside the div exempts it.

- Minimize abbreviations in labels and legends.

- Use transparency to show overlapping data.

- Show measures of precision, such as 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval)s.

For more:

- Ten Simple Rules for Better Figures ([Rougier et al. 2014](#ref-rougier2014))
- [Fundamentals of Data Visualization](https://clauswilke.com/dataviz/) by Claus Wilke - a free online book on choosing the kind of figure, the colors, and the layout for a set of data
- [Tufte CSS](https://edwardtufte.github.io/tufte-css/) - style HTML articles like Edward Tufte’s books and handouts, with sidenotes, typography, and tight integration of graphics with text

## 3.1 Draw only the layers that the message needs

Most graphs are built from layers on the same axes, such as dots, a line, a shaded band, or text that marks a value. Each layer adds something to look at and something to explain. So draw a layer only when it shows part of the figure’s message that no other layer shows. The axes, their labels, and the key are not layers in this sense, because the reader needs them to read every layer. Rougier et al. ([2014](#ref-rougier2014), rule 8) call visual elements that do not improve the message “chartjunk”, and Strunk compares a needless word to an unnecessary line in a drawing ([Strunk 1920](#ref-strunk1920elements), rule 13).

To decide what to draw:

1.  State the figure’s message in one sentence.
2.  For each layer, say what the reader learns from it.
3.  Compare that with the message, and with what the other layers show.

Leave a layer out in two cases:

- **It repeats another layer.** A reader who looks for a meaningful difference between the two layers finds none.
- **It is about something else.** One sign is a layer that needs several sentences of caption, when none of those sentences is about the figure’s message. If the reader needs that other subject, give it a figure of its own.

Saying what a layer means, in [the key](#key-every-encoding) or in the caption, does not show that the figure needs the layer.

Some layers look like repeats and are not:

- **[Data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) under the line of a [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model):** the dots [show the data](#sec-show-in-a-figure), and the line shows the model’s [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value)s.
- **A [confidence band](https://en.wikipedia.org/wiki/Confidence_and_prediction_bands) around a line:** the band shows how precise the line is.
- **Simulated values beside exact ones:** both belong in a figure whose message is how close the simulation comes.

A line type, a shape, or a direct label that repeats what a color says is a second cue, not a second layer. Keep it, because it helps a reader who cannot tell the colors apart.

Writers and reviewers ask the same question of each layer in the rendered figure: what does this layer show that the reader would miss without it?

> **NOTE:**
>
> **Example 2 (Exact values, with and without simulated ones)**  
>
> The message of [Figure 2](#fig-needed-layers) is that a [polynomial](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial) model of higher [degree](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-degree) has less [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [bias](https://morrison-lab.github.io/lds/chapters/bias-variance.html#def-bias) and more [variance](https://morrison-lab.github.io/lds/chapters/bias-variance.html#def-variance). The [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) are simulated, because the bias can be computed only when the true mean of the [outcome](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome) is known. A draft of a figure in lds had the fault that the first panel shows (lds#4556).
>
> - ❌ The first panel draws the exact values as lines, and [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate)s from 200 simulated [training set](https://morrison-lab.github.io/lds/chapters/first-model.html#def-training-set)s as dots. Most dots lie on or near their lines, so they show nothing new. Only the dots for the squared bias at degrees 5 and 6 lie far above their line. The caption would need several more sentences to say why: the average of 200 [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model)s misses the [average fit](https://morrison-lab.github.io/lds/chapters/bias-variance.html#def-average-fit) over all training sets by a [random](https://morrison-lab.github.io/pds/notation.html#def-random) amount, and squaring that amount adds, on average, 1/200 of the variance to the estimate of the squared bias. Those sentences are about the simulation, not about the degree.
> - ✅ The second panel draws only the lines. The reader sees the squared bias fall and the variance rise.
>
> [![Line chart with a logarithmic vertical axis and degrees 0 to 6. The line for the squared bias falls from about 0.4 to about 0.000002, and the line for the variance rises from 0.001 to about 0.007. Dots lie on or near both lines, except at degrees 5 and 6, where the dots for the squared bias are far above their line, at more than 10 times its value.](figures-and-tables_files/figure-html/fig-needed-layers-1.png)](figures-and-tables_files/figure-html/fig-needed-layers-1.png "Figure 2 (a): ❌ Exact and simulated values.")
>
> \(a\) ❌ Exact and simulated values.
>
> [![Line chart of the same two lines on the same axes, with no dots.](figures-and-tables_files/figure-html/fig-needed-layers-2.png)](figures-and-tables_files/figure-html/fig-needed-layers-2.png "Figure 2 (b): ✅ Exact values only.")
>
> \(b\) ✅ Exact values only.
>
> Figure 2: The lines alone show that the squared bias falls and the variance rises as the degree of a polynomial model rises, and the dots add nothing to that message. Each model is fitted by [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) to 10 [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s, and each value is an average over 61 evenly spaced [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input)s. Lines are exact values, and the dots in the first panel are estimates from 200 simulated training sets.

## 3.2 Match sizes on the page to the numbers

A figure can mislead even when its title, tick marks, and labels are all correct ([Rougier et al. 2014](#ref-rougier2014), rule 7), because readers compare the lengths, areas, and positions that they see. Make those match the numbers:

- **Include zero on the axis of every [ratio variable](https://en.wikipedia.org/wiki/Level_of_measurement#Ratio_scale)**, which is a variable whose zero means none of the quantity, such as a weight, a count, or a rate. The rule holds for bars, lines, and dots alike, and it matters most for bars, whose length stands for the value. A logarithmic axis cannot show zero, and a variable such as the calendar year has no true zero, so the rule does not apply to them.
- **Plot a small difference itself.** Show it with its [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), instead of cutting the axis to make the difference look larger.
- **Give panels that the reader compares the same axis limits.** Software that fits each panel’s limits to its own data can make a small change in one panel look like a large change in another. The [Combine panels with Quarto layout or in code](#sec-combine-panels) section shows how to share an axis.
- **Scale a circle’s area, not its radius, by the value** ([Rougier et al. 2014](#ref-rougier2014), rule 7). A circle with twice the radius has four times the area. In ggplot2, use `scale_size_area()`, which also gives a value of zero no area.
- **Do not use a pie chart when the reader must compare the parts** ([Rougier et al. 2014](#ref-rougier2014), rule 7). Use bars or dots on one axis instead.

> **NOTE:**
>
> **Example 3 (The same two means on two axes)**  
>
> [Figure 3](#fig-misleading-scales) uses the [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html) of the R package MASS. The mean birth weight was 3,056 g for the 115 mothers who did not smoke during pregnancy and 2,772 g for the 74 mothers who did.
>
> - ❌ The axis of the first panel starts at 2,700 g, so one bar stands for 356 g and the other for 72 g, and the first looks 5 times as large.
> - ✅ The axis of the second panel starts at 0 g, so the first bar is 1.1 times as long as the second, which is the ratio of the two means.
>
> The second panel repairs only the axis. A paper should also plot the difference of 284 g with its [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), as the second rule above says.
>
> [![Bar chart of mean birth weight on an axis from 2,700 to 3,100 grams. The bar for mothers who did not smoke is about 5 times as tall as the bar for mothers who smoked.](figures-and-tables_files/figure-html/fig-misleading-scales-1.png)](figures-and-tables_files/figure-html/fig-misleading-scales-1.png "Figure 3 (a): ❌ The axis starts at 2,700 g.")
>
> \(a\) ❌ The axis starts at 2,700 g.
>
> [![Bar chart of the same two means on an axis from 0 to 3,100 grams. The two bars are almost the same height, at 3,056 and 2,772 grams.](figures-and-tables_files/figure-html/fig-misleading-scales-2.png)](figures-and-tables_files/figure-html/fig-misleading-scales-2.png "Figure 3 (b): ✅ The axis starts at 0 g.")
>
> \(b\) ✅ The axis starts at 0 g.
>
> Figure 3: A cut axis makes a 10% difference in mean birth weight look like a fivefold one. Both panels show the same two means, by whether the mother smoked during pregnancy.

## 3.3 Match the color map to the data

A figure that shows data by color needs a rule that turns each value into a color. The wrong rule can hide a pattern or suggest one that the data do not have. So choose the rule by the kind of data ([Rougier et al. 2014](#ref-rougier2014), rule 6).

> **NOTE:**
>
> **Definition 1 (Color map)** A **color map** is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that takes a data value and returns a color.

> **NOTE:**
>
> **Definition 2 (Sequential color map)** A **sequential color map** is a [color map](#def-color-map) whose lightness changes steadily in one direction, so a higher value is always lighter, or always darker.

> **NOTE:**
>
> **Example 4 (One volcano in two color maps)** [Figure 4](#fig-sequential-map) draws the [`volcano` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/volcano.html) in R, which give the height of the ground on a grid over the Maunga Whau volcano in Auckland. In the rainbow map, the brightest colors mark ground partway up, and the highest ground is darker. In the sequential map, lighter always means higher, so the lightest area is the highest part of the crater’s rim.
>
> [![Map of the volcano in rainbow colors. Low ground is red and orange, the sides pass through yellow, green, and light blue, and the rim is dark blue and purple, with magenta at its highest part. The crater floor is light blue-green.](figures-and-tables_files/figure-html/fig-sequential-map-1.png)](figures-and-tables_files/figure-html/fig-sequential-map-1.png "Figure 4 (a): ❌ Rainbow map.")
>
> \(a\) ❌ Rainbow map.
>
> [![Map of the volcano in colors from dark purple to light yellow. Lightness rises steadily from the low ground to the rim. The crater floor is darker than the rim around it.](figures-and-tables_files/figure-html/fig-sequential-map-2.png)](figures-and-tables_files/figure-html/fig-sequential-map-2.png "Figure 4 (b): ✅ Sequential map.")
>
> \(b\) ✅ Sequential map.
>
> Figure 4: A sequential color map shows at a glance which ground is higher, and a rainbow map makes the reader check the key. Both panels show the height of the Maunga Whau volcano on the same grid.

Use a [sequential color map](#def-sequential-map) for values that run from low to high.

In ggplot2, `scale_fill_viridis_c()` uses a sequential color map.

Avoid the classic rainbow map for such values. Its lightness rises and falls along the scale, so some equal steps in the data look large and others are hard to see. Ware et al. ([2023](#ref-ware2023rainbow)) agree that the classic rainbow maps have this fault. They argue that a well-designed rainbow map is still useful for reading a value from the key.

> **NOTE:**
>
> **Definition 3 (Diverging color map)** A **diverging color map** is a [color map](#def-color-map) whose lightness changes steadily in one direction up to a midpoint and in the other direction after it, with a different hue on each side.

> **NOTE:**
>
> **Example 5 (Months warmer or colder than usual)** [Figure 5](#fig-diverging-map) uses the [`nottem` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/nottem.html) in R, the average air temperature at Nottingham Castle in each month from 1920 to 1939. Each cell shows the temperature minus the 20-year mean for that month, so zero means a usual month, and zero has the neutral color.
>
> [![Grid with one row per month and one column per year from 1920 to 1939. Warmer months are red, colder months are blue, and months near the mean are white. February 1929 is the darkest blue cell.](figures-and-tables_files/figure-html/fig-diverging-map-1.png)](figures-and-tables_files/figure-html/fig-diverging-map-1.png "Figure 5: A diverging color map separates the months that were warmer than usual from the months that were colder. Each cell is the temperature at Nottingham Castle minus the 1920 to 1939 mean for that month.")
>
> Figure 5: A diverging color map separates the months that were warmer than usual from the months that were colder. Each cell is the temperature at Nottingham Castle minus the 1920 to 1939 mean for that month.

Use a [diverging color map](#def-diverging-map) for values on both sides of a meaningful midpoint, such as gains and losses. In ggplot2, `scale_fill_gradient2(midpoint = 0)` is one. Put its neutral color at the midpoint, not halfway between the smallest and largest values.

> **NOTE:**
>
> **Definition 4 (Qualitative color map)** A **qualitative color map** is a [color map](#def-color-map) that gives each category its own hue and suggests no order among the categories.

> **NOTE:**
>
> **Example 6 (Chicks on four diets)** [Figure 6](#fig-qualitative-map) uses the [`ChickWeight` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ChickWeight.html) in R, the weights of chicks on four diets from hatching to day 21. The diets have no order, so each has its own hue and its own line type.
>
> [![Line chart of mean chick weight in grams against days since hatching, from 0 to 21, with one line per diet. Each line has its own color and line type. All start near 40 grams. Diet 3 ends highest and diet 1 ends lowest.](figures-and-tables_files/figure-html/fig-qualitative-map-1.png)](figures-and-tables_files/figure-html/fig-qualitative-map-1.png "Figure 6: A qualitative color map tells the four diets apart without ranking them, and line type repeats the cue. Each line is the mean weight of the chicks on one diet that were weighed that day.")
>
> Figure 6: A qualitative color map tells the four diets apart without ranking them, and line type repeats the cue. Each line is the mean weight of the chicks on one diet that were weighed that day.

Use a [qualitative color map](#def-qualitative-map) for categories with no order.

In ggplot2, `scale_color_brewer(palette = "Dark2")` uses a qualitative color map. Always add a second cue, such as a shape, a line type, or a direct label, because some pairs of colors are hard to tell apart.

# 4 Writing labels and captions

## 4.1 Label variables in plain words

A figure or table is read by people, not by the code that made it. Replace every variable name from the data with a label a reader understands:

- turn underscores and other code punctuation into spaces;
- use ordinary capitalization;
- spell out abbreviations and acronyms where space allows;
- give the unit of every measured quantity, in parentheses;
- relabel category levels the same way, including legend entries.

Use the same label for a variable in every figure, table and paragraph, so a reader can match them up.

> **NOTE:**
>
> **Example 7 (Relabeling axes and a legend)**  
>
> > ❌ x-axis `age_yrs`, y-axis `sbp`, legend `trt_grp`: `ctrl`, `tx`
> >
> > ✅ x-axis “Age (years)”, y-axis “Systolic blood pressure (mm Hg)”, legend “Treatment group”: “Control”, “Treatment”
>
> In R with `ggplot2`, set the axis and legend titles with `labs()`, and recode the category levels before plotting, for example with `forcats::fct_recode()`.

## 4.2 Show each variable’s role in a figure of a model

A model uses some variables to predict another. A reader who sees only a figure of the model cannot tell from the names which variable is which (Ezra, 2026-12-30). So show what each variable and each line does:

- State each variable’s role in its axis title, or in a label on the figure: “Input: weight (pounds)”, not “Weight (pounds)”.
- Draw a [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule)’s decision boundary, the line where its [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) changes from one class to another, in a style that no other line in the figure uses.
- Label the boundary with the class that the model predicts on each side.

A line at a boundary and a line that marks a value of the outcome do different jobs. When both have the same style, the reader has to work out from the text which one is the boundary.

> **NOTE:**
>
> **Example 8 (Predicting a day with high ozone)**  
>
> [Figure 7](#fig-variable-roles) uses R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html) ([Chambers et al. 1983](#ref-chambers1983graphical)). A day has high ozone when its ozone is above the median of the measured days. The [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) predicts high ozone when the day’s highest temperature is above the median temperature. Panel (a) gives the two medians the same dashed line and does not say which variable predicts the other. Panel (b) labels the input and the output, draws the decision boundary as a solid line, and says what the classifier predicts on each side of it.
>
> [![Scatterplot of ozone against temperature, with ozone rising as temperature rises. A vertical and a horizontal dashed line look the same. The axis titles give only the names and the units.](figures-and-tables_files/figure-html/fig-variable-roles-1.png)](figures-and-tables_files/figure-html/fig-variable-roles-1.png "Figure 7 (a): ❌ Two dashed lines and no roles.")
>
> \(a\) ❌ Two dashed lines and no roles.
>
> [![The same scatterplot. A solid vertical line at 79 degrees has "predicts low" on its left and "predicts high" on its right. A dashed horizontal line is labeled as the median ozone. The axis titles say that temperature is the input and that ozone sets the output.](figures-and-tables_files/figure-html/fig-variable-roles-2.png)](figures-and-tables_files/figure-html/fig-variable-roles-2.png "Figure 7 (b): ✅ Roles and a labeled boundary.")
>
> \(b\) ✅ Roles and a labeled boundary.
>
> Figure 7: Only panel (b) says which variable is the input, which line is the classifier’s decision boundary, and what the classifier predicts on each side. Each point is one of the 116 days from May to September 1973 with an ozone measurement in New York.

A figure of a [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) with a numeric outcome has no decision boundary, and the first rule still applies to its axes. No check can tell which variable a model predicts from the code of a figure, so a reviewer reads the rendered figure for the roles and for the label on each side of the boundary.

## 4.3 Captions are captions, not headings

Give every figure and table a numbered caption, including those in the supplementary material. A table without a caption is incomplete, even when its contents are correct.

Attach each caption to its figure or table with your writing tool’s caption feature (in Quarto, the last line of a `#fig-` or `#tbl-` div), not as a section heading.

**Poor caption**: a section heading that reads “Supplementary Figure S43: Distribution of follow-up time”, placed above the figure

**Better caption**: “Distribution of follow-up time”, written as a caption attached to the figure, with its label and number generated by your writing tool rather than typed by hand (a supplementary “S” prefix may need extra setup in the tool)

A heading posing as a caption usually appears in the table of contents, takes on heading styling, and is not attached to its figure. Its number is typed by hand, so it falls out of step with the real numbering when figures are added, removed, or reordered.

## 4.4 Describe what the reader sees in a caption

The first sentence of a caption [says what the figure or table shows](#sec-scientific-figures). Word that sentence by what the reader can see:

- in a graph, the points, lines, bars, and panels;
- in a diagram, the boxes and arrows;
- in a table, the rows and columns.

A sentence that states only a property of a [model](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-statistical-model) or a method leaves the reader to work out which mark shows that property.

To test the sentence, point at the place in the figure or table that shows the sentence’s main claim. Rewrite a main claim that has no such place, or move it to a later sentence of the caption or to the text. The later sentences can give what the figure or table cannot show, such as the source of the data, the sample size, or the method.

When a figure has several panels, describe them in parallel:

- Describe the same feature of every panel, so the reader sees what differs.
- Give the descriptions [the same grammatical form](../chapters/conciseness.llms.md#express-coordinate-ideas-in-parallel-form), in the order of the panels.
- When each panel has a subcaption, describe the panel in its subcaption, and open the main caption with the comparison that the panels show together.
- When one caption covers all the panels, [name each panel by its tag](#sec-combine-panels), as in “panel (a)”.

> **NOTE:**
>
> **Example 9 (Three captions for one figure)**  
>
> [Figure 8](#fig-describe-what-is-visible) draws two [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model)s through the same ozone measurements, from R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html) ([Chambers et al. 1983](#ref-chambers1983graphical)). Each caption is true:
>
> - ❌ “The model in panel (a) is [affine](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-affine-function) in temperature, and the model in panel (b) has a squared [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term).” The sentence says how the models are written, and the reader has to find what the squared term changes in the picture.
> - ❌ “Panel (a) shows a straight line, and in panel (b) the points on cool days scatter around the curve.” The sentence describes the line in one panel and the points in the other, so the reader cannot compare the panels.
> - ✅ “On days at 65 degrees Fahrenheit or below, every point lies above the straight line in panel (a), and the points scatter around the curve in panel (b).” The reader can find those points in both panels, and sees where the straight line fits badly.
>
> [![Two scatterplots of the same points, with ozone rising as temperature rises. In panel (a), a straight line runs below all the points at the cool end and falls below zero there. In panel (b), a curve is almost flat at the cool end, with points on both sides of it, and then rises steeply.](figures-and-tables_files/figure-html/fig-describe-what-is-visible-1.png)](figures-and-tables_files/figure-html/fig-describe-what-is-visible-1.png "Figure 8: On days at 65 degrees Fahrenheit or below, every point lies above the straight line in panel (a), and the points scatter around the curve in panel (b). Each point is one of the 116 days from May to September 1973 with an ozone measurement in New York. Both models were fitted by least squares, and the model in panel (b) has a squared term.")
>
> Figure 8: On days at 65 degrees Fahrenheit or below, every point lies above the straight line in panel (a), and the points scatter around the curve in panel (b). Each point is one of the 116 days from May to September 1973 with an ozone measurement in New York. Both models were fitted by [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares), and the model in panel (b) has a squared term.

# 5 Combine panels with Quarto layout or in code

A figure or table with several panels can be put together in two places:

- **Quarto layout**: each panel is a subfigure or subtable. A subfigure is a `#fig-` div nested in the parent figure’s div, and a subtable is a `#tbl-` div nested in the parent table’s div. The parent div arranges the panels with `layout-ncol`, `layout-nrow`, or `layout`.
- **Code**: one plot or table object holds every panel, made with [patchwork](https://patchwork.data-imaginist.com/), ggplot2 facets, plotly’s `subplot()`, matplotlib’s `subplots()`, or one table with grouped columns.

Use Quarto layout by default. Quarto gives each panel its own label, subcaption, and alt text, and those keep working in every output format:

- A cross-reference names the panel, as in “Figure 3b”, so the text can point a reader at one panel without “left” or “right”.
- Each panel’s subcaption says what that panel shows, so the panels need no hand-made titles that repeat it.
- Each panel’s `fig-alt` describes that panel alone, so a screen reader user hears the panels one at a time.
- Each panel keeps its own interactive widget in HTML and its own static version in PDF and Word, so a static fallback can be drawn panel by panel.

In PDF output, a subfigure inside a parent figure div must be a single plot. A chunk that draws several plots with a `fig-subcap` list is a figure of its own, and LaTeX stops with `Package caption Error: figure inside subfigure` when that figure sits inside a parent div. When one subfigure needs several panels, draw them as one image in code (`withr::with_par(list(mfrow = c(1, 2)), ...)` in base R, or patchwork), or drop the parent div and make the whole figure one chunk with a `fig-subcap` list.

Whether or not a subfigure forces it, combine the panels in code when they share something that Quarto layout cannot give them:

- **A shared axis**: the panels must line up on one scale, such as one y-axis across panels, so a reader can compare heights across them. Separate subfigures each get their own axis limits and plot margins, so their axes line up only by chance.
- **A shared legend**: several panels use the same colors or line types, and one legend for all of them, collected with patchwork’s `guides = "collect"`, saves repeating it.
- **One plot of subsets**: the panels are the same plot drawn for each level of a variable. Use a facet, whose strip labels name each level.
- **Linked interaction**: the panels should respond together, such as a shared zoom or hover across plotly panels with `subplot(shareX = TRUE)`.

A panel combined in code has no label of its own for a cross-reference. Tag the panels in the code, in the same style as Quarto’s subcaptions, with `plot_annotation(tag_levels = "a", tag_prefix = "(", tag_suffix = ")")` in patchwork, and refer to them in the text as “panel (b) of `@fig-x`”. Write one alt text for the whole figure that describes each panel in turn, and give the panels in the caption by their tags. A combined interactive figure, such as one plotly widget with two 3D scenes, needs a static version that shows every panel too.

Keep panels in separate subfigures when they share nothing. Two 3D surfaces from two models, each with its own rotation, are two subfigures, not one widget with two scenes.

## 5.1 A figure with one panel has no subfigures

A subfigure exists to be compared with the other subfigures of its figure, so a figure has no subfigures or at least two in every view a reader can pick, and a table has no subtables or at least two (Ezra, 2026-11-20). A lone subfigure labels the only panel “(a)”, splits one caption into a caption and an empty subcaption, and gives one picture two ids to cross-reference. It is the figure’s version of a heading with no sibling (see the [Heading levels](../chapters/organizing-a-document.llms.md#heading-levels) section of the Organizing a document chapter).

A lone subfigure is usually made by accident, in one of three ways:

- **A language tabset with labeled chunks.** A `#fig-` div wraps a language tabset, and the R and Python chunks in the tabs keep `fig-` labels. Quarto makes each chunk a subfigure and numbers them across the tabs, so the R tab shows a lone “(a)” and the Python tab a lone “(b)”. Give the chunks in the tabs plain labels, without the `fig-` prefix, and keep their `fig-alt`, so the tabs are two versions of one figure.
- **One labeled panel.** A `#fig-` div holds one chunk, image, or div with a `fig-` label or id of its own. Drop the inner label or id, keep the panel’s `fig-alt`, move its subcaption into the figure’s caption, and point any cross-reference to the panel at the figure instead, so the panel is the figure itself.
- **One subcaption.** A chunk’s `fig-subcap` lists one entry. Give that text as `fig-cap` instead.

Tables follow the same rule with `#tbl-`, `tbl-` labels, and `tbl-subcap`. A gha check for lone subfigures, `check-lone-subfloats`, is proposed in [gha#2173](https://github.com/Morrison-Lab/gha/issues/2173).

## 5.2 Subfigures with language tabsets

Put a language tabset (`group="language"`) inside each subfigure, not the subfigures inside one tabset, when each panel has R and Python versions:

```` markdown
::: {#fig-surfaces layout-ncol=2}

::: {#fig-surfaces-additive}
::: {.panel-tabset group="language"}
## R
```r
# draw the additive model's surface
```
## Python
```python
# draw the additive model's surface
```
:::
The additive model.
:::

::: {#fig-surfaces-interaction}
<!-- the same tabset for the interaction model -->
The model with an interaction term.
:::

Fitted surfaces of the two models for fuel economy over weight and model year.
:::
````

Each `r` or `python` block stands for an executed chunk, whose fence is `{r}` or `{python}` in a real page. Quarto then labels the panels (a) and (b) whichever tab the reader picks. With the subfigures inside the tabset, the Python tab’s panels become (c) and (d), and the R panels’ cross-references point at a tab the reader may not be on. The chunks in the tabs take plain labels, not `fig-` labels, since a `fig-` label would make each chunk a subfigure of its panel, one per tab ([Section 5.1](#sec-no-lone-subfigure)).

## 5.3 Subtables

The same choice holds for tables:

- Put tables that a reader compares side by side, but that have different rows or columns, in subtables of a `#tbl-` div with `layout-ncol`, each with its own subcaption.
- Put tables that share their rows in one table, with a header over each group of columns, such as a `tab_spanner()` in the R package [gt](https://gt.rstudio.com/), so the rows line up and each row label appears once.

## 5.4 Combine several figures with patchwork

The R package [patchwork](https://patchwork.data-imaginist.com/) combines several ggplot2 figures into one figure with panel labels. The `+` operator places plots side by side, and the `/` operator stacks them. In this demo, `p1`, `p2`, and `p3` stand for three ggplot2 plots that you have already made:

``` downlit
library(patchwork)

(p1 + p2) / p3 +
  plot_layout(guides = "collect") +
  plot_annotation(tag_levels = "a", tag_prefix = "(", tag_suffix = ")") &
  theme(legend.position = "bottom")
```

The expression puts `p1` and `p2` side by side above `p3`:

- `plot_layout(guides = "collect")` merges the plots’ legends into one.
- `plot_annotation(tag_levels = "a", tag_prefix = "(", tag_suffix = ")")` labels the panels (a), (b), and (c), the style of Quarto’s subcaptions.
- `&` applies the bottom legend position to every panel.

# 6 Three-dimensional graphs

A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of two variables, such as a loss function or a [residual sum of squares](../chapters/defining-terms.llms.md#def-rss) as a function of a regression’s [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term) and slope, is a surface. A contour plot shows where the function takes given values and is easy to read values from. A three-dimensional surface plot shows the same function as a landscape, so valleys, ridges and minima are visible at once. A contour plot needs its surface beside it, but a surface plot can stand alone.

- Use a 3D plot for a surface, with the function’s value on the vertical axis.

- Give every contour plot or level-curve plot of a function of two variables a corresponding 3D surface plot of the same function (Ezra, 2026-11-03), with the same colors and marked points. The pairing runs one way only: a 3D surface plot needs no contour plot beside it (Ezra, 2026-11-16: “every contour plot should have a corresponding 3d plot; not every 3d plot needs a corresponding contour plot”). Add the contour plot only when the reader needs to read values off the surface.

- Put a contour plot and its 3D surface plot in one figure, as two subfigures (Ezra, 2026-11-12: “why didn’t you pair the 2d and 3d figures as subfigures? that should be a psw principle by now”), so one caption describes both views, and a cross-reference such as “Figure 3b” names one of them (see [Combine panels with Quarto layout or in code](#sec-combine-panels)). In HTML the 3D subfigure is the interactive plot; in PDF, Word, and PowerPoint it is the static view at a fixed angle.

- A plot of one level set of a function of two variables is a level-curve plot too, such as the line where a [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) regression plane takes one value, or a classifier’s decision boundary drawn among the inputs. Pair it with a 3D plot of the function, and in that plot draw the horizontal plane at the level and the curve where it cuts the surface, so the reader sees the level set as a slice of the surface (Ezra, 2026-12-11: “shouldn’t that figure be 3d so that we can see that it corresponds to a slice of the model surface?”).

- Do not use 3D for data that are not a surface, such as bars or pie charts: perspective makes lengths and areas harder to compare.

- Choose the viewing angle so that the feature you discuss, such as the minimum, is not hidden, and label all three axes.

- Write a subscript in a plotly axis title with HTML, as in `"Feature 1, x<sub>1</sub>"`, not with a Unicode subscript character such as subscript one (U+2081). An R session whose locale is not UTF-8 writes that character as the literal text `<U+2081>`, so the axis label on the page shows the escape code (measured on lds#3129, in a private repository). `matplotlib` does not read HTML, so write the static version’s label in mathtext, as in `"Feature 1, $x_1$"`.

- Give the plot a cube-shaped box, with every axis the same length on screen (Ezra, 2026-11-10). When all three axes are in the same units, such as a surface in physical space, scale the axes equally in data units instead. In plotly, set the scene’s `aspectmode` to `"cube"` or to `"data"`. Do not leave it unset: plotly’s default, `"auto"`, then draws each axis in proportion to the span of its data unless one axis range is more than 4 times another, so a function whose values span a wider range than its inputs draws a tall, thin column.

- An interactive plot that readers can rotate, such as one made with [plotly](https://plotly.com/r/3d-surface-plots/), helps on the web, but static formats such as PDF, Word, and PowerPoint show no interactive plot, so render a static view at a fixed angle there (see [Scientific figures](#sec-scientific-figures) and [Make figures accessible](../chapters/teaching-illustrations.llms.md#make-figures-accessible)).

- In a Python tab, draw the interactive 3D plot with [plotly](https://plotly.com/python/3d-charts/) too, so the R and Python tabs of a figure look alike. Keep the `matplotlib` version for the static formats, where it is the static view at a fixed angle, and run it only in those outputs, the way the R tab runs its plotly code only in HTML output. In a `knitr` chunk, print the figure as one raw HTML block under `results: asis`, because `fig.show()` needs `ipython` and several `print` calls split the chunk’s output:

  ``` python
  print("```{=html}\n" + fig.to_html(full_html=False, include_plotlyjs="cdn") + "\n```")
  ```

  End each call that returns the figure, such as `add_trace` and `update_layout`, with `;` so that reticulate does not print the figure after every call, and add `plotly` to the page’s `reticulate::py_require` list.

- Give a 3D plot alt text that states what the surface looks like, such as “a bowl with its lowest point at …”.

# 7 Arranging a table

## 7.1 Give a summary table one column per group

When the text compares groups, such as treatment arms or species, give the table that summarizes the data one column for each group, and one more column for all the groups together. A table with only the overall column hides the differences that the text goes on to discuss. The overall column describes the whole sample, so a reader can compare it with other samples.

Show the number of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s in each column’s heading, as the [Tables](../chapters/manuscript-submission.llms.md#tables) section suggests. Give the table its own label and caption, even when it sits beside the description of the data, so the text can cite it by number.

The [Palmer penguins data](https://allisonhorst.github.io/palmerpenguins/) hold body measurements of three species.

❌ [Table 1](#tbl-penguins-overall) has only the overall column.

| Mean (mm)   | Overall (n = 342) |
|:------------|------------------:|
| Bill length |              43.9 |
| Bill depth  |              17.2 |

Table 1: Mean bill length and depth of the penguins with bill measurements, Palmer Archipelago, Antarctica, 2007 to 2009.

✅ [Table 2](#tbl-penguins-by-species) adds one column for each species.

| Mean (mm) | Overall (n = 342) | Adelie (n = 151) | Chinstrap (n = 68) | Gentoo (n = 123) |
|:---|---:|---:|---:|---:|
| Bill length | 43.9 | 38.8 | 48.8 | 47.5 |
| Bill depth | 17.2 | 18.3 | 18.4 | 15.0 |

Table 2: Mean bill length and depth of the penguins with bill measurements, by species, Palmer Archipelago, Antarctica, 2007 to 2009.

The species columns show that Gentoo penguins have shallower bills than the other two species. The overall mean of 17.2 mm hides that difference.

## 7.2 Line up the numbers in a table for comparison

Numbers are simpler to compare in a column than in a row ([Government Statistical Service 2018, 8](#ref-gss2018tables)). So lay out each column of numbers for that comparison:

- **Align the numbers to the right**, and align the column’s heading with them. Text is aligned to the left.
- **Give every number in a column the same number of decimal places** when the column holds one quantity. Add a trailing zero where a number needs one.
- **Use a font whose digits all have the same width**, if the format lets you choose. In a column that follows these three rules, ones sit under ones and tens under tens, so a longer positive number is always larger than a shorter one.
- **Separate thousands with a comma:** write “21,198”, not “21198”, unless the journal asks for another separator.
- **Order the rows by the numbers** that the text discusses, unless the rows have an order of their own, such as age groups or doses. An alphabetical order helps only a reader who looks up one row. Groups by race, ethnicity, sex, or gender are an exception: the [Name every group](../chapters/study-participants.llms.md#name-every-group) section gives their order.
- **Keep one order of rows.** When several tables list the same groups, choose one order and keep it in all of them.

A table that has [one column per group](#summary-table-by-group) follows these rules in part. Each of its rows holds a different variable, so its rows keep the order in which the text discusses the variables.

Guidelines for tables in ecology ask for the first three rules ([Remshard and Queenborough 2023](#ref-remshard2023design)). The same paper checked the tables in published articles: “only 24% (n = 256) tables met the recommended right-flush alignment of numeric columns”. The guidance for British official statistics asks for alignment to the right, equal decimal places, and commas between thousands ([Government Analysis Function 2022](#ref-gaf2022tables)).

Ranking the rows emphasizes the relative positions of the entries, even when random variation largely determines those positions ([Government Statistical Service 2018, 10](#ref-gss2018tables)). So when the differences between neighboring rows could be due to chance, keep a standard order instead, such as the one that earlier papers on the topic use.

> **NOTE:**
>
> **Example 10 (The populations of the Pacific states)**  
>
> R’s `state.x77` data give the estimated population of each US state in 1975.
>
> ❌ [Table 3](#tbl-states-uneven) lists the states alphabetically, with its numbers aligned to the left and its shares rounded unevenly.
>
> | State      | Population (thousands) | Share of the five states (%) |
> |:-----------|:-----------------------|:-----------------------------|
> | Alaska     | 365                    | 1.29                         |
> | California | 21198                  | 75                           |
> | Hawaii     | 868                    | 3.07                         |
> | Oregon     | 2284                   | 8.1                          |
> | Washington | 3559                   | 12.6                         |
>
> Table 3: Estimated populations of the five Pacific states of the US, 1975, in alphabetical order.
>
> ✅ [Table 4](#tbl-states-lined-up) holds the same data, ordered by population.
>
> | State      | Population (thousands) | Share of the five states (%) |
> |:-----------|-----------------------:|-----------------------------:|
> | California |                 21,198 |                         75.0 |
> | Washington |                  3,559 |                         12.6 |
> | Oregon     |                  2,284 |                          8.1 |
> | Hawaii     |                    868 |                          3.1 |
> | Alaska     |                    365 |                          1.3 |
>
> Table 4: Estimated populations of the five Pacific states of the US, 1975, from largest to smallest. The shares add to 100.1 because each one is rounded.
>
> In [Table 4](#tbl-states-lined-up), the lengths of the numbers already show that California has far more people than the other four states. In [Table 3](#tbl-states-uneven), the 8 of Hawaii’s 868 sits above the 2 of Oregon’s 2284, so the reader has to count digits to see which population is larger.

> **NOTE:**
>
> Several of the resource links in the section on scientific figures began in the [Benjamin-Chung Lab Manual](https://jadebc.github.io/lab-manual/) by Jade Benjamin-Chung. The section on three-dimensional graphs is original to this guide.

Back to top

## References

Anscombe, F. J. 1973. “Graphs in Statistical Analysis.” *The American Statistician* 27 (1): 17–21. <https://doi.org/10.1080/00031305.1973.10478966>.

Chambers, John M., William S. Cleveland, Beat Kleiner, and Paul A. Tukey. 1983. *Graphical Methods for Data Analysis*. Wadsworth & Brooks/Cole.

Government Analysis Function. 2022. *Data Visualisation: Tables*. Office for National Statistics. <https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-tables/>.

Government Statistical Service. 2018. *Effective Tables and Graphs in Official Statistics: Guidance for Producers*. Guidance Second edition, version 2.1. Office for National Statistics. <https://www.readkong.com/page/effective-tables-and-graphs-in-official-statistics-4977351>.

Remshard, Miriam, and Simon A. Queenborough. 2023. “Design of Tables for the Presentation and Communication of Data in Ecological and Evolutionary Biology.” *Ecology and Evolution* 13 (7): e10062. <https://doi.org/10.1002/ece3.10062>.

Rougier, Nicolas P., Michael Droettboom, and Philip E. Bourne. 2014. “Ten Simple Rules for Better Figures.” *PLOS Computational Biology* 10 (9): e1003833. <https://doi.org/10.1371/journal.pcbi.1003833>.

Strunk, William, Jr. 1920. *The Elements of Style*. Harcourt, Brace; Howe. <https://www.gutenberg.org/ebooks/37134>.

Ware, Colin, Maureen Stone, and Danielle Albers Szafir. 2023. “Rainbow Colormaps Are Not All Bad.” *IEEE Computer Graphics and Applications* 43 (3): 88–93. <https://doi.org/10.1109/MCG.2023.3246111>.
