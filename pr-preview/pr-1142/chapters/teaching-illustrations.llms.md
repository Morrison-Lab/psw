# Illustrating teaching materials

Code

Published

Last modified: 2026-12-30 15:47:23 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Teaching materials illustrate each idea with an example, usually on real data, and with a figure. This chapter gives the rules for the data, for the lists and tables that a page builds from a data file, and for the examples and figures that show each idea. These rules apply to lecture notes, slides, labs, and problem sets. The [Writing for teaching](../chapters/teaching.llms.md) chapter gives other rules for teaching materials.

# 1 Working with data

These rules cover what kind of data an example uses, how the notes show the data and compute each number, when an example may use invented numbers, how to pair an exploratory analysis with plots, and how to store a list or a table.

## 1.1 Use real data and compute every number

> **NOTE:**
>
> **Definition 1 (Toy example)** A **toy example** is an example whose [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) is small enough that a reader can check every number in it by hand, and that is chosen to show how a method works rather than for what its answer says about the world ([Wiktionary contributors 2026b](#ref-wiktionary_toy), [2026a](#ref-wiktionary_example)).

> **NOTE:**
>
> Content adapted from Wikipedia contributors ([2026](#ref-wikipedia_toy_problem)), reworded for data analysis. The source’s structure is not adapted.

> **NOTE:**
>
> **Example 1 (Finding the slope through three points)** Finding the [least-squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) through the three points (0, 1), (1, 2), and (2, 4) is a [toy example](#def-toy-example). A reader can check by hand every number on the way to its slope of 1.5, and nobody needs that slope for its own sake. The same method then applies to a [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) collected in a study, with thousands of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s. [Figure 1](#fig-toy-slope) shows the data and the line.
>
> [![Three points at (0, 1), (1, 2) and (2, 4) and a rising line of slope 1.5. The line passes just below the first and third points and just above the second.](teaching-illustrations_files/figure-html/fig-toy-slope-1.png)](teaching-illustrations_files/figure-html/fig-toy-slope-1.png "Figure 1: The least-squares line for (0, 1), (1, 2), and (2, 4) has slope 1.5.")
>
> Figure 1: The least-squares line for (0, 1), (1, 2), and (2, 4) has slope 1.5.

- Where an example needs data, use a real dataset instead of invented round numbers. Name its original source, link to where it is published, and cite it. The [Invent numbers only when real data cannot make the point](#invent-numbers-only-when-real-data-cannot-make-the-point) section, later on this page, gives the exceptions.
- Prefer real data to simulated data in data analysis examples and exercises, unless the example or exercise is a simulation study (Ezra, 2026-11-15). When adapting material from a source, [Match datasets and assignments to the reference texts](../chapters/teaching.llms.md#match-datasets-and-assignments-to-the-reference-texts) says which dataset to use.
- Check whether a dataset is simulated before you present it as real data. Read its documentation, such as the help page of the package that ships it. Some teaching datasets look like records of real people but were generated: the [ISLR2 reference manual](https://cran.r-project.org/web/packages/ISLR2/ISLR2.pdf) describes `Default` and `Carseats` as simulated data sets. When the documentation says a dataset is simulated, pick a real one, or say in the text that the data are simulated (lds#3744, 2026-12-04).
- In a classification example, use an outcome whose classes are recorded in the data, such as a yes-or-no record or a category label. Do not make the classes by cutting a continuous variable at a threshold: the class boundary is then a choice of the writer, and the example teaches a classifier to recover that choice. For example, label cars by the region of origin that the `Auto` data records for each car, not by whether their fuel economy passes a cutoff (Ezra, 2026-12-04, on the support vector machine examples in lds).
- Show a dataset before analyzing it, with a printed look at its first rows and its structure.
- Show the data where it is first mentioned. Put a table of a few rows, or a plot of the variables, directly after the sentence that names the dataset, before any discussion of its features, the methods to apply to it, or the questions it raises. A reader who has seen the data can picture what the next slides describe, while a reader who has not must hold an abstract description in mind until the data appears. If the data are too large to show, show a sample or a summary figure. Link later mentions of the dataset back to this first display.
- Show a toy dataset, such as the few points of an exercise, as a table with one row per observation, not as a sentence that lists its values. A reader scans a table’s rows and columns at a glance, while a sentence makes the reader pair each input with its outcome in their head. A toy dataset’s table still needs a `#tbl-` label and a caption, as [Captions are captions, not headings](../chapters/figures-and-tables.llms.md#captions-are-captions-not-headings) requires of every table, and the prose refers to it by its label. A table inside an exercise or a list item is not exempt either.
- Never type or paste output. The page shows what the code printed when the page was rendered, and each number in the prose comes from inline code. A number typed into prose goes stale when the data or the code changes.

> **NOTE:**
>
> **Example 2 (Showing the data at first mention)**  
>
> > ❌ Slides 3 to 9 discuss the spam data’s 57 predictors, its class imbalance, and the loss [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) we will minimize. Slide 10 shows a table of the first rows.
> >
> > ✅ Slide 3 introduces the spam data and shows a table of its first rows and a plot of one predictor by class. Slides 4 to 10 discuss the predictors, the class imbalance, and the loss function, and refer back to that table and plot.
>
> The ✅ version lets every later slide refer to something the reader has already seen.

> **NOTE:**
>
> **Example 3 (Showing a toy dataset as a table)**  
>
> > ❌ The dataset has one input: $x = 0, 1$ with $y = 0$, and $x = 3, 4$ with $y = 1$.
> >
> > ✅ [Table 1](#tbl-toy-dataset) shows the toy dataset, which has one input.
> >
> > | $i$ | $\predvar_i$ | $\outvar_i$ |
> > |----:|-------------:|------------:|
> > |   1 |            0 |           0 |
> > |   2 |            1 |           0 |
> > |   3 |            3 |           1 |
> > |   4 |            4 |           1 |
> >
> > Table 1: A toy dataset with one input, one row per observation.
>
> The ✅ version puts each observation’s input and outcome side by side in one row, and gives the table a label and a caption, as every table needs.

## 1.2 Invent numbers only when real data cannot make the point

Real data are the default, as the [Use real data and compute every number](#use-real-data-and-compute-every-number) section says. Even a [toy example](#def-toy-example) can use a few rows of a real dataset. Invent the numbers in an example or exercise only for one of these reasons:

- **The steps have to be worked by hand,** and you found no real rows with values that are simple enough.
- **The idea needs a pattern that the datasets you checked do not have.** Check the datasets that the course and its reference texts use, rather than assuming that they lack the pattern. For example, [completely separated](https://morrison-lab.github.io/lds/chapters/logistic-regression-separation.html#def-separation) data may seem rare, but the [`iris` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/iris.html) in R contain them: every setosa flower has shorter petals than every versicolor flower.
- **The pattern is too weak to see in the datasets that you checked.** First look for another variable, or for part of a dataset, that shows the pattern clearly. If you find one, tell the reader that you chose it for that reason.

The work of finding and loading a real dataset is not a reason.

When you invent the numbers:

- Say that they are invented, unless they are plain values of an input and an outcome with no real-world meaning. Write “suppose that” or “invented for this example” where the numbers first appear.
- Do not attach invented numbers to a real study, place, or product. A reader may remember them as findings.
- Choose the few values yourself. Values drawn from a random number generator are simulated data, and the [Use real data and compute every number](#use-real-data-and-compute-every-number) section says when to use simulated data.
- Give the reader a real-data version too. After an example and its practice exercise, add an example on real data, as the [Show each idea applied and in a figure](#show-each-idea-applied-and-in-a-figure) section requires. After an exercise and its solution, add a second exercise that asks the same question about real data. The [Keep each question an exercise, and give examples to definitions and results](../chapters/exercises.llms.md#keep-each-question-an-exercise-and-give-examples-to-definitions-and-results) section shows such a pair. Leave the real-data version out only when no real dataset that you checked shows the pattern, and say so in the text.

These rules cover the numbers that you invent. When you adapt an example from a source, the [Match datasets and assignments to the reference texts](../chapters/teaching.llms.md#match-datasets-and-assignments-to-the-reference-texts) section says which data to use: the source’s own, unless a different dataset is better for the point. If the source invented its numbers, say so where they first appear.

> **NOTE:**
>
> **Example 4 (Taking three real rows instead of inventing numbers)**  
>
> A page analyzes the `penguins` data ([Horst et al. 2020](#ref-horst2020palmerpenguins)), and shows how to compute a [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean).
>
> > ❌ Suppose that three penguins weigh 3 kg, 4 kg, and 5 kg. Their sample mean is $(3 + 4 + 5) / 3 = 4$ kg.
> >
> > ✅ The sample mean of the body masses of the first three penguins in the data is $(3750 + 3800 + 3250) / 3 = 3600$ g.
>
> A reader can check both means by hand, so the invented weights add nothing. The ✅ version also shows real values from the data that the rest of the page analyzes.

## 1.3 Pair exploratory data analysis with plots

- Make each exploratory data analysis exercise or lab include graphical methods, not only numerical summaries (Ezra, 2026-11-04). Pair the summary with a plot of the same quantity:
  - **A distribution:** a histogram or boxplot.
  - **A trend or a relationship:** a scatterplot or time plot.
- Do not limit an exploratory analysis to counts and correlations. A plot shows the shape, the outliers, and the trend that one number hides.
- Give each plot the figure treatment in [Make figures accessible](#make-figures-accessible).

## 1.4 Store structured data in structured formats

This rule applies to all teaching materials, in every course and every teaching repository.

- Keep a list or table of like items, such as courses, readings, channels or glossary [term](../chapters/defining-terms.llms.md#def-term)s, in a CSV, YAML or JSON file with one record per item. The page reads the file and builds the table or list with a short function, instead of holding a hand-written Markdown table.
- A data file can be counted, filtered, sorted and reused by another page, and a new row is a one-line change that a reviewer recognizes as a data change.
- List the file under the page’s `resources:` when the site publishes it.
- Convert an existing hand-written table in its own pull request, and render the page before and after to confirm that the output text is identical.
- A short list that no other page reads can stay as prose.

# 2 Showing each idea

These rules cover which ideas need an example and a figure, where each example and figure goes, how the text discusses a figure, and how to make a figure accessible.

## 2.1 Show each idea applied and in a figure

Connecting an abstract idea to a concrete case, and pairing words with a figure, both help students learn ([Pashler et al. 2007](#ref-pashler2007), recommendations 3 and 4).

- Give every definition, method and result at least one applied example that computes it on real data, so the reader sees what the idea does before or beside the algebra. The [Invent numbers only when real data cannot make the point](#invent-numbers-only-when-real-data-cannot-make-the-point) section gives the one exception.

- Follow every abstract div directly with a concrete `#exm-` div. The rule covers each `#def-`, `#thm-`, `#lem-`, `#cor-` and similar div. The example of a related result does not exempt a definition: a theorem that uses a definition gets its own example, and so does the definition. An example that illustrates two divs is two examples. The two divs may be two definitions, or a definition and a result that follows from it. Split the example and put each half directly after its own div. Keep the original id on the half that matches the earlier div (Ezra, 2026-11-12, widened 2026-12-04). The check [`check-example-placement`](https://github.com/Morrison-Lab/gha/blob/main/website/reference/check-example-placement.qmd) reports an example whose title joins the names of two definitions, such as “Frequency and relative frequency”. For example, one example of the bias and the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of a prediction, placed after the variance definition, leaves the bias definition with no example until after the next definition, so split it into an example of the bias after the bias definition and an example of the variance after the variance definition. Likewise, an example that shows what quasi-separated data look like and also what that does to [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression) is two examples: one of the data after the definition of quasi-complete separation, and one of the consequences after the result about the fit. The [ai-config rule](https://github.com/Morrison-Lab/ai-config/pull/4386) links here.

- Give nearly every `#exm-` div a figure of its data, model or results (Ezra, 2026-10-23). When an example has no figure, state the reason in that div. Put the figure inside the div, or include a subfile whose name ends in `_fig` inside the div. When an example has nothing to plot, such as a single number, add `<!-- no-figure: reason -->` inside the div, replacing `reason` with why there is nothing to plot. The `check-exm-figures` workflow in [`gha`](https://github.com/Morrison-Lab/gha) reports, in a pull request, each example that has no figure and no `no-figure` comment ([gha#1193](https://github.com/Morrison-Lab/gha/issues/1193)).

- Give every div whose title mentions visualization (*visualize*, *visualizing*, *visualization*) a corresponding figure (Ezra, 2026-10-26). For an exercise, the figure may sit in the exercise or in its solution. The rule also covers any div that asks for a picture: a title or an exercise prompt that says *plot*, *sketch*, *draw*, *diagram*, or *contour* (in any inflection, such as *plotting* or *sketching*), or that asks the reader to mark points on a surface. The `check-visualization-figures` workflow in [`gha`](https://github.com/Morrison-Lab/gha) reports, in a pull request, each such div that has no figure in it or in its solution, and a `<!-- no-figure: reason -->` comment inside the div suppresses that report, as it does for an example ([gha#1262](https://github.com/Morrison-Lab/gha/pull/1262)).

- Give every topic at least one figure that shows the idea, such as the data with a fitted curve, a distribution, or a diagram of the procedure. A page of definitions with no figure and no data is incomplete.

- Draw each structure that a definition or example names, when the structure has a standard picture (Ezra, 2026-12-15: “we should be trying harder to add figures”). A reader follows a drawn graph or set faster than its description in symbols.

  - **A set operation or set identity:** a Venn diagram.
  - **A relation or function on finite sets:** an arrow diagram or a digraph.
  - **An equivalence relation:** the partition into its classes.
  - **A graph, tree, coloring, or matching:** a drawing of it, with the coloring or matching marked.
  - **A traversal or search:** a drawing of the graph, with each node numbered by its visit order.
  - **A recursive function or recurrence:** its call tree or recursion tree.
  - **A growth rate or asymptotic bound:** a plot of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), with any witness constants marked.
  - **A list, pair, or other nested value:** a box-and-pointer diagram.
  - **A state machine or automaton:** its state diagram.

  Generate the figure from code, such as R, Graphviz, or Mermaid, so that it changes when the example changes.

- Writers: before finishing a page or section, list the objects it defines or computes, and draw each one that has a standard picture.

- Reviewers: for each page or section that a pull request changes and that has no figure, name a figure that would show its idea, or ask the writer for a `<!-- no-figure: reason -->` comment that says why no figure fits. The other checks in this section each read one div or one claim. gha’s [`check-page-figures`](https://github.com/Morrison-Lab/gha/issues/2477) reports a page that holds three or more definition and example divs and no figure. A page that has no figure and fewer divs than that gets no report, so a human reviewer reads its `<!-- no-figure: reason -->` comment. A page that the check reports takes `<!-- check-page-figures: allow: reason -->` instead.

- Prerequisite notes follow the same rule as course lectures. A prerequisite page that is only definitions and algebra needs an applied example and a figure.

- Place each figure directly after the sentence that first refers to it. Do not refer to a figure, table, or result that appears later in the document, because the reader encounters the reference before the thing it points to. This rule is for teaching materials, which are reading copies. A journal submission may collect its figures at the end, as the [Manuscript layout for journal submission](../chapters/manuscript-submission.llms.md#sec-submission-layout) section describes.

- Make each figure follow the accessibility rules below.

- Discuss and cross-reference every figure in the prose (Ezra, 2026-11-02). Cite it with `@fig-id`, and say what the reader should see in it. A figure that no sentence cites or interprets is decoration.

- Nest a figure that belongs to one example or exercise inside that `#exm-`, `#exr-` or `#sol-` div (Ezra, 2026-11-02). A figure outside the div leaves the example or exercise incomplete when the reader meets it alone, and moves with the wrong text when the page is reorganized. Leave a figure that several examples share outside every div, and cite it from each. The `check-figure-placement` workflow in [`gha`](https://github.com/Morrison-Lab/gha) reports, in a pull request, each figure on a changed line that no prose cites and each figure placed directly after an example, exercise or solution div without being inside it. A `<!-- figure-placement: allow -->` comment on the figure or inside its div suppresses the report for a shared figure ([gha#1378](https://github.com/Morrison-Lab/gha/pull/1378)).

- Pair every geometric claim with a figure nearby (Ezra, 2026-11-16). A claim such as “the loss function has elliptical contours” or “the penalty function has circular contours centered at the origin” asks the reader to see a shape, so show the shape in a plot or diagram within a few lines of the claim, and cite it with `@fig-id`. The `check-geometric-figures` workflow in [`gha`](https://github.com/Morrison-Lab/gha) reports, in a pull request, each added line that has no figure within 40 lines or in an enclosing div and says one of these: contour, ellipse, circle, level set, tangent line, hyperplane, decision boundary, perpendicular, “projects onto”, “geometrically”, or right angle. A `<!-- no-figure: reason -->` comment nearby exempts a claim that no figure can show ([gha#2044](https://github.com/Morrison-Lab/gha/issues/2044)). A check sees only that some figure is near. It cannot see that the figure shows the claim, so the Claude review checks that the figure draws the shapes the sentence names.

## 2.2 Make figures accessible

- Wrap each figure, including an interactive one, in a `#fig-` div with a caption.
- Give every plot alt text. For Observable Plot, set `ariaLabel`.
- Show the code that makes each figure, and let readers [fold it away](../chapters/teaching-code.llms.md#set-code-fold-by-what-the-code-does-and-whether-the-prose-mentions-it). Code folding does nothing for a cell that does not echo its code, so do not set `echo: false` on a cell you want students to read.
- Do not cross-reference an interactive figure from prose, because the PDF format renders no figure for it, so the reference has no target there (observed when rendering lecture notes to PDF).

Back to top

## References

Horst, Allison Marie, Alison Presmanes Hill, and Kristen B. Gorman. 2020. *palmerpenguins: Palmer Archipelago (Antarctica) Penguin Data*. <https://doi.org/10.5281/zenodo.3960218>.

Pashler, Harold, Patrice M. Bain, Brian A. Bottge, et al. 2007. *Organizing Instruction and Study to Improve Student Learning*. {IES} Practice Guide NCER 2007-2004. National Center for Education Research, Institute of Education Sciences, U.S. Department of Education. <https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/20072004.pdf>.

Wikipedia contributors. 2026. *Toy Problem — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Toy_problem>.

Wiktionary contributors. 2026a. *Example — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/example>.

Wiktionary contributors. 2026b. *Toy — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/toy>.
