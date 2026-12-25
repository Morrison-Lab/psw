# Writing for teaching

Code

Published

Last modified: 2026-12-24 22:45:55 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

Lecture notes, slides, and problem sets teach rather than report. The general rules for scientific writing in the other chapters still apply. This chapter adds the rules that apply to teaching materials in particular.

# 1 Teaching writing and writing for peers

A teaching document and a paper have different readers, so they follow different rules. The reader of a teaching document is learning the material. The reader of a paper is a researcher who already knows the field and wants to judge new work.

|  | Teaching materials | Writing for peers (a paper) |
|----|----|----|
| Reader | A learner who needs each [term](../chapters/defining-terms.llms.md#def-term) defined before it is used. | A researcher in the field who knows the standard terms. |
| Purpose | The reader can do the method afterwards. | The reader can judge and build on the new result. |
| Standard material | Stated in full, with its definitions, notation, and worked examples. | Cited, not restated. |
| Order | An exercise first, then the definition, the result, and its proof. | [The standard paper structure](../chapters/paper-organization.llms.md#standard-paper-structure). |
| Examples | Every definition is followed by an example, and every example by an exercise. | Examples appear where they support a claim. |
| Repetition | One written version of each result is reused wherever it is needed. | Each result is stated once, where the argument needs it. |

Four consequences follow for how you write.

- **Define every term that the reader might not know.** A paper may use a standard term of its field without a definition. Teaching materials define the term, or link to the page that does.
- **Show each step of a derivation.** A paper may skip a routine step. Teaching materials give one operation per line, so the learner can check each step.
- **Test the reader’s understanding.** Teaching materials include exercises and solutions. A paper does not.
- **Use the same notation throughout, and state its alternatives.** A paper fixes one notation for its own argument. A learner also meets other notations in other textbooks and papers.

The rest of this chapter gives the rules for teaching materials. The [Dividing notes into units](../chapters/note-units.llms.md) chapter gives the rules for definitions, results, remarks, and the other blocks of the notes. The [Writing exercises](../chapters/exercises.llms.md) chapter gives the rules for exercises and their solutions. The [Writing code for teaching](../chapters/teaching-code.llms.md) chapter gives the rules for labs and for the code that readers see. The chapters on [paper organization](../chapters/paper-organization.llms.md) and [manuscript submission](../chapters/manuscript-submission.llms.md) give the rules for papers.

# 2 Build the lecture from exercises and solutions

Active learning, in which students work through tasks themselves during class, improves exam performance over lecture alone ([Freeman et al. 2014](#ref-freeman2014active)). A practice guide from the Institute of Education Sciences rates the evidence as strong for two related practices: quizzes that bring students back to key content, and deep explanatory questions such as “why” and “how do you know” ([Pashler et al. 2007](#ref-pashler2007), recommendations 5b and 7). The exercise-first structure is this guide’s own convention for putting that result into practice. Pose each task as an exercise, give students time to try it, and then show the solution.

## 2.1 Order each page from its problem to its answer

A page of course notes answers one problem. The [rule to make each paragraph follow from the one before](../chapters/paper-organization.llms.md#make-each-paragraph-follow-from-the-one-before) orders the paragraphs of a page. The rules in this section order the page as a whole, from the problem it opens with to the answer it closes with. In between, each section answers a question that the problem or the section before it raised.

- **Open each page with a motivating problem** (Ezra, 2026-12-09). Before the first definition, pose one real problem from the course’s field whose answer needs the page’s main idea, as an `#exr-` div followed by its `#sol-` div. Prefer a documented real-world case, such as a known software bug or a real dataset, and link its source. A drill, such as “list the days that begin with T”, gives the reader no reason to care about the topic. A graded item cannot serve as the problem either. The solution answers informally, names the idea that the answer needs, and links that idea’s definition. That link goes to a later part of the page, which the [rule to avoid forward references](../chapters/paper-organization.llms.md#avoid-forward-references) allows for an exercise that asks before defining.

- **Place the problem before the first section heading,** after the page’s “Source” callout, with a slide break before it. The problem motivates the whole page, so it belongs under no single section, and a later move of the first section cannot carry it away. It gets no heading of its own, since a heading would make it one more section rather than the frame for all of them.

- **Open each section with the question that it answers.** Ask the question about the subject, as the rule to [write about the subject, not about the text](../chapters/conciseness.llms.md#write-about-the-subject-not-about-the-text) requires, not “In this section we …”. The question comes from the motivating problem or from what the section before it left open.

- **End each section with what its [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) leaves open.** The last paragraph says what the reader can now do, or what the result cannot yet answer, so that the question opening the next section is one the reader already has.

- **Carry one running example through the page.** Apply each new idea to the dataset or case of the motivating problem before bringing in another, so the reader meets one new idea at a time. Describe the dataset once, in its own callout, as the [rule to describe each dataset once](#describe-each-dataset-once) says.

- **Go from the concrete case to the general idea and back.** Each idea arrives in this order:

  1.  the problem;
  2.  an informal answer, in a solution;
  3.  the formal statement, in a definition div or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) div;
  4.  the statement applied to the problem.

  This order combines the rules to [ask before defining](../chapters/exercises.llms.md#ask-before-defining), to [lead with the simplest correct form of a definition](../chapters/note-units.llms.md#lead-with-the-simplest-correct-form-of-a-definition), and to [show each idea applied and in a figure](#show-each-idea-applied-and-in-a-figure).

- **Close the page by answering its motivating problem.** After the last section, return to the problem in a short exercise and solution, and answer it with the ideas the page defined. Do not end with a recap that restates the page: the answer to the problem is the recap.

To check a page, read only these parts of it, in order:

- its motivating problem;
- the first and last paragraphs of each section;
- its closing answer.

Those parts alone should read as one argument. A section whose opening paragraph does not follow from the text before it is out of order, or answers a question that no earlier text raised.

> **NOTE:**
>
> **Example 1 (Opening a page with a real failure)**  
>
> > ❌ A page on loop invariants opens with its first section, which defines a precondition and a postcondition.
>
> > ✅ A page on loop invariants opens with an exercise. It recounts how [Zune 30](https://en.wikipedia.org/wiki/Zune#First_generation) music players froze on December 31, 2008, when a clock driver mishandled the last day of a leap year. It shows the loop that converts a day count to a year, and asks what the loop does on day 366 of a leap year. The solution traces the loop on that day and finds that each pass leaves its variables unchanged, so the loop never stops, although it gives the right year on every other day. The page then asks what a proof would need to show that a loop stops, and that it stops with the right answer.
>
> In the ❌ version, the reader meets two definitions before learning why a loop needs a proof at all. In the ✅ version, a loop that is right on almost every date froze real devices, so the reader wants the tools that the sections then define. The [loop invariants chapter of mcs](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html) opens this way.

> **NOTE:**
>
> **Example 2 (Ending a section with the question that the next one answers)**  
>
> A page fits a [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) model of coronary heart disease on behavior pattern in the [Western Collaborative Group Study](https://morrison-lab.github.io/lds/chapters/classification-problems.html#dat-wcgs).
>
> > ❌ The first section ends with the [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) coefficient of behavior pattern. The next section opens: “The ratio of the [odds](https://morrison-lab.github.io/pds/probability-basics.html#def-odds) of two groups is their odds ratio.”
>
> > ✅ The first section ends: “The fitted coefficient of behavior pattern is a difference in log odds, a scale on which few readers can judge whether a difference is large.” The next section opens: “How many times higher are the odds of coronary heart disease for men with type A behavior than for men with type B behavior? The odds ratio answers this question.”
>
> In the ❌ version, the second section starts a new topic, and the reader has to guess why the odds ratio comes next. In the ✅ version, the first section ends on what its fitted coefficient cannot show, and the second section opens with the question that the odds ratio answers.

## 2.2 Plan the lessons before writing the pages

Before writing the pages of a data analysis course, choose its first lesson, datasets, exercises, and project.

### 2.2.1 Start the course with a whole analysis

In the first lesson, have students answer one real question from start to finish:

1.  load a dataset;
2.  keep the rows that the question needs;
3.  plot the answer.

Students cannot write this code yet, so the first lesson is an exception to the [rule that code belongs in the solution](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution). Supply the code, and explain only as much of it as the question needs. Later lessons return to each step in detail. A course that opens with several weeks of syntax asks students to learn the tools before they have seen what the tools are for. Such a course risks what David Perkins calls *elementitis*: students learn the parts of a subject and never put them together. His first principle is to have beginners play a junior version of the whole game, as children play baseball on a smaller diamond ([Walker 2009](#ref-walker2009bat)).

To plan the first lesson:

- Choose a question that one plot or one short table answers.
- Keep the code to a few lines that a beginner can run.
- Ask students to change one part of the code, such as the month or the variable, and to say what changed in the plot.
- List what the first lesson leaves unexplained, and check that a later lesson explains each item.

> **NOTE:**
>
> **Example 3 (Answering a question in the first lesson)**  
>
> > ❌ Lessons 1 to 3 cover data types, vectors, and lists. Students draw their first plot in lesson 4.
>
> > ✅ Lesson 1 asks whether the hotter days of July 1973 in New York had more ozone in the air. Students load R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html), which hold one row per day from May to September 1973 ([Chambers et al. 1983](#ref-chambers1983graphical)). The ozone readings come from the New York State Department of Conservation. Students keep the 31 days of July, drop the 5 days with no ozone reading, and plot ozone against temperature. Then they change the month to August and run the code again. Lesson 2 returns to the line that kept the July rows.
>
> In the ✅ version, students meet the code for choosing rows as one step toward an answer, so lesson 2 explains something they have already used.

### 2.2.2 Choose data that every student can picture

Students should quickly see:

- what one row is;
- what each column records;
- why someone would ask the question.

If they cannot, they spend the lesson on the background of the data instead of on the method that the lesson teaches. Data from your own research look simple to you after years in the field, so you may skip the background that students need.

To choose a dataset:

- Start from the dataset that the [reference texts](#match-datasets-and-assignments-to-the-reference-texts) use. If students cannot picture its rows, replace it, and give that as the reason.
- Ask someone outside your field to look at the first rows and say what one row is.
- Prefer topics that students know from daily life, such as weather, travel, or housing.
- Look for data about the students’ own region, or about a current event.
- If the course needs specialist data, teach the background in a step of its own before the method.

> **NOTE:**
>
> **Example 4 (Replacing specialist data in a regression lesson)**  
>
> > ❌ The first regression lesson uses peak intensities from a mass spectrometer. Students must learn what a mass-to-charge ratio is before they can read a column name.
>
> > ✅ The first regression lesson uses the `Bikeshare` data from the [ISLR2 package](https://cran.r-project.org/web/packages/ISLR2/ISLR2.pdf) ([James et al. 2021](#ref-james2021islr2)). Each row is one hour of rentals from Capital Bikeshare in Washington, DC, and the columns record the weather and the number of people who rented a bike. The data hold a rescaled temperature, so the lesson first converts it back to degrees Celsius.
>
> A student who has never studied regression can already guess that rain lowers the count, and can compare that guess with the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model).

### 2.2.3 Vary the practice on one skill

Give several exercises on each skill, and change the case each time in a way that changes what the student must do. A student can finish ten copies of one exercise by repeating the first answer. Spread the exercises over class, lab, and homework, as the [rule to revisit earlier units](../chapters/exercises.llms.md#revisit-earlier-units-in-later-exercises) asks for whole units.

For example, exercises on choosing rows can ask for these cases:

- the rows that equal one value;
- the rows inside a range;
- the rows that meet two conditions at once;
- the rows where the variable is missing;
- a condition that no row meets.

Give feedback while the student is still working on the exercise. Where code can check an answer, supply the check with the exercise. [learnr](https://rstudio.github.io/learnr/) runs coding exercises in R tutorials and checks them with code that you supply, and [Otter Grader](https://otter-grader.readthedocs.io/) checks notebooks in Python or R. Write each failure message to say what the check expected and where to look, without giving the answer.

When one step of an analysis stays hard, write exercises on that step alone. Then have students use the step in a whole analysis, so they see again what it is for. Perkins asks for both a view of the whole and practice on the trouble spots ([Walker 2009](#ref-walker2009bat), principle 3).

To learn whether students understand a method, ask them to use it on a question from another subject. Perkins calls this principle “Play out of town”: a student who understands an idea can carry it to a new context ([Walker 2009](#ref-walker2009bat), principle 4). Do not name the method in the question, so that students must also recognize when it applies.

### 2.2.4 Explain the odd parts of a tool

Some features of a language look like mistakes to a newcomer. Say what the feature makes easier, or what problem it solved for its designers. A student who knows the reason is less likely to be frustrated by the feature or to avoid the tool.

To explain a feature:

- Look up the reason, and cite where you found it.
- If you find no source for the reason, say what the feature does, and do not guess why.

> **NOTE:**
>
> **Example 5 (Giving the reason for Python’s slices)**  
>
> > ❌ In Python, `x[0:3]` leaves out item 3. Remember to add one to the end.
>
> > ✅ In Python, `x[0:3]` stops before item 3. This choice makes `x[:3] + x[3:]` equal to `x`, as the [Python tutorial](https://docs.python.org/3/tutorial/introduction.html#text) points out. So you can split a list at any position without repeating or losing an item.
>
> The ✅ version replaces a fact to memorize with a property that students can use and test.

### 2.2.5 Prepare the notes for live coding

In class, pose the task as an exercise first. Then type its solution, and say why you write each line, while students type it too. A slide of finished code hides the order in which you wrote it and the errors you fixed on the way. Typing also slows you to a pace that students can follow.

To prepare for the class:

- Give students a starting file that loads the packages and the data.
- Put the finished code in the notes, so a student who falls behind can copy it and catch up.
- Bring a short list of steps, not a script to read aloud.
- When you make a mistake, read the error message aloud, and fix the code in front of the class.

### 2.2.6 Limit a project so that one rubric fits

A project lets students carry one analysis from raw data to a report. A class of open-ended projects is slow to grade, because each one needs its own standard. Fix some parts of the project, and leave the others to the student:

- Fix the parts that the rubric grades, such as the method, the language, or the length.
- Let students choose the question. Let them choose the dataset too, from a list or from their own research.
- Have students add to the project as the course goes on, applying each new method to their own data soon after they learn it.

> **NOTE:**
>
> **Example 6 (Limiting a final project)**  
>
> > ❌ Analyze any dataset with any method, and write a report.
>
> > ✅ Choose one dataset from the course list. Pose a question about an outcome variable with two values, such as yes and no. Answer it with a [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression), and report the answer in at most four pages.
>
> Under the ✅ prompt, students still ask different questions, but one rubric can grade how each report fits, checks, and interprets its model.

When students do the project in groups, give each group one Git repository: a shared folder in which the program Git records every change and who made it. The history shows what each member contributed, and on a site such as GitHub you can comment on single lines of code ([Fiksel et al. 2019](#ref-fiksel2019github)). Make each repository private, because it holds student work. If students have not programmed before, wait until the second half of the course to teach Git. The GitHub Classroom service that the authors of the cited paper used [closed in August 2026](https://github.blog/changelog/2026-08-27-github-classroom-deprecated), so create the repositories yourself, from one template.

> **NOTE:**
>
> Content adapted from rules 2, 3, 4, 6, 7, and 9 of Timbers and Çetinkaya-Rundel ([2026](#ref-timbers2026ten)). The advice to add to a project as the course goes on is adapted from rule 10 of the paper’s [preprint](https://arxiv.org/abs/2602.02874), which numbers the rules differently. The order of topics and the examples are new.

# 3 Match datasets and assignments to the reference texts

Students can ask an AI assistant for a complete solution to any homework problem, so a problem is no more secure for never having been published (Ezra, 2026-11-04). Choose assignments for their fit with the course, not for novelty.

- Use as an in-class example the dataset that the reference texts and the other instructors of the course use for that topic. Depart from it only for a stated reason.
- Assign as homework the kinds of exercise that the reference texts and the other instructors generally assign for that topic, and use the same datasets they do.
- When adapting an exercise, figure, or example from a source, analyze the dataset that the source uses, or follow the source’s own simulation recipe, and cite the source. Use a different dataset only when it is better for the point being taught, and say why in the pull request (Ezra, 2026-11-15).
- Keep assessment that must be secure, such as an exam, in a setting the instructor controls, because a take-home problem cannot be.

Check the reference text itself before naming its datasets. Open the chapter and list the dataset each section uses, rather than recalling them.

# 4 Use real data and compute every number

> **NOTE:**
>
> **Definition 1 (Toy example)** A **toy example** is an example whose [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) is small enough that a reader can check every number in it by hand, and that is chosen to show how a method works rather than for what its answer says about the world ([Wiktionary contributors 2026b](#ref-wiktionary_toy), [2026a](#ref-wiktionary_example)).

> **NOTE:**
>
> Content adapted from Wikipedia contributors ([2026](#ref-wikipedia_toy_problem)), reworded for data analysis. The source’s structure is not adapted.

> **NOTE:**
>
> **Example 7 (A toy example)** Finding the [least-squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) through the three points (0, 1), (1, 2), and (2, 4) is a [toy example](#def-toy-example). A reader can check by hand every number on the way to its slope of 1.5, and nobody needs that slope for its own sake. The same method then applies to a [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) collected in a study, with thousands of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s.

- Where an example needs data, use a real dataset instead of invented round numbers. Name its original source, link to where it is published, and cite it.
- Prefer real data to simulated data in data analysis examples and exercises, unless the example or exercise is a simulation study (Ezra, 2026-11-15). When adapting material from a source, [Match datasets and assignments to the reference texts](#match-datasets-and-assignments-to-the-reference-texts) says which dataset to use.
- Check whether a dataset is simulated before you present it as real data. Read its documentation, such as the help page of the package that ships it. Some teaching datasets look like records of real people but were generated: the [ISLR2 reference manual](https://cran.r-project.org/web/packages/ISLR2/ISLR2.pdf) describes `Default` and `Carseats` as simulated data sets. When the documentation says a dataset is simulated, pick a real one, or say in the text that the data are simulated (lds#3744, 2026-12-04).
- In a classification example, use an outcome whose classes are recorded in the data, such as a yes-or-no record or a category label. Do not make the classes by cutting a continuous variable at a threshold: the class boundary is then a choice of the writer, and the example teaches a classifier to recover that choice. For example, label cars by the region of origin that the `Auto` data records for each car, not by whether their fuel economy passes a cutoff (Ezra, 2026-12-04, on the support vector machine examples in lds).
- Show a dataset before analyzing it, with a printed look at its first rows and its structure.
- Show the data where it is first mentioned. Put a table of a few rows, or a plot of the variables, directly after the sentence that names the dataset, before any discussion of its features, the methods to apply to it, or the questions it raises. A reader who has seen the data can picture what the next slides describe, while a reader who has not must hold an abstract description in mind until the data appears. If the data are too large to show, show a sample or a summary figure. Link later mentions of the dataset back to this first display.
- Show a toy dataset, such as the few points of an exercise, as a table with one row per observation, not as a sentence that lists its values. A reader scans a table’s rows and columns at a glance, while a sentence makes the reader pair each input with its outcome in their head. A toy dataset’s table still needs a `#tbl-` label and a caption, as [Captions are captions, not headings](../chapters/paper-organization.llms.md#captions-are-captions-not-headings) requires of every table, and the prose refers to it by its label. A table inside an exercise or a list item is not exempt either.
- Never type or paste output. The page shows what the code printed when the page was rendered, and each number in the prose comes from inline code. A number typed into prose goes stale when the data or the code changes.

> **NOTE:**
>
> **Example 8 (Showing the data at first mention)**  
>
> > ❌ Slides 3 to 9 discuss the spam data’s 57 predictors, its class imbalance, and the loss [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) we will minimize. Slide 10 shows a table of the first rows.
> >
> > ✅ Slide 3 introduces the spam data and shows a table of its first rows and a plot of one predictor by class. Slides 4 to 10 discuss the predictors, the class imbalance, and the loss function, and refer back to that table and plot.
>
> The ✅ version lets every later slide refer to something the reader has already seen.

> **NOTE:**
>
> **Example 9 (Showing a toy dataset as a table)**  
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

# 5 Store structured data in structured formats

This rule applies to all teaching materials, in every course and every teaching repository.

- Keep a list or table of like items, such as courses, readings, channels or glossary [term](../chapters/defining-terms.llms.md#def-term)s, in a CSV, YAML or JSON file with one record per item. The page reads the file and builds the table or list with a short function, instead of holding a hand-written Markdown table.
- A data file can be counted, filtered, sorted and reused by another page, and a new row is a one-line change that a reviewer recognizes as a data change.
- List the file under the page’s `resources:` when the site publishes it.
- Convert an existing hand-written table in its own pull request, and render the page before and after to confirm that the output text is identical.
- A short list that no other page reads can stay as prose.

# 6 Pair exploratory data analysis with plots

- Make each exploratory data analysis exercise or lab include graphical methods, not only numerical summaries (Ezra, 2026-11-04). Pair the summary with a plot of the same quantity:
  - **A distribution:** a histogram or boxplot.
  - **A trend or a relationship:** a scatterplot or time plot.
- Do not limit an exploratory analysis to counts and correlations. A plot shows the shape, the outliers, and the trend that one number hides.
- Give each plot the figure treatment in [Make figures accessible](#make-figures-accessible).

# 7 Show each idea applied and in a figure

Connecting an abstract idea to a concrete case, and pairing words with a figure, both help students learn ([Pashler et al. 2007](#ref-pashler2007), recommendations 3 and 4).

- Give every definition, method and result at least one applied example that computes it on real data, so the reader sees what the idea does before or beside the algebra.

- Follow every abstract div directly with a concrete `#exm-` div. The rule covers each `#def-`, `#thm-`, `#lem-`, `#cor-` and similar div. The example of a related result does not exempt a definition: a theorem that uses a definition gets its own example, and so does the definition. An example that illustrates two divs is two examples. The two divs may be two definitions, or a definition and a result that follows from it. Split the example and put each half directly after its own div. Keep the original id on the half that matches the earlier div (Ezra, 2026-11-12, widened 2026-12-04). For example, one example of the bias and the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of a prediction, placed after the variance definition, leaves the bias definition with no example until after the next definition, so split it into an example of the bias after the bias definition and an example of the variance after the variance definition. Likewise, an example that shows what quasi-separated data look like and also what that does to [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression) is two examples: one of the data after the definition of quasi-complete separation, and one of the consequences after the result about the fit. The [ai-config rule](https://github.com/Morrison-Lab/ai-config/pull/4386) links here.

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

- Place each figure directly after the sentence that first refers to it. Do not refer to a figure, table, or result that appears later in the document, because the reader encounters the reference before the thing it points to. This rule is for teaching materials, which are reading copies. A journal submission may collect its figures at the end, as [Figures and tables](../chapters/paper-organization.llms.md#figures-and-tables) describes.

- Make each figure follow the accessibility rules below.

- Discuss and cross-reference every figure in the prose (Ezra, 2026-11-02). Cite it with `@fig-id`, and say what the reader should see in it. A figure that no sentence cites or interprets is decoration.

- Nest a figure that belongs to one example or exercise inside that `#exm-`, `#exr-` or `#sol-` div (Ezra, 2026-11-02). A figure outside the div leaves the example or exercise incomplete when the reader meets it alone, and moves with the wrong text when the page is reorganized. Leave a figure that several examples share outside every div, and cite it from each. The `check-figure-placement` workflow in [`gha`](https://github.com/Morrison-Lab/gha) reports, in a pull request, each figure on a changed line that no prose cites and each figure placed directly after an example, exercise or solution div without being inside it. A `<!-- figure-placement: allow -->` comment on the figure or inside its div suppresses the report for a shared figure ([gha#1378](https://github.com/Morrison-Lab/gha/pull/1378)).

- Pair every geometric claim with a figure nearby (Ezra, 2026-11-16). A claim such as “the loss function has elliptical contours” or “the penalty function has circular contours centered at the origin” asks the reader to see a shape, so show the shape in a plot or diagram within a few lines of the claim, and cite it with `@fig-id`. The `check-geometric-figures` workflow in [`gha`](https://github.com/Morrison-Lab/gha) reports, in a pull request, each added line that has no figure within 40 lines or in an enclosing div and says one of these: contour, ellipse, circle, level set, tangent line, hyperplane, decision boundary, perpendicular, “projects onto”, “geometrically”, or right angle. A `<!-- no-figure: reason -->` comment nearby exempts a claim that no figure can show ([gha#2044](https://github.com/Morrison-Lab/gha/issues/2044)). A check sees only that some figure is near. It cannot see that the figure shows the claim, so the Claude review checks that the figure draws the shapes the sentence names.

# 8 Introduce a specific case as a specific case

A sentence with an indefinite subject and a bare verb states a general fact: “A [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression) classifier has a decision boundary” holds for every such classifier. Used for one particular case, the same form claims something false, and the reader must guess that you meant only one.

- Use “a” or “any” with a bare verb only for a statement that holds in every case.
- Introduce a specific case with “Consider a …”, “Suppose a …”, or “Let … be …”, and give its particular values in the same sentence.
- Refer back to it with “the” or “this”, and not with “a” again.

This applies Grice’s maxims of Quality, because the sentence is not true as written, and of Manner, because it is ambiguous between one case and all of them ([Grice 1975](#ref-grice1975)).

> ❌ A binary logistic regression classifier in two dimensions has parameter vector $[-2, 1, 0.5]'$.
>
> ✅ Consider a binary logistic regression classifier in two dimensions with parameter vector $[-2, 1, 0.5]'$.

# 9 Make figures accessible

- Wrap each figure, including an interactive one, in a `#fig-` div with a caption.
- Give every plot alt text. For Observable Plot, set `ariaLabel`.
- Show the code that makes each figure, and let readers [fold it away](../chapters/teaching-code.llms.md#set-code-fold-by-what-the-code-does-and-whether-the-prose-mentions-it). Code folding does nothing for a cell that does not echo its code, so do not set `echo: false` on a cell you want students to read.
- Do not cross-reference an interactive figure from prose, because the PDF format renders no figure for it, so the reference has no target there (observed when rendering lecture notes to PDF).

# 10 Split a page before it grows too long

A page should load and finish rendering its math in under 5 seconds, and its scroll bar should not shrink to its smallest length (Ezra, 2026-10-31). The browser typesets every formula on a page, so a page with hundreds of formulas takes seconds to finish. A page tall enough to shrink the scroll bar to its minimum leaves the reader no way to see where they are in it.

- Split a page that fails either test into several pages, one coherent topic each. The [math prerequisites](https://morrison-lab.github.io/mds/) page on measures, for example, became six pages for this reason.
- Split along the headings that already divide the page, and give each new page its own title and a short introduction.
- Redirect each moved id to its new page, so links from other pages and other sites still reach the content. Do not leave a stub section behind: a heading whose body only says where its content went adds a numbered section and a slide that teach nothing (Ezra, 2026-12-11). A note that a section moved, if readers need one while a course runs, is one sentence in a section that has content of its own, and comes out when the course ends. The `check-stub-sections` check in [`gha`](https://morrison-lab.github.io/gha/reference/check-stub-sections.html) flags a stub section a pull request adds or edits.
- Link between the new pages where one page uses a concept that another page defines.
- Do not delete anything to shorten a page: move it to the page where it belongs.

The `check-page-length` check in [`gha`](https://github.com/Morrison-Lab/gha) ([gha#1377](https://github.com/Morrison-Lab/gha/pull/1377)) warns when a pull request adds to a page that, with its includes expanded, has more than 600 math expressions or 5000 source lines. Those limits are proxies, since the check does not run a browser. It warns only on pages a pull request touches, so split a long page when you next edit it, and do not sweep the others.

Put separate topics on separate pages too, even when the page holding both is not yet too long (Ezra, 2026-11-28). A reader who comes for one topic should not have to scroll past another to find it, and a page title can name one topic precisely where it can only list two.

- Test a page by asking whether its title needs “and” to join unrelated ideas. “Measuring Error and Feature Expansion” joins a family of metrics to a modeling technique, so it is two pages.
- Keep closely related material together: a definition, its examples, and the exercises that apply it are one topic.
- When two pages already cover the same topic, keep it on one of them and link to it from the other, rather than defining it twice.

Once the material spans several pages, open each page with a list of its prerequisites (Ezra, 2026-12-03, on lds#3653): the definitions and [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) on other pages that the page uses. A reader who arrives from a search or a link can then see what to review before reading on.

- List the direct prerequisites, each linked to the div that states it, and group them by the page that holds them, in the order of the site’s sidebar.
- Fold the list in a collapsed callout, so a reader who knows the material can pass over it.
- Generate the list from the cross-references the page already makes, as lds does from its dependency graph, rather than typing it, so it stays in step with the page.

# 11 Keep sibling headings to about five

Aim for at most about five sibling headings under one parent heading, and split or group the headings when there are more than seven (Ezra, 2026-11-02). Sibling headings are headings of the same level under the same parent. The top-level headings of a page or book chapter count as siblings under the page.

A reader who scans a list of headings holds the whole list in mind while choosing among them. Miller’s [“magical number seven, plus or minus two”](https://en.wikipedia.org/wiki/The_Magical_Number_Seven,_Plus_or_Minus_Two) is the classic estimate of how many items a person can hold at once. Cowan’s [reconsideration](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/magical-number-4-in-shortterm-memory-a-reconsideration-of-mental-storage-capacity/44023F1147D4A1D44BDC0AD226838496) puts the capacity nearer four chunks. Those estimates concern memory, and a reader can look at a table of contents again, so the limit is a guideline and not a hard rule. Aim for five so that the guideline still holds when a few headings are added later.

- Group related sibling headings under a new parent heading that names what they share.
- Split a page with too many top-level headings into several pages, as in [Split a page before it grows too long](#split-a-page-before-it-grows-too-long).
- Leave a list of parallel parts, such as one heading per lab or per week, alone when the parts have no natural grouping, and say in the introduction how many there are.
- Do not delete a heading to meet the guideline: move its content under the heading it belongs to.

The `check-heading-siblings` check in [`gha`](https://github.com/Morrison-Lab/gha) ([gha#1390](https://github.com/Morrison-Lab/gha/pull/1390)) warns when a pull request adds a heading to a group of more than seven siblings. It warns only on pages a pull request touches, so regroup a page when you next edit it, and do not sweep the others.

# 12 Fold a one-paragraph section into its neighbor

Give a heading to a point that can stand alone, and fold a section of a single short paragraph into the section it qualifies or follows (Ezra, 2026-11-02). A heading that opens a one-paragraph section adds an entry to the list of headings and gives the reader nothing to find there. This is a guideline, not a minimum length: a definition, a distinct step or a named result can be short.

- Merge a caveat into the section it qualifies. If it qualifies a whole list, put it in the closing section on how to use the list.
- Use a callout for an aside to one nearby claim.
- Use a footnote for a minor qualification.
- If a point is one of several parallel points, make it an item in the parent’s list.
- Do not delete the content: move it to the section it belongs to.

# 13 Structure slides for the reader

- Check the rendered slides, not only the web page. Slides need the same boxes and colors on theorem-type and callout divs that the web page has, so a reader can see where a definition ends and the commentary begins.
- Put a list of three or more phrases in a bullet list, as [Put lists in bullet points](../chapters/conciseness.llms.md#put-lists-in-bullet-points) describes.
- Show every proof on the slides. Do not wrap a proof in `{.content-hidden when-format="revealjs"}`. Remove an existing wrapper from a proof when you edit the file for another reason, and do not sweep the others (Ezra, 2026-10-29).
- Put each named example in an `#exm-` div.
- Put on a slide only what you want the audience to look at. Put an example in an `#exm-` div and short commentary in a `#rem-` div, because a `::: notes` div is plain text without a box on the web page.
- Put a long paragraph of commentary in a remark that is also speaker notes: `::: {#rem-name .remark .notes}`. Reveal.js shows it only in speaker view, so the audience does not have to read it, and the web page shows it as a boxed remark. Readers who did not attend the lecture use the web page, so nothing is lost, and nothing is said twice. Give a long paragraph a separate short `#rem-` div only when the slide needs a takeaway to look at.
- Add structure only where content has a shape. Do not put a heading over a single item, or over the same topic as the heading just before it.
- Aim to fit each slide on one screen, even when the deck sets `scrollable: true` (Ezra, 2026-12-15), but do not force it (Ezra, 2026-12-19). The audience sees one screen at a time, and a slide that scrolls hides its lower half while the speaker talks about the upper half. Change a long slide only where the change makes the slide better in its own right: a slide break at a natural seam between two blocks, a figure that reads as well at a smaller size, or a long paragraph that belongs in a speaker-notes remark. None of these comes first. Do not shrink a figure, cut prose, or add several slide breaks only to make a slide fit. A slide that scrolls is better than a slide whose content got worse.
  - **Writer:** after adding content to a page, look at each of its slides in the rendered deck. Where one runs past the bottom of the screen, make a change of the kind above if one suits the content. Otherwise leave the slide long and say why in the pull request’s description.
  - **Reviewer:** flag a slide that scrolls in the rendered deck of a page the pull request changed only when you can name a change of the kind above that keeps its content whole. Accept a long slide whose pull request’s description says why it stays long. As of 2026-12-16, gha’s `check-slide-overflow` check, proposed in [gha#2478](https://github.com/Morrison-Lab/gha/pull/2478), is to measure each slide of the rendered decks in a headless browser and report the ones taller than the screen.
- Keep body text off section and title slides. Reveal.js centers those slides vertically and does not scroll them, so long text is clipped at the top and bottom of the screen (observed in lecture slides rendered with Quarto). Put a slide break after the heading and move the text onto content slides.

# 14 Give each concept in a note sheet its own row

A note sheet is a reference table of formulas with brief labels and no prose. This is one case of [building every unit from smaller atomic units](../chapters/note-units.llms.md#build-every-unit-from-smaller-atomic-units). Give each concept its own row. A row holds one formula and one short label.

- Never put two definitions in one row.
- Never merge rows to save space. Find the room another way, such as a smaller table font or a second table beside the first.
- Never put notation or assumptions inside a label. Give each assumption its own row, and state the notation once in its own row.
- Write each formula in its most compact form, built from pieces that have their own rows (see [Making expressions concise](../chapters/notation.llms.md#making-expressions-concise)).

The same rule applies to every other reference table, such as a table of notation.

> **NOTE:**
>
> **Example 10 (Splitting a merged row)**  
>
> > ❌ Row: `Dot product, sample mean`, with both formulas in one cell.
> >
> > ✅ Rows: `Dot product` with its formula, then `Sample mean` with its formula.
>
> The ❌ row makes the reader find where one concept ends and the next begins. The ✅ rows let the reader find one formula by one label.

# 15 Order a note sheet from complex sections to atomic rows

A note sheet’s sections and its rows run in opposite directions (Ezra, 2026-11-12):

- **Sections:** put the most complex material first and the most atomic last. Follow, roughly, the order of the notes sites and of the chapters within each, read in reverse: course topics before statistics, then probability, then mathematics. A short table of constants, such as values of logarithms, goes last.
- **Rows within a table:** put the most atomic row first, so each row uses only notation that a row above it defines.
- **Symbols:** name a compound object once from its parts, then write its short symbol in every later row. For example, define the design matrix from the design function once, and write the design matrix alone in the predictions and the normal equations.
- **Layout:** leave no blank space inside the sheet. Do not force a page break; let the sections flow, and keep only a guard that stops a section label from sitting alone at the foot of a page. Leftover space then falls at the end of the sheet.
- **Labels:** put each table’s label closer to its own table than to the table above it.

Atomic rows come first within a table because a reader scans a table from the top, and a row that uses a symbol defined below it sends the reader down the table to find it.

> **NOTE:**
>
> **Example 11 (Reordering a gradient descent table)**  
>
> > ❌ Rows: `Gradient descent update`, `Step size`, `Gradient`, `Power rule`.
> >
> > ✅ Rows: `Power rule`, `Gradient`, `Step size`, `Gradient descent update`.
>
> The ❌ table opens with an update rule that uses the step size and the gradient, which only the rows below it define. In the ✅ table, every row uses only the rows above it.

# 16 Talk about the ideas, not the notes

When a [term](../chapters/defining-terms.llms.md#def-term) is defined on another page or in another site, state the idea in the sentence and link the term. Do not write about where the definition lives.

- Write “the bias of an estimator”, linked to its definition, not “the statistics notes define the bias of an estimator”.
- Do not write “see the probability notes” or “as in our notes”. The link already says where the term lives.
- Name a remark by the idea it holds, such as “Bias of a prediction”, not “Bias of a prediction in the statistics notes”.

Students read concepts, not the structure of the site. A sentence about which notes define a term adds no content, and it goes stale when the definition moves.

The same holds inside a page. Focus on the content of the notes, not on their structure (Ezra, 2026-11-02). When a part refers back to an earlier exercise, example, or result, name the specific objects it reuses instead of pointing at the exercise as a whole. “Use the setup of Exercise 1” makes the reader reread the exercise to learn which data, variables, or model the part needs.

> **NOTE:**
>
> - ❌ “Use the setup of Exercise 1.”
> - ✅ “Use the WCGS data, with outcome $\Outvar$ (coronary heart disease) and predictor $\Predvar$ (behavior pattern) from Exercise 1.”

Keep the cross-reference so that the reader can look up the full statement, and add the names of the reused data, variables, parameters, or model. When the notes define a dataset in its own callout, link the dataset by that callout’s id instead of describing it again, and put the link on the dataset’s name. Quarto renders `@dat-wcgs` as “Dataset 1” in the link text, so write the dataset name as the link text, as in `[WCGS data](#dat-wcgs)`, not “the WCGS data (`@dat-wcgs`)” (Ezra, 2026-11-04; see “Link the words, not a trailing citation” in `chapters/citations-evidence.qmd`). Prefer a self-contained sentence when the part needs only one or two of those objects.

Describe each dataset once, in its own dataset callout with a linkable id (`#dat-<name>`), never in a definition div, because a dataset is not a term with a defining equation (Ezra, 2026-11-02). The callout gives:

- the cited original source;
- the outcome and the predictors, described in words;
- where to get a copy of the data.

# 17 Refute common misconceptions

When a topic has a well-known misconception, state the misconception, say that it is wrong, and explain the correct idea. A text written this way is a *refutation text*. Across two decades of science-education studies, students who read refutation texts were more likely to give up a misconception than students who read an ordinary explanation of the correct idea ([Tippett 2010](#ref-tippett2010)). An explanation that never mentions the misconception lets the reader keep both ideas.

- Name the misconception in the words that students use.
- Say plainly that it is wrong.
- Show why it fails, with an example or a counterexample.
- Put the refutation where the concept is defined or first used, so the reader meets the correction together with the concept.

> **NOTE:**
>
> **Example 12 (Refuting a misreading of the p-value)**  
>
> > ❌ The p-value is the probability, computed under the null hypothesis, of a test statistic at least as extreme as the one observed.
> >
> > ✅ The p-value is the probability, computed under the null hypothesis, of a test statistic at least as extreme as the one observed. A common misreading takes the p-value to be the probability that the null hypothesis is true. That misreading is wrong. The p-value is computed by assuming that the null hypothesis is true, so it cannot also be the probability that the null hypothesis is true.
>
> The ❌ version is correct, but a student who already holds the misreading can fit the definition to it without noticing the conflict.

# 18 Write grading rubrics as checklists

Structure the rubric for most STEM questions as a checklist (Ezra, 2026-10-26). A grader then marks each item as earned or not, and the points are the sum of the earned items. A rubric written as a paragraph makes the grader reconstruct the items, and two graders reconstruct different items.

- Write one checklist item per observable criterion, and put its points first.
- Make the points of the items sum to the question’s points, and state that total in the line that introduces the checklist.
- Write each item so that it is either met or not met. Name the answer or the evidence that meets the criterion, as in “cites the gap between training and CV MSE”.
- List an acceptable alternative answer as a sub-bullet without points under the item it also satisfies, so the items still sum to the question’s points. Do not put the alternative in a separate paragraph.
- Keep the rubric in the solution, after the answer, so a course that withholds solutions from students withholds the rubric too.
- Use another structure when a question has no separable criteria, such as a single holistic judgment of a proof’s rigor.
- Turn the rubric of a report or project into a checklist for peer review ([Timbers and Çetinkaya-Rundel 2026](#ref-timbers2026ten), rule 8). Remove the points, and remove any item that gives away an answer. Ask each reviewer to check the items that the draft meets and to write a comment on each item left unchecked. The checklist tells a new reviewer what to look for.

> **NOTE:**
>
> **Example 13 (A rubric as a checklist)**  
>
> > ❌ Grading (6 points): two for $\vec r$, one for $\dprod{\vx}{\vec r} = 0$, three for “orthogonal” with its link to the normal equation.
>
> > ✅
> >
> > ``` markdown
> > Grading (6 points):
> >
> > - [ ] 2 points: gives $\vresid = \tp{[-1, -1, 1]}$.
> > - [ ] 1 point: computes $\dprod{\vx}{\vresid} = 0$.
> > - [ ] 3 points: says $\vresid$ is orthogonal to $\vx$
> >   and links this orthogonality to the normal equation.
> > ```
>
> The checklist shows the grader each item to mark and lets a script check that the points sum to the total.

# 19 Credit other courses without summarizing them

- Write your own version of another course’s material, and credit the source in a collapsed `.callout-note` titled “Source”, not in running prose. [Adapting another course’s material](../chapters/citations-evidence.llms.md#adapting-another-courses-material) gives the details, including when a `::: notes` div is a safe alternative.
- Quote the primary source directly, and check the wording and page against the original. [Quote the original](../chapters/citations-evidence.llms.md#quote-the-original) explains why.
- Title a section by its topic, not by its author or course. [Put the content first](../chapters/citations-evidence.llms.md#put-the-content-first) explains why.
- Where the book is the subject rather than its authors, name the book by its title, because a bare citation key renders as the author list.

# 20 Rules that apply to all writing

These rules from the other chapters apply to teaching materials as to any other writing:

- [start a sentence with its subject](../chapters/conciseness.llms.md#lead-with-the-subject);
- [name the referent](../chapters/grammar.llms.md#demonstrative-pronouns) instead of a bare demonstrative;
- [say which thing](../chapters/word-choice.llms.md#say-which-thing);
- [state the literal claim](../chapters/word-choice.llms.md#avoid-vague-and-metaphorical-language) instead of an idiom;
- [avoid clichés](../chapters/avoid-cliches.llms.md).

Back to top

## References

Chambers, John M., William S. Cleveland, Beat Kleiner, and Paul A. Tukey. 1983. *Graphical Methods for Data Analysis*. Wadsworth & Brooks/Cole.

Fiksel, Jacob, Leah R. Jager, Johanna S. Hardin, and Margaret A. Taub. 2019. “Using GitHub Classroom to Teach Statistics.” *Journal of Statistics Education* 27 (2): 110–19. <https://doi.org/10.1080/10691898.2019.1617089>.

Freeman, Scott, Sarah L. Eddy, Miles McDonough, et al. 2014. “Active Learning Increases Student Performance in Science, Engineering, and Mathematics.” *Proceedings of the National Academy of Sciences* 111 (23): 8410–15. <https://doi.org/10.1073/pnas.1319030111>.

Grice, H. Paul. 1975. “Logic and Conversation.” In *Syntax and Semantics 3: Speech Acts*, edited by Peter Cole and Jerry L. Morgan. Academic Press.

James, Gareth, Daniela Witten, Trevor Hastie, and Robert Tibshirani. 2021. *An Introduction to Statistical Learning: With Applications in r*. 2nd ed. Springer. <https://doi.org/10.1007/978-1-0716-1418-1>.

Pashler, Harold, Patrice M. Bain, Brian A. Bottge, et al. 2007. *Organizing Instruction and Study to Improve Student Learning*. {IES} Practice Guide NCER 2007-2004. National Center for Education Research, Institute of Education Sciences, U.S. Department of Education. <https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/20072004.pdf>.

Timbers, Tiffany A., and Mine Çetinkaya-Rundel. 2026. “Ten Simple Rules for Teaching Data Science.” *PLOS Computational Biology* 22 (6): e1014338. <https://doi.org/10.1371/journal.pcbi.1014338>.

Tippett, Christine D. 2010. “Refutation Text in Science Education: A Review of Two Decades of Research.” *International Journal of Science and Mathematics Education* 8 (6): 951–70. <https://doi.org/10.1007/s10763-010-9203-x>.

Walker, Ruth. 2009. *Education at Bat: Seven Principles for Educators*. Usable Knowledge, Harvard Graduate School of Education. <https://www.gse.harvard.edu/ideas/usable-knowledge/09/01/education-bat-seven-principles-educators>.

Wikipedia contributors. 2026. *Toy Problem — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Toy_problem>.

Wiktionary contributors. 2026a. *Example — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/example>.

Wiktionary contributors. 2026b. *Toy — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/toy>.
