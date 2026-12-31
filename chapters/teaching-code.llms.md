# Writing code for teaching

Code

Published

Last modified: 2026-12-31 15:14:48 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Many lecture notes, slides, and labs show code that students read, run, and change. This chapter gives the rules for that code and for the labs that use it. The [Writing exercises](../chapters/exercises.llms.md) chapter gives the rules for exercises and their solutions, in labs as in the notes. The [Dividing notes into units](../chapters/note-units.llms.md) chapter gives the rules for definitions, [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), and remarks. The [Illustrating teaching materials](../chapters/teaching-illustrations.llms.md) chapter gives the rules for data, examples, and figures. The [Laying out teaching materials](../chapters/teaching-layout.llms.md) chapter gives the rules for pages, headings, slides, and note sheets. The [Writing for teaching](../chapters/teaching.llms.md) chapter gives the other rules for teaching materials.

# 1 Writing labs

A lab is a set of exercises that students do with code. These rules cover what a lab contains, how its instructions are worded, and which languages and computers it supports.

## 1.1 Write labs for both languages and any computer

These rules apply to all teaching materials, in every course and every teaching repository, not only to one course.

- Give labs and code exercises in both R and Python, side by side.
- Put each step’s Python and R pair in its own tabset with `group="language"`. Start a new tabset whenever prose or a new step sits between code chunks, so the reader sees one step’s code in one language at a time. The shared group makes one choice of language apply to every tabset on the page, as long as the tab headings use identical text in every tabset, such as always “R” and “Python”.
- When the versions of an analysis in different languages draw random numbers, draw them with [`SyncRNG`](https://github.com/GjjvdBurg/SyncRNG) from the same seed, or synchronize them by a similar method, so that every tab draws the same numbers (Ezra, 2026-11-15). `SyncRNG` runs the same generator in R and in Python. Each language’s own generator draws different numbers from the same seed, so R’s `set.seed()` and the `random_state` argument in pandas would give the tabs different samples, splits, and results.
- Write the R code with [tidymodels](https://www.tidymodels.org/), or show tidymodels and base R side by side. Do not give base R alone. [ISLR-tidymodels-labs](https://github.com/Morrison-Lab/ISLR-tidymodels-labs) shows the style.
- When a lab follows a textbook’s lab, use the book’s exercises, data and fitting functions, in the book’s order. For the ISL labs, fit Python models with `statsmodels`’ `sm.OLS`, as [ISLP_labs](https://github.com/intro-stat-learning/ISLP_labs) does. If an exercise departs from the book, say why in the lab.
- Never throw away an exercise you replace. Either keep both exercises, or keep the replaced one as an outtake: leave its file in place and stop including it. An exercise that moves to an exercise bank is an exception, as the [Limit the repeats of one example or exercise](../chapters/exercises.llms.md#limit-the-repeats-of-one-example-or-exercise) section says.
- Make a lab section’s exercises apply the method in its heading (Ezra, 2026-11-12). A lab section on discriminant analysis has the reader fit a discriminant analysis model and interpret it. Loading and exploring the data come before those exercises, not instead of them. A lab section whose exercises never use its method gives the reader no practice with that method.
- Tell students where to get the data.
- Point students only to places they can open. Students read a course’s published site, not its repository, which is often private. So never send them to a file in the repository, to a `github.com` link into a private repository, or to “the copy in this repository”. Link a data file from the published site, from a public repository or package, or from the data’s original public source.
- Do not assume that students own a laptop. Assume only that they can use some computer, so setup steps must work on a shared or hosted machine.

## 1.2 Keep expository content out of labs

A lab applies what the exposition pages teach, and teaches nothing new itself (Ezra, 2026-11-19). A definition or a result that first appears in a lab is missed by every reader who studies only the exposition page, and is hard to find again, because readers do not look for theory in a lab.

- Put every definition, theorem, lemma, proposition, corollary, remark, and explanation of a concept on the exposition page for its topic.
- In the lab, link to that content where a step uses it, as in `compute the [standard errors](linear-regression.qmd#def-standard-error)`.
- When a lab step needs a concept that no exposition page covers yet, add the concept to the exposition page first, and link it from the lab.
- When a whole section of a lab page is exposition, move the section, with its examples and exercises, to an exposition page, and leave the lab with the applied exercises and their solutions.

A check can see a definition or result div in a lab, so gha’s `check-lab-exposition` check, proposed in [gha#2136](https://github.com/Morrison-Lab/gha/pull/2136), fails a pull request that adds one to a lab page in a repository that runs it. Until a repository runs it, a reviewer enforces the whole rule there. No check can tell an explanation from an instruction, so a reviewer always enforces the rest of the rule.

## 1.3 Phrase optional steps as conditions

An instruction that applies to only some readers reads as an order to all of them. Put the condition first, then the instruction, as in “If you use a language other than R or Python, …”.

- State the condition at the start of the sentence, as “If you …, do …”. The reader who is not in that case can stop reading at the comma.
- Do not open with a bare imperative that only some readers should follow.
- Where a step can be skipped, say what the reader loses or what to do instead.
- Give each case its own sentence.

The labs in the reference text write optional work this way. They state the condition first and then the consequence: “If you have not installed ggplot2, then the code below will still run, but the plot will be less attractive” ([James et al. 2021, sec. 10.9](#ref-james2021islr2), p. 445). They give an alternative to the reader who is short of time: “If you are in a rush, then you could set B equal to a smaller value (e.g. B = 500)” ([James et al. 2021, sec. 13.6](#ref-james2021islr2), p. 587). They label a step that has no condition and say when to do it: “this step is optional and should be performed only if we want each gene to be on the same scale” ([James et al. 2021, sec. 12.5](#ref-james2021islr2), p. 543).

> ❌ In another language, use a port of `SyncRNG` to get the same data; without one, draw your own data from the same model.
>
> ✅ If you use a language other than R or Python, use a port of `SyncRNG` to get the same data. If no port exists, draw your own data from the same model; your numbers will differ slightly from the key’s.

# 2 Writing the code

These rules cover the code itself: how to divide it into chunks, where to keep it, which packages to use, and what to explain.

## 2.1 Keep each step’s code in one chunk, and put parallel chunks in a language tabset

This rule applies to every executed code chunk in teaching materials, in every course and every teaching repository, in every language.

- Put parallel versions of one computation in one language tabset, never one chunk after another. A reader should see one language at a time.
- Write one chunk for each step of the computation. A figure’s code is one chunk, even when it takes ten lines.
- Split a chunk only for a reason that the reader can see:
  - **Own label or options**: the second part needs its own label, caption or chunk options.
  - **Separate output**: the second part shows output that the first part should not.
  - **Dependent prose**: prose between the parts needs the first part’s output.
- Do not split a chunk to name its parts, or to keep it short. Comments name the parts (see [Comment every code chunk to say what and why](#comment-every-code-chunk-to-say-what-and-why)).
- Give a chunk that only stores values for later code or inline code `#| include: false`. When the chunk that computes those values is already hidden, merge the storing code into that chunk.
- Check for output that splits a chunk without a reason. In Python, reticulate prints the value of each top-level call that returns something other than `None` and shows the chunk as one code block per printed value, such as a `<matplotlib.lines.Line2D object at 0x...>` line after every `ax.plot(...)`. End each such call with a semicolon, or assign its value.

## 2.2 Present R results with modern packages

This rule applies to all R code in teaching materials, in every course and every teaching repository.

- Even when you fit a model with a base R function such as `lm()` or `glm()`, show its results with modern packages, not with base R output.
- Show coefficient tables with [parameters](https://easystats.github.io/parameters/) (`parameters() |> print_md()`) or [gtsummary](https://cran.r-project.org/package=gtsummary) (`tbl_regression()`), not with `summary()` or `coef(summary())` printouts.
- Draw figures with [ggplot2](https://ggplot2.tidyverse.org/), not with base graphics such as `plot()`, `lines()` and `abline()`.
- Draw model plots with packages built on ggplot2: [sjPlot](https://strengejacke.github.io/sjPlot/) or [ggeffects](https://strengejacke.github.io/ggeffects/) for predictions, and [performance](https://easystats.github.io/performance/)’s `check_model()` for diagnostic plots.
- Show model fit statistics with performance’s `model_performance()` or [broom](https://cran.r-project.org/package=broom)’s `glance()`.
- Ezra’s [rme](https://github.com/d-morrison/rme) notes show the style.

## 2.3 Manipulate data with dplyr, not base R

This rule applies to all R code in teaching materials, in every course and every teaching repository.

- Select columns with [dplyr](https://dplyr.tidyverse.org/)’s `select()`, not with `df[, c("a", "b")]` or `df[c("a", "b")]`.
- Filter rows with `filter()`, not with `df[df$x > 0, ]` or `subset()`.
- Add or change columns with `mutate()`, not with `df$new <- ...`.
- Drop rows with missing values with [tidyr](https://tidyr.tidyverse.org/)’s `drop_na()`, not with `df[complete.cases(df), ]`.
- Stack data frames with `bind_rows()`, not with `rbind()`.
- Build data frames with [tibble](https://tibble.tidyverse.org/)’s `tibble()`, not with `data.frame()`.
- Chain steps with the native pipe `|>`.
- Do not nest function calls. Write `tibble(x, y) |> pander()`, not `pander(tibble(x, y))`, and `sizes |> lapply(f) |> bind_rows()`, not `bind_rows(lapply(sizes, f))`. Give a call that would sit inside an argument, such as `data = filter(df, train)` in a model call, a name on its own line first.
- Reading one value out of a data frame for inline code is fine, as is indexing a matrix or a vector. The rule is about selecting, filtering and building data frames.

## 2.4 Include code from files instead of copying it

This rule applies to code that appears in more than one place in teaching materials.

- When the same code appears in several pages, or in a page and a script, keep one source file and include it where it is shown. A copy in each place drifts when one copy is fixed and the others are not (see [Reuse one written version of each result](../chapters/note-units.llms.md#reuse-one-written-version-of-each-result)).
- Code that the page runs should be [an executed chunk](../chapters/teaching-illustrations.llms.md#use-real-data-and-compute-every-number). For code that is displayed but not executed on the page, such as a standalone script or a configuration file, Quarto’s [include-code-files](https://github.com/quarto-ext/include-code-files) extension fills a code block from a file. Add `filters: [include-code-files]` to the front matter, then write a code block with an `include` attribute, such as ```` ```{.python include="script.py"} ````.
- The extension also takes `start-line` and `end-line`, to show part of a file. Prefer a range that names the lines you want over a copy of those lines.
- The extension is a new dependency of the site: install it with `quarto add quarto-ext/include-code-files`, and commit the `_extensions` directory it creates.

## 2.5 Comment every code chunk to say what and why

This rule applies to all reader-facing code in teaching materials, in every course and every teaching repository, in every language.

- Put comments in each code chunk that explain both what the code is doing and why it does it.
- Leave out a comment that would give away the solution in an exercise prompt. Add the comments to the solution’s code instead.
- A comment that only restates the code, such as `# add 1 to x` above `x <- x + 1`, gives the *what* without the *why*. Say what the step accomplishes and why the analysis needs it, for example `# center age so the intercept is the mean outcome at the average age`.
- Comment each step that a student could not reconstruct from its name, such as a transformation, a modeling choice, a tuning value or a random seed.

## 2.6 Introduce every function in a programming primer

This rule applies to all teaching materials that run code, in every course and every teaching repository.

- Give the course a programming primer that introduces each package function the course’s chapters call. A student encounters the function there first, in a short note, a worked example and an exercise, and then sees it used in the chapters.
- Keep the primer complete by computing the list of functions, not by remembering it. Scan the code chunks of the chapters for the functions they call, and compare the list with the functions the primer mentions. Run the scan when a chapter adds a function, and again before a term starts.
- Add the missing functions in separate pull requests, one per package. A pull request that adds a function to a chapter adds it to the primer too, or links the primer entry that already introduces it.
- Functions that a chapter defines for itself are not package functions. A chapter introduces those where it defines them.

## 2.7 Explain or link each piece of code notation at its first use

In all reader-facing code in teaching materials, in every course and every teaching repository, in every language, treat code notation as the notes treat a [technical term](../chapters/defining-terms.llms.md#def-term). The [Define and link every technical term at its first use in each div](../chapters/referring-to-terms.llms.md#define-and-link-every-technical-term-at-its-first-use-in-each-div) section states that rule. A reader learns what each piece of code does before relying on it.

- The first time a set of notes shows a piece of code notation, say in a sentence beside the code what that piece does. Code notation covers each of these kinds:

  - syntax, such as Racket’s `define`, `if`, and `for`
  - [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)
  - [operators](https://morrison-lab.github.io/mcs/chapters/functions.html#def-operator)
  - macros
  - library imports, such as `library(dplyr)` and `(require racket/list)`
  - quote notation, such as `'(1 2 3)`
  - literals, such as `#t` and `#\a`
  - marks inside names, such as the `!` of `set!` and the `?` of `null?`
  - the way a page shows output, such as a `; 8` comment or R’s `#>` lines

- In each later div or prose passage that uses the piece, link its first use there to the notes’ own definition of it, as for a defined math term. Link to the language’s documentation only for notation the notes do not define. A link that a format option or an extension adds, such as Quarto’s `code-link` option for R or the `racket-doc-links` extension for Racket, counts as that documentation link.

- When an early example previews notation that a later page teaches, say how to read the code, and link to the page that teaches it.

- A writer adding code checks each piece of code notation in it: the piece is explained or linked on this page or an earlier one, or this edit explains it. A reviewer reads the code chunks of the diff, and flags each piece of code notation that a student meets there first with neither an explanation nor a link.

Suppose an earlier example has already explained `define` and `+`.

❌ A first example of `set!` that says nothing about it:

``` racket
(define total 0)
(set! total (+ total 3))
```

✅ The same example with a sentence beside it:

`set!` changes the value of a name that `define` already made.

``` racket
; Start a running total at 0, then add 3 to it in place.
(define total 0)
(set! total (+ total 3))
```

# 3 Displaying the code

These rules cover what the reader sees on the rendered page.

## 3.1 Make every visible code chunk show a result

This rule applies to every executed code chunk in teaching materials, in every course and every teaching repository, in every language.

### 3.1.1 Show a result from each visible chunk

A code chunk that readers can see should produce a visible result: a figure, a table, or console output. A chunk that only assigns shows code with nothing to connect it to, so the reader cannot check what the code made. End such a chunk with an expression that shows its result:

- **Loaded data**: show its first rows, such as `hers |> head()`, which stays short whether the object is a tibble or a data frame. Inside a dataset callout (a `#dat-` div), print the dataset itself, as in `hers`, because the page’s table format (`df-print`) already shortens the printout there.
- **A computed value**: print it.
- **A defined [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)**: call it once on a small example. If the call draws random numbers, check that a later chunk sets its own seed before the next random draw, so that the extra call does not change later results.
- **Set-up code**: show what it set up, such as a summary of the variables or settings that it created.
- **A result that the next chunk displays**: merge the two chunks, rather than printing the result twice.

A chunk [hidden](#hide-a-chunk-that-checks-the-page) with `#| include: false` is exempt, because the reader never sees its code.

> **NOTE:**
>
> **Example 1 (Showing the data that a chunk loads)**  
>
> > ❌
> >
> > ``` r
> > # load the HERS trial data, with labeled values as factors
> > hers <- rmb::hers |> haven::as_factor()
> > ```
> >
> > ✅
> >
> > ``` r
> > # load the HERS trial data, with labeled values as factors
> > hers <- rmb::hers |> haven::as_factor()
> > hers |> head()
> > ```
>
> The first chunk renders as code alone. The second also prints the first six rows, so the reader sees the variables and their types before any later chunk uses them.

### 3.1.2 Hide a chunk that checks the page

A chunk that exists for the author and the build is not part of the analysis that the reader learns from. Hide it with `#| include: false`. Ezra put the case as a question (2026-11-14, on Morrison-Lab/lds#2513’s thread: “have you ever seen a textbook put results checks like the ones you wrote in reader facing content?”).

Hide a chunk when its only job is one of these:

- **Check the page’s own claims**: a `stopifnot()` call or an `assert` statement that fails the build unless a number quoted in the prose matches the number the code computes, such as an `identical()` or `all.equal()` comparison, or a tolerance for floating-point values.
- **Check that two versions agree**: a check that fails the build unless the Python tab matches the R tab.
- **Compute values for inline prose**: the values that `` `r` `` or `` `{python}` `` inline code reads.

Keep a chunk visible when it shows the analysis itself: a fit, a table, a figure, or output that the prose discusses. A check that teaches, such as a residual plot that tests a model assumption, is part of the analysis, so it stays visible.

> **NOTE:**
>
> **Example 2 (Hiding a check of the page’s own claim)**  
>
> > ❌
> >
> > ``` r
> > # check that the prose quotes the right mean
> > stopifnot(abs(mean(hers$age) - 66.6) < 0.05)
> > ```
> >
> > ✅
> >
> > ``` r
> > #| include: false
> > # check that the prose quotes the right mean
> > stopifnot(abs(mean(hers$age) - 66.6) < 0.05)
> > ```
>
> The first chunk shows the reader an assertion that guards the page against its own numbers. The second still stops the build when the quoted mean drifts, and the reader sees only the analysis.

When the chunk that computes the values is already hidden, merge the check into it.

## 3.2 Show output without warnings or messages

This rule applies to every executed code chunk in teaching materials, in every course and every teaching repository, in every language.

Rendered code shows its output and nothing else. A reader should never see a line such as “`geom_smooth()` using formula = ‘y ~ x’”, a package-loading banner, or a deprecation warning under a chunk. Fix the cause rather than the display:

- **Name the argument whose default prints a message**: give `geom_smooth()` both `method` and `formula`, and give `geom_histogram()` one of `bins`, `binwidth`, or `breaks`.
- **Fix the code that raises a warning**, unless the warning is the expected result of what the page shows.
- **Silence a message only when it cannot be avoided and tells the reader nothing**: set `#| message: false` on the chunk that loads a package, rather than wrapping `library()` in `suppressPackageStartupMessages()`, so the code that readers see stays plain. The option silences every message in its chunk, so keep that chunk to the package load.
- **Hide a warning only when it is expected and understood**: set `#| warning: false` on the chunk, and check the result that the warning concerns, such as `stopifnot(fit$converged)`, in a chunk hidden with `#| include: false`.
- **Never hide a message or warning that you have not read**, whether by a chunk option or by a wrapper such as `suppressWarnings()` or `warnings.filterwarnings("ignore")`, because that hides a defect from the author as well as from the reader.

> **NOTE:**
>
> **Example 3 (Removing the message under a fitted line)**  
>
> > ❌
> >
> > ``` r
> > # draw the data with its least-squares line
> > ggplot(hers, aes(x = age, y = glucose)) +
> >   geom_point() +
> >   geom_smooth(method = "lm")
> > ```
> >
> > ✅
> >
> > ``` r
> > # draw the data with its least-squares line
> > ggplot(hers, aes(x = age, y = glucose)) +
> >   geom_point() +
> >   geom_smooth(method = "lm", formula = y ~ x)
> > ```
>
> The first chunk prints “`geom_smooth()` using formula = ‘y ~ x’” above its figure. The second names the formula, so the chunk shows the figure alone.

## 3.3 Set `code-fold` by what the code does and whether the prose mentions it

This rule applies to every executed code chunk in teaching materials, in every course and every teaching repository.

Set `#| code-fold:` on each chunk to `show` or `true`. Never set `false`: it removes the toggle and gains nothing, because `show` also keeps the code and its output together. The choice depends on one question: does the prose mention the code?

- `#| code-fold: show` when the prose mentions the code. The choice of `show` holds whether the code produces output outside the chunk or not, and it covers a chunk that defines [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)s or objects that later chunks use. Such a chunk still ends by showing what it defined (see [Make every visible code chunk show a result](#make-every-visible-code-chunk-show-a-result)). The code starts open, and a reader who wants to focus on the output can hide it.
- `#| code-fold: true` when the prose does not mention the code. The code starts hidden, and a reader who wants it can open it.

For example:

- A chunk that fits a model the text walks through and prints its coefficients is `show`.
- A chunk that draws a figure the text discusses is `show`.
- A chunk that defines the helper functions a section introduces is `show`.
- A chunk that loads a package the text never mentions is `true`.

## 3.4 Put a full command in a code block, not in inline code

This rule applies to all teaching materials that name commands, in every course and every teaching repository.

- Put a full command that a reader will run, such as an install command, in its own fenced code block with a language, such as `r` or `python`. A rendered code block has a copy button, and inline code does not.
- Do not run the block when its output is not the point. Open the fence with the language alone, as in `r`, and not in braces, as in `{r}`, so Quarto shows the code and does not evaluate it.
- Keep inline code for a name inside a sentence, such as the name of a package, a variable or an argument.
- Introduce the block with a sentence that ends in a colon. Do not follow a semicolon or a colon in the sentence with inline code that the reader has to select by hand.

> **NOTE:**
>
> **Example 4 (Moving an install command out of a sentence)**  
>
> > ❌ The R tabs need `readr`, `dplyr`, `ggplot2` and `purrr`: `install.packages(c("readr", "dplyr", "ggplot2", "purrr"))`.
> >
> > ✅ The R tabs need `readr`, `dplyr`, `ggplot2` and `purrr`:
> >
> > ``` r
> > install.packages(c("readr", "dplyr", "ggplot2", "purrr"))
> > ```
>
> The package names stay inline because they sit in the sentence. The install command moves to a block, so the reader copies it with one click.

Back to top

## References

James, Gareth, Daniela Witten, Trevor Hastie, and Robert Tibshirani. 2021. *An Introduction to Statistical Learning: With Applications in r*. 2nd ed. Springer. <https://doi.org/10.1007/978-1-0716-1418-1>.
