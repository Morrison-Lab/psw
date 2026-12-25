# Writing for teaching

Code

Published

Last modified: 2026-12-24 17:54:13 (PST)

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

The rest of this chapter gives the rules for teaching materials. The chapters on [paper organization](../chapters/paper-organization.llms.md) and [manuscript submission](../chapters/manuscript-submission.llms.md) give the rules for papers.

# 2 Build the lecture from exercises and solutions

Active learning, in which students work through tasks themselves during class, improves exam performance over lecture alone ([Freeman et al. 2014](#ref-freeman2014active)). A practice guide from the Institute of Education Sciences rates the evidence as strong for two related practices: quizzes that bring students back to key content, and deep explanatory questions such as “why” and “how do you know” ([Pashler et al. 2007](#ref-pashler2007), recommendations 5b and 7). The exercise-first structure is this guide’s own convention for putting that result into practice. Pose each task as an exercise, give students time to try it, and then show the solution.

## 2.1 Pair each exercise with its solution

- Pose every data manipulation or analysis as an exercise, and show the code in the solution. Do not show the code first and explain it afterwards. The [first lesson](#start-the-course-with-a-whole-analysis) is an exception, because students cannot write the code yet.

- Pose every calculation, derivation, or proof as an exercise, and put the worked steps in the solution.

- Ask the question that a definition or theorem answers before stating it. The solution answers informally, in plain words, and the formal `#def-` or `#thm-` div follows the solution div.

- Restate every result that a solution first derives in its own theorem-type div (`#thm-`, `#lem-`, `#cor-` or `#prp-`) after the exercise (Ezra, 2026-10-29). The solution shows the working, and the theorem div states the result by itself, so a reader can find and cite it. The `check-restated-results` workflow in [`gha`](https://github.com/Morrison-Lab/gha) warns about a derivation solution that a pull request edits and that no theorem-type div follows ([gha#1309](https://github.com/Morrison-Lab/gha/issues/1309)). The check never sweeps existing content: restate the result when you edit the passage anyway. `<!-- restated-ok: reason -->` in the solution exempts a result that is stated elsewhere. A restated theorem passes review only when it meets these four conditions:

  - **The proof is complete.** It derives the result step by step, or cites earlier results, or says only `By @sol-x.`, where `@sol-x` derives this result just before the theorem (Ezra, 2026-12-23). The [Cite results, not solutions](../chapters/mathematical-writing.llms.md#cite-results-not-solutions) section says when that citation is enough.
  - **The statement uses only defined symbols.** Every symbol in it is defined in the statement itself or in an earlier div.
  - **The first use of each [term](../chapters/defining-terms.llms.md#def-term) is linked** to the div that defines it.
  - **Each source line holds one clause**, as the semantic line break rule requires.

- Give each bottom-level prompt its own `#exr-` div and its own `#sol-` div, in order, rather than one exercise with parts (a) through (e). Any exercise with several parts is split, however the parts are marked: letters, numbers or bullets. Put the shared setup in the first exercise, and begin each later exercise by citing it, as in “Make the assumptions of the first exercise.” Later exercises can use earlier results through cross-references.

- Split the solution the same way as its exercise (Ezra, 2026-10-28). Each `#sol-` of a split exercise answers only its own `#exr-`, takes its slug from that exercise (see the slug rule below), and sits in its own subfile after its exercise. This covers code: a lab solution puts each step’s code, output and figure in the solution of the exercise that asks for it, not all in the first solution. A solution does not label parts such as “(b)” or “Part 2”, and does not draw a figure that a later exercise asks for. Code that a later part needs stays in the earliest solution that needs it, because the page shares one session per language. The `check-split-solutions` workflow in [`gha`](https://github.com/Morrison-Lab/gha) enforces this ([gha#1290](https://github.com/Morrison-Lab/gha/issues/1290)).

- Make each exercise ask for one thing (Ezra, 2026-10-27). A prompt that says “compute the slope, and compare it with the fitted value” asks for two things, so split it into two exercises, each with its own solution. Split a list item or step inside an exercise the same way, into separate exercises. Phrases such as “and then”, “and also”, and “and compare” mark a second ask. So does a yes-or-no question followed by “Explain why or why not.” A review of a question-bank exercise flagged that form on 2026-11-20. Ask for the answer and its reason in one instruction instead, such as “Explain whether the new total could be smaller than the old one.”

- Put the instruction or question of an exercise in its own paragraph, apart from the scenario information (Ezra, 2026-11-02). The scenario paragraphs give the data, the setting and the definitions that the exercise needs, and the last paragraph asks the question or gives the instruction (“Show that …”, “Which model …?”). Every exercise ends with that question or instruction (Ezra, 2026-11-09): a figure, table, or other scenario content goes before it, never after it, and the instruction does not wait in the solution. A reader scanning for the task then finds it without rereading the setup. A paragraph that runs from the scenario into the task hides the task. The [`check-exercise-question-paragraph`](https://github.com/Morrison-Lab/gha/tree/main/check-exercise-question-paragraph) check fails a pull request that adds such a paragraph. Put `<!-- question-paragraph-ok: reason -->` inside an exercise that it misreads.

- Open an exercise’s instruction with the verb for the task, never “Write the …”, “Write a …”, or “Write an …”. “Write” does not say whether the reader should derive a result, express a quantity in other terms, or show a claim holds, so two readers answer different questions. Say “Derive”, “Express … in terms of …”, “Prove …”, or “Compute …”, whichever the solution does. The [`check-write-idiom`](https://github.com/Morrison-Lab/gha/tree/main/check-write-idiom) check flags a line that opens this way.

  > ❌ Write the total of 2, 4, and 6.
  >
  > ✅ Compute the total of 2, 4, and 6.

- On slides, put a slide break between an exercise and its solution, so the prompt is on screen alone while students work.

- Give each solution the slug of its exercise, with `sol-` in place of `exr-`.

- Put a hint in a callout titled “Hint” inside the exercise div, not in italic text.

- Give every exercise a hint that links to the sections of the notes it draws on (Ezra, 2026-11-04), in a lab as in a homework. Where an exercise asks for code, link the section of the programming primer that introduces each command it needs, and link each definition or result the exercise rests on. Use a direct anchor link on the longest phrase that names the thing, as [Link the words, not a trailing citation](../chapters/citations-evidence.llms.md#link-the-words) describes. The hint points the reader to the material and does not give the answer.

- Where the solution has a tab for each language, a hint that names a command of one language names the other language’s counterpart too (Ezra, 2026-11-04). Say which language each command belongs to, as in “`.predict` in Python, `predict()` in R”, and link the primer example whose tabs show both. A reader working in the other language otherwise finds only a name that does not exist in their language.

- Give each exercise the background that its title implies, and say why the reader should care (Ezra, 2026-10-29). Whatever the title tells the reader about the object, the body also says: name the object, link its definition, and say where it arises and what it is used for. For a title such as “Maximizing a gamma-family kernel”, the body says what a gamma distribution and its kernel are, and that maximizing the kernel finds the mode without computing the normalizing constant. A body that only restates the formula leaves a reader who skipped the title with a formula and no reason to care. The first exercise of a split series carries the background, and each later exercise begins by citing it, as the splitting rule above says.

> **NOTE:**
>
> **Example 1 (Asking before defining)**  
>
> > ❌ **Generalization** is the ability of a model to perform well on new data.
>
> > ✅
> >
> > ``` markdown
> > ::: {#exr-generalization}
> > What does it mean for a model to generalize?
> > :::
> >
> > ::: {#sol-generalization}
> > A model generalizes when it predicts well on data it was not fit to.
> > :::
> >
> > ::: {#def-generalization}
> > (the formal definition)
> > :::
> > ```
>
> The revised version lets students attempt the idea before they see the formal definition.

## 2.2 Order each page from its problem to its answer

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

  This order combines the rules to [ask before defining](#ask-before-defining), to [lead with the simplest correct form of a definition](#lead-with-the-simplest-correct-form-of-a-definition), and to [show each idea applied and in a figure](#show-each-idea-applied-and-in-a-figure).

- **Close the page by answering its motivating problem.** After the last section, return to the problem in a short exercise and solution, and answer it with the ideas the page defined. Do not end with a recap that restates the page: the answer to the problem is the recap.

To check a page, read only these parts of it, in order:

- its motivating problem;
- the first and last paragraphs of each section;
- its closing answer.

Those parts alone should read as one argument. A section whose opening paragraph does not follow from the text before it is out of order, or answers a question that no earlier text raised.

> **NOTE:**
>
> **Example 2 (Opening a page with a real failure)**  
>
> > ❌ A page on loop invariants opens with its first section, which defines a precondition and a postcondition.
>
> > ✅ A page on loop invariants opens with an exercise. It recounts how [Zune 30](https://en.wikipedia.org/wiki/Zune#First_generation) music players froze on December 31, 2008, when a clock driver mishandled the last day of a leap year. It shows the loop that converts a day count to a year, and asks what the loop does on day 366 of a leap year. The solution traces the loop on that day and finds that each pass leaves its variables unchanged, so the loop never stops, although it gives the right year on every other day. The page then asks what a proof would need to show that a loop stops, and that it stops with the right answer.
>
> In the ❌ version, the reader meets two definitions before learning why a loop needs a proof at all. In the ✅ version, a loop that is right on almost every date froze real devices, so the reader wants the tools that the sections then define. The [loop invariants chapter of mcs](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html) opens this way.

> **NOTE:**
>
> **Example 3 (Ending a section with the question that the next one answers)**  
>
> A page fits a [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) model of coronary heart disease on behavior pattern in the [Western Collaborative Group Study](https://morrison-lab.github.io/lds/chapters/classification-problems.html#dat-wcgs).
>
> > ❌ The first section ends with the [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) coefficient of behavior pattern. The next section opens: “The ratio of the [odds](https://morrison-lab.github.io/pds/probability-basics.html#def-odds) of two groups is their odds ratio.”
>
> > ✅ The first section ends: “The fitted coefficient of behavior pattern is a difference in log odds, a scale on which few readers can judge whether a difference is large.” The next section opens: “How many times higher are the odds of coronary heart disease for men with type A behavior than for men with type B behavior? The odds ratio answers this question.”
>
> In the ❌ version, the second section starts a new topic, and the reader has to guess why the odds ratio comes next. In the ✅ version, the first section ends on what its fitted coefficient cannot show, and the second section opens with the question that the odds ratio answers.

## 2.3 Plan the lessons before writing the pages

Before writing the pages of a data analysis course, choose its first lesson, datasets, exercises, and project.

### 2.3.1 Start the course with a whole analysis

In the first lesson, have students answer one real question from start to finish:

1.  load a dataset;
2.  keep the rows that the question needs;
3.  plot the answer.

Students cannot write this code yet, so the first lesson is an exception to the [rule that code belongs in the solution](#pair-each-exercise-with-its-solution). Supply the code, and explain only as much of it as the question needs. Later lessons return to each step in detail. A course that opens with several weeks of syntax asks students to learn the tools before they have seen what the tools are for. Such a course risks what David Perkins calls *elementitis*: students learn the parts of a subject and never put them together. His first principle is to have beginners play a junior version of the whole game, as children play baseball on a smaller diamond ([Walker 2009](#ref-walker2009bat)).

To plan the first lesson:

- Choose a question that one plot or one short table answers.
- Keep the code to a few lines that a beginner can run.
- Ask students to change one part of the code, such as the month or the variable, and to say what changed in the plot.
- List what the first lesson leaves unexplained, and check that a later lesson explains each item.

> **NOTE:**
>
> **Example 4 (Answering a question in the first lesson)**  
>
> > ❌ Lessons 1 to 3 cover data types, vectors, and lists. Students draw their first plot in lesson 4.
>
> > ✅ Lesson 1 asks whether the hotter days of July 1973 in New York had more ozone in the air. Students load R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html), which hold one row per day from May to September 1973 ([Chambers et al. 1983](#ref-chambers1983graphical)). The ozone readings come from the New York State Department of Conservation. Students keep the 31 days of July, drop the 5 days with no ozone reading, and plot ozone against temperature. Then they change the month to August and run the code again. Lesson 2 returns to the line that kept the July rows.
>
> In the ✅ version, students meet the code for choosing rows as one step toward an answer, so lesson 2 explains something they have already used.

### 2.3.2 Choose data that every student can picture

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
> **Example 5 (Replacing specialist data in a regression lesson)**  
>
> > ❌ The first regression lesson uses peak intensities from a mass spectrometer. Students must learn what a mass-to-charge ratio is before they can read a column name.
>
> > ✅ The first regression lesson uses the `Bikeshare` data from the [ISLR2 package](https://cran.r-project.org/web/packages/ISLR2/ISLR2.pdf) ([James et al. 2021](#ref-james2021islr2)). Each row is one hour of rentals from Capital Bikeshare in Washington, DC, and the columns record the weather and the number of people who rented a bike. The data hold a rescaled temperature, so the lesson first converts it back to degrees Celsius.
>
> A student who has never studied regression can already guess that rain lowers the count, and can compare that guess with the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model).

### 2.3.3 Vary the practice on one skill

Give several exercises on each skill, and change the case each time in a way that changes what the student must do. A student can finish ten copies of one exercise by repeating the first answer. Spread the exercises over class, lab, and homework, as the [rule to revisit earlier units](#revisit-earlier-units-in-later-exercises) asks for whole units.

For example, exercises on choosing rows can ask for these cases:

- the rows that equal one value;
- the rows inside a range;
- the rows that meet two conditions at once;
- the rows where the variable is missing;
- a condition that no row meets.

Give feedback while the student is still working on the exercise. Where code can check an answer, supply the check with the exercise. [learnr](https://rstudio.github.io/learnr/) runs coding exercises in R tutorials and checks them with code that you supply, and [Otter Grader](https://otter-grader.readthedocs.io/) checks notebooks in Python or R. Write each failure message to say what the check expected and where to look, without giving the answer.

When one step of an analysis stays hard, write exercises on that step alone. Then have students use the step in a whole analysis, so they see again what it is for. Perkins asks for both a view of the whole and practice on the trouble spots ([Walker 2009](#ref-walker2009bat), principle 3).

To learn whether students understand a method, ask them to use it on a question from another subject. Perkins calls this principle “Play out of town”: a student who understands an idea can carry it to a new context ([Walker 2009](#ref-walker2009bat), principle 4). Do not name the method in the question, so that students must also recognize when it applies.

### 2.3.4 Explain the odd parts of a tool

Some features of a language look like mistakes to a newcomer. Say what the feature makes easier, or what problem it solved for its designers. A student who knows the reason is less likely to be frustrated by the feature or to avoid the tool.

To explain a feature:

- Look up the reason, and cite where you found it.
- If you find no source for the reason, say what the feature does, and do not guess why.

> **NOTE:**
>
> **Example 6 (Giving the reason for Python’s slices)**  
>
> > ❌ In Python, `x[0:3]` leaves out item 3. Remember to add one to the end.
>
> > ✅ In Python, `x[0:3]` stops before item 3. This choice makes `x[:3] + x[3:]` equal to `x`, as the [Python tutorial](https://docs.python.org/3/tutorial/introduction.html#text) points out. So you can split a list at any position without repeating or losing an item.
>
> The ✅ version replaces a fact to memorize with a property that students can use and test.

### 2.3.5 Prepare the notes for live coding

In class, pose the task as an exercise first. Then type its solution, and say why you write each line, while students type it too. A slide of finished code hides the order in which you wrote it and the errors you fixed on the way. Typing also slows you to a pace that students can follow.

To prepare for the class:

- Give students a starting file that loads the packages and the data.
- Put the finished code in the notes, so a student who falls behind can copy it and catch up.
- Bring a short list of steps, not a script to read aloud.
- When you make a mistake, read the error message aloud, and fix the code in front of the class.

### 2.3.6 Limit a project so that one rubric fits

A project lets students carry one analysis from raw data to a report. A class of open-ended projects is slow to grade, because each one needs its own standard. Fix some parts of the project, and leave the others to the student:

- Fix the parts that the rubric grades, such as the method, the language, or the length.
- Let students choose the question. Let them choose the dataset too, from a list or from their own research.
- Have students add to the project as the course goes on, applying each new method to their own data soon after they learn it.

> **NOTE:**
>
> **Example 7 (Limiting a final project)**  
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

# 3 Build every unit from smaller atomic units

Make every unit of analysis as concise and minimal as possible. The units are mathematical expressions and divs of every kind: definitions, theorems, lemmas, corollaries, examples, remarks and proofs. When a unit grows complicated, do not write the complexity into it. Abstract the complexity out into smaller, atomic definitions, results and expressions, each with its own name and identifier, and glue the pieces together with hyperlinks.

This is the compositional approach of [modular programming](https://en.wikipedia.org/wiki/Modular_programming): a program is built from small, single-purpose modules that call one another, and a maintainer changes one module without reading the rest. The notes work the same way. A theorem links to the definitions it uses, a proof links to the lemmas it uses, and an expression is written with the named pieces it is built from.

- A display holds one idea. Name each meaningful sub-expression, give it a macro, and build the display from the names (see [Making expressions concise](../chapters/notation.llms.md#making-expressions-concise)).
- A div holds one [term](../chapters/defining-terms.llms.md#def-term) or one result. Move a second term, a side property or a long argument into its own div, and link to it from the place that needs it (see [Give each defined term its own div](#give-each-defined-term-its-own-div)).
- A theorem-type div states the result and its hypotheses, and no reasoning. Words that justify the claim (“so”, “because”, “hence”, “therefore”, “since”) belong in the proof.
- Never put a result in a `#rem-` div. A remark holds commentary: motivation, history, a limit on the scope of a statement, how to read a result. When a remark states something that is true, such as an equation with its conditions, move the statement into a `#thm-`, `#lem-`, `#cor-`, or `#prp-` div with its proof, and leave the commentary in the remark, which links to the result (Ezra, 2026-11-07). An example pointer or a worked number is not a result: put it in an `#exm-` div.
- A remark makes one point. When a remark makes two points that a reader could need separately, split it into two remarks, each titled by its own idea, and link from one to the other when one builds on the other (Ezra, 2026-11-12).
- A proof states the lemmas it needs and links to them, instead of deriving them in the middle of the argument.
- Extract a lemma wherever feasible. When a proof, solution or example states a general fact that does not depend on its setting, such as $\E{Z^2} = \var{Z} + \sqf{\E{Z}}$ for any random variable $Z$, give the fact its own lemma div before its first use, and link to it from each place that uses it. Put the lemma on the prerequisite site that owns the topic ([mds](https://morrison-lab.github.io/mds/), [pds](https://morrison-lab.github.io/pds/) or [sds](https://morrison-lab.github.io/sds/)), not in the course page that needs it. Extract a lemma from a passage when you edit that passage anyway, and do not sweep existing content.
- A link replaces a repeated explanation. If a piece is already written, link to it instead of writing it a second time.

When a unit still looks long, ask what could be named and moved out.

> **NOTE:**
>
> **Example 8 (Splitting one long definition)**  
>
> > ❌ One div defines the ridge estimator, defines its penalty function, and proves that it shrinks the coefficients.
> >
> > ✅ Three divs: a definition of the penalty function, a definition of the ridge estimator that links to the penalty function, and a theorem on shrinkage that links to both.
>
> The ✅ version lets a later chapter link to the penalty function alone, and each piece fits on a slide.

> **NOTE:**
>
> **Example 9 (Splitting a remark that makes two points)**  
>
> > ❌ One remark says that the prediction error of a [fitted value](../chapters/notation.llms.md#def-fitted-value) is the negative of its residual, and that the expected value of the squared prediction error for a new observation is the expected squared prediction error.
> >
> > ✅ Two remarks: one titled “Prediction errors and residuals” makes the first point, and one titled “Expected squared prediction error” makes the second.
>
> The ✅ version lets a page about the expected squared prediction error link to the second remark alone, without sending the reader through the comparison with residuals.

# 4 Choose a remark or a callout by what the block is about

A remark and a callout look alike, so choose between them by what the block says. A reader should be able to tell from the box alone whether a block belongs to the mathematical development or speaks to the reader about something else.

- A remark (`#rem-`) holds commentary on the definition, result, or example just before it, such as an alternative notation, the history of a name, a limit on the scope of a statement, or the motivation for it. A synonym stays in the div of the [term](../chapters/defining-terms.llms.md#def-term) it names, as the “Name the synonyms” guideline in the [Guidelines for defining terms](../chapters/defining-terms.llms.md#guidelines-for-defining-terms) section says.
- A callout (`.callout-*`) holds guidance to the reader that is not part of the mathematical development:
  - `.callout-warning` holds a common mistake the reader might make.
  - `.callout-tip` holds study or software advice, such as an R idiom.
  - `.callout-note` holds course logistics or a note about the document itself.

A limit on what a result says is a remark, because it is about the math. A mistake that readers often make when they apply the result is a callout, because it speaks to the reader.

> **NOTE:**
>
> **Example 10 (Moving a software tip out of a remark)**  
>
> > ❌ After the definition of the [logistic function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-logistic-function), a remark says: “R’s `plogis()` computes this function.”
> >
> > ✅ That sentence goes in a `.callout-tip` after the definition. A remark after the definition says that some texts denote the function by the Greek letter sigma.
>
> The ✅ version keeps the remark about the definition itself and puts the advice on using R where a reader looks for advice.

What a block is about also decides whether the block gets a box at all. Put every block that has a type in a div or callout of that type, and leave as unboxed prose only the narrative that opens, joins, motivates, or places the blocks (Ezra, 2026-10-02: “the div structure helps with reading”). The frame of a div tells the reader what kind of block they are about to read, so a reader skimming for a definition or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) finds it by its frame. A frame around every paragraph tells the reader nothing.

Give a block a div or a callout when it is one of these:

- **A definition**: a `#def-` div, one [term](../chapters/defining-terms.llms.md#def-term) per div.
- **A result**: a `#thm-`, `#lem-`, `#cor-`, `#prp-`, or `#cnj-` div. A claim that a later passage relies on is a result, even when the text states it in passing.
- **A proof**: a `proof` div right after the result it proves.
- **An example**: an `#exm-` div after the definition or result it illustrates.
- **An exercise and its solution**: an `#exr-` div followed by a `#sol-` div.
- **Commentary on one block**: a `#rem-` div after that block, or a callout when the commentary speaks to the reader rather than about the math, as the [Choose a remark or a callout by what the block is about](#choose-a-remark-or-a-callout-by-what-the-block-is-about) section explains.
- **A definition from another page, restated in the notation of the page that uses it**: a `.recall` div, as the [recall div](../chapters/defining-terms.llms.md#restate-a-definition-in-a-recall-div) rule describes.
- **A figure or a table**: a `#fig-` or `#tbl-` div.
- **A recurring kind of block that no type above fits**, such as a notation box or a description of a dataset’s variables: a custom div class or callout type made for it, not plain prose.

Leave a block as unboxed prose when it does one of these:

- **Opens a page or a section**: it says what the section covers and why the reader needs it.
- **Joins two blocks**: it says how the next block follows from the last one.
- **Motivates a group of blocks**: it gives the reason for studying a topic as a whole, not the reason for one definition or result.
- **Places the material in the course**: it says how a subject relates to neighboring subjects, or what the course covers and leaves out.

To decide a borderline sentence, ask what it is about.

- **About one block**: a sentence that gives one block’s motivation or a caveat about it is commentary on that block, so it goes in a remark or a callout after the block. A synonym is the exception: it stays in the definition div of the term it names.
- **About the passage**: a sentence that opens a section, or says how the next block depends on the last one, is narrative, so it stays unboxed. A sentence that leads into the next block from before it counts as narrative.
- **A claim the notes rely on**: a sentence that defines a term or states a fact that a later block uses goes in a definition or result div, wherever it sits. A bolded keyword in prose usually marks such a definition (see the [Give each defined term its own div](#give-each-defined-term-its-own-div) section later in this chapter).

Give each box one type. A paragraph that states a definition and then warns about a common mistake becomes a `#def-` div followed by a `.callout-warning`. Two checks catch parts of this rule: `check-def-commentary` flags commentary inside a definition div, and `check-results-in-remarks` flags a result inside a remark. No check can tell a sentence that joins blocks from a sentence about one block, so the writer and the reviewer make that call.

> **NOTE:**
>
> **Example 11 (Leaving a course overview unboxed)**  
>
> A course page on machine learning opens with an overview that compares the field with statistics.
>
> > ❌
> >
> > ``` markdown
> > ::: {#rem-ml-and-statistics}
> > Machine learning and statistics both fit models to data.
> > This course emphasizes prediction rather than inference about parameters.
> > :::
> > ```
> >
> > ✅
> >
> > ``` markdown
> > Machine learning and statistics both fit models to data.
> > This course emphasizes prediction rather than inference about parameters.
> > ```
>
> The paragraph compares the field with statistics and says what the course emphasizes. It comments on no single block, so it is narrative and stays unboxed. If it introduced a [term](../chapters/defining-terms.llms.md#def-term) in bold, such as **supervised learning**, that term would move to its own `#def-` div after the paragraph.

> **NOTE:**
>
> **Example 12 (Moving a definition out of an opening paragraph)**  
>
> > ❌
> >
> > ``` markdown
> > We now check how well a fitted line describes the data.
> > The **residual** of an observation is its outcome minus its fitted value.
> > ```
> >
> > ✅
> >
> > ``` markdown
> > We now check how well a fitted line describes the data.
> >
> > ::: {#def-residual}
> > # Residual
> > The **residual** of an observation is its outcome minus its fitted value.
> > :::
> > ```
>
> The first sentence opens the section, so it stays unboxed. The second sentence defines a [term](../chapters/defining-terms.llms.md#def-term) that later blocks use, so it moves to a `#def-` div. The excerpt shows only the choice of box: in full notes, an exercise comes before the definition and an example follows it, as the [Build the lecture from exercises and solutions](#build-the-lecture-from-exercises-and-solutions) section requires.

> **NOTE:**
>
> **Example 13 (Taking a transition out of a remark)**  
>
> > ❌
> >
> > ``` markdown
> > ::: {#rem-loss-to-risk}
> > A loss scores one prediction.
> > To compare models, we need a score for a whole model.
> > :::
> > ```
> >
> > ✅
> >
> > ``` markdown
> > A loss scores one prediction.
> > To compare models, we need a score for a whole model.
> > ```
>
> The two sentences sit between the definition of a loss function and the definition of risk, and say why the second definition is needed after the first. They comment on neither definition alone, so a remark frame tells the reader to expect commentary that is not there.

# 5 Say what a yes-or-no answer means

Follow a “Yes” or “No” with what the answer means in the words of the question, as in “No: it’s not possible that the advanced network has a test error of 0.25,” not a bare “No.” (Ezra, 2026-10-28). A reader who sees only the first line then still knows what the answer claims, and a bare “No.” leaves open what is being denied. The rule covers solutions, worked examples and any other answer to a question.

> **NOTE:**
>
> **Example 14 (Saying what a “No” means)**  
>
> > ❌ No. The irreducible error is a lower bound on the expected squared prediction error.
> >
> > ✅ No: it’s not possible that the advanced network has a test error of 0.25. The irreducible error is a lower bound on the expected squared prediction error.
>
> The ✅ version states the conclusion in the question’s own words, so the reasons that follow support a claim the reader has already seen.

# 6 Give each question’s answer its own paragraph

When a prompt asks several questions, answer each one in its own paragraph, or in several paragraphs if it needs them (Ezra, 2026-10-28). A solution to “Which model underfits, which overfits most, and which would you choose?” has one paragraph for the underfitting model, one for the overfitting model and one for the choice. A reader looking for one answer then finds it without reading the others. No automated check enforces this rule, because a script cannot tell how many questions a prompt asks.

# 7 Give each defined term its own div

[Defining terms clearly](../chapters/defining-terms.llms.md#guidelines-for-defining-terms) covers what a good definition contains. For teaching materials, four further rules keep definitions findable.

- Replace a bolded keyword in running prose with a `#def-` div. A bolded keyword usually marks an inline definition.
- Define one term per `#def-` div. A term defined inside another term’s div, or two terms joined in one title (“Regression and classification”), has no identifier of its own, so nothing can link to it.
- Never nest one theorem-type div inside another. The rule covers `#def-`, `#thm-`, `#lem-`, `#cor-`, `#prp-`, `#cnj-`, `#exm-`, `#rem-`, `#exr-`, and `#sol-`. A special case, such as a linear evaluation [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), gets its own div after the general case, and the two link to each other.
- Keep only the definition in a `#def-` div. Put the properties of the defined object, such as the symmetry and idempotence of a matrix, in a separate `#thm-`, `#lem-` or `#prp-` div after it, with a proof where one is known. Each abstract div then gets its own example, as the rule below requires.

Every `#thm-`, `#lem-`, `#cor-`, and `#prp-` div links each defined [term](../chapters/defining-terms.llms.md#def-term) that it uses to that term’s definition (Ezra, 2026-11-09), with `@def-id` or a link to the `#def-id` anchor. A reader of the result can then reach the meaning of every term in it. A result with no defined term to link, such as an identity between numbers, says so in an `<!-- check-result-definition-links: allow: reason -->` comment. The `check-result-definition-links` check warns on a result div a pull request edits that links no definition.

Every alternative name for the same concept stays in the div of the term it names and is treated like the primary name: it appears in the div title and is bold where it first appears in the definition. Name synonyms and near-synonyms where the term is defined, and say which one the notes use. A student who encounters one name here and another in a textbook cannot tell whether the difference matters. For a near-synonym, name the seam: critical points include the stationary points and also the points where the derivative does not exist.

# 8 State the notation and its alternatives

When a symbol or convention has more than one common form, state the one the notes use and name the others a reader will encounter elsewhere. Put the alternatives in the definition div or in a callout beside it. For example, some sources include 0 in the natural numbers and others exclude it, so denote the set as $\nonnegints$ or $\posints$ to make the choice explicit.

# 9 Lead with the simplest correct form of a definition

Define a quantity in the form that needs the fewest symbols, and state the textbook form as a theorem that follows. For example, define [variance](../chapters/defining-terms.llms.md#def-variance-expression-and-prose) as the mean squared deviation $\operatorname{E}\left[\operatorname{devn}(X)^2\right]$, where $\operatorname{devn}(X) = X - \operatorname{E}[X]$, and then prove that it equals $\operatorname{E}[X^2] - (\operatorname{E}[X])^2$.

Parsimony outranks convention when choosing a primary definition. The conventional form still appears in the notes, as a named result.

# 10 Reuse one written version of each result

When several courses or repositories have already written the same definition, theorem, or exercise, compare the versions on notation, decomposition, parsimony, and clarity. Use the best one, or merge them, and make it the single copy. Other places include or link to that copy instead of keeping a second wording that can drift.

# 11 Match datasets and assignments to the reference texts

Students can ask an AI assistant for a complete solution to any homework problem, so a problem is no more secure for never having been published (Ezra, 2026-11-04). Choose assignments for their fit with the course, not for novelty.

- Use as an in-class example the dataset that the reference texts and the other instructors of the course use for that topic. Depart from it only for a stated reason.
- Assign as homework the kinds of exercise that the reference texts and the other instructors generally assign for that topic, and use the same datasets they do.
- When adapting an exercise, figure, or example from a source, analyze the dataset that the source uses, or follow the source’s own simulation recipe, and cite the source. Use a different dataset only when it is better for the point being taught, and say why in the pull request (Ezra, 2026-11-15).
- Keep assessment that must be secure, such as an exam, in a setting the instructor controls, because a take-home problem cannot be.

Check the reference text itself before naming its datasets. Open the chapter and list the dataset each section uses, rather than recalling them.

# 12 Use real data and compute every number

> **NOTE:**
>
> **Definition 1 (Toy example)** A **toy example** is an example whose [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) is small enough that a reader can check every number in it by hand, and that is chosen to show how a method works rather than for what its answer says about the world ([Wiktionary contributors 2026b](#ref-wiktionary_toy), [2026a](#ref-wiktionary_example)).

> **NOTE:**
>
> Content adapted from Wikipedia contributors ([2026](#ref-wikipedia_toy_problem)), reworded for data analysis. The source’s structure is not adapted.

> **NOTE:**
>
> **Example 15 (A toy example)** Finding the [least-squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) through the three points (0, 1), (1, 2), and (2, 4) is a [toy example](#def-toy-example). A reader can check by hand every number on the way to its slope of 1.5, and nobody needs that slope for its own sake. The same method then applies to a [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) collected in a study, with thousands of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s.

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
> **Example 16 (Showing the data at first mention)**  
>
> > ❌ Slides 3 to 9 discuss the spam data’s 57 predictors, its class imbalance, and the loss [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) we will minimize. Slide 10 shows a table of the first rows.
> >
> > ✅ Slide 3 introduces the spam data and shows a table of its first rows and a plot of one predictor by class. Slides 4 to 10 discuss the predictors, the class imbalance, and the loss function, and refer back to that table and plot.
>
> The ✅ version lets every later slide refer to something the reader has already seen.

> **NOTE:**
>
> **Example 17 (Showing a toy dataset as a table)**  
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

# 13 Store structured data in structured formats

This rule applies to all teaching materials, in every course and every teaching repository.

- Keep a list or table of like items, such as courses, readings, channels or glossary [term](../chapters/defining-terms.llms.md#def-term)s, in a CSV, YAML or JSON file with one record per item. The page reads the file and builds the table or list with a short function, instead of holding a hand-written Markdown table.
- A data file can be counted, filtered, sorted and reused by another page, and a new row is a one-line change that a reviewer recognizes as a data change.
- List the file under the page’s `resources:` when the site publishes it.
- Convert an existing hand-written table in its own pull request, and render the page before and after to confirm that the output text is identical.
- A short list that no other page reads can stay as prose.

# 14 Pair exploratory data analysis with plots

- Make each exploratory data analysis exercise or lab include graphical methods, not only numerical summaries (Ezra, 2026-11-04). Pair the summary with a plot of the same quantity:
  - **A distribution:** a histogram or boxplot.
  - **A trend or a relationship:** a scatterplot or time plot.
- Do not limit an exploratory analysis to counts and correlations. A plot shows the shape, the outliers, and the trend that one number hides.
- Give each plot the figure treatment in [Make figures accessible](#make-figures-accessible).

# 15 Show each idea applied and in a figure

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

# 16 Follow every example with an exercise and solution

Reading a worked example is passive. A reader who has just seen one method applied learns more by applying it to a new case than by reading a second example. So each example gets a practice exercise, with its solution, right after it. Worked-examples research supports this pairing: an example teaches most when a practice problem of the same kind sits next to it ([Atkinson et al. 2000](#ref-atkinson2000); [Pashler et al. 2007](#ref-pashler2007), recommendation 2).

- After every `#exm-` div, add an `#exr-` div that asks the reader to do the same thing for a different case, followed by its `#sol-` div. The exercise changes the data, the function or the question, so the solution is not a copy of the example.
- The full sequence for a new idea is therefore: the exercise that poses the question and its solution, the definition or theorem, an example, and a practice exercise with its solution.
- More generally, give readers an opportunity to think at every stage: a question they can answer before the next paragraph, a calculation to try, a prediction to make before the code runs.
- A counterexample (see [Defining terms clearly](../chapters/defining-terms.llms.md#guidelines-for-defining-terms)) can stand in for the practice exercise when the exercise would be “decide whether this case fits the definition”.
- Give the practice exercise its own slug and follow the numbering and slide-break rules above.

> **NOTE:**
>
> **Example 18 (An example followed by a practice exercise)**  
>
> > ✅
> >
> > ``` markdown
> > ::: {#exm-sample-mean}
> > (the sample mean of one variable in a real dataset, computed by a code chunk)
> > :::
> >
> > ::: {#exr-sample-mean-new-variable}
> > Compute the sample mean of a different variable in the same dataset.
> > :::
> >
> > ::: {#sol-sample-mean-new-variable}
> > (the code chunk and its output)
> > :::
> > ```
>
> The example shows the method once. The exercise asks the reader to repeat it on a new variable before moving on, and the solution’s numbers still come from running code (see [Use real data and compute every number](#use-real-data-and-compute-every-number)).

# 17 Keep each question an exercise, and give examples to definitions and results

A worked example shows what a definition or a result says in one concrete case. A question posed for the reader illustrates no single definition or result, so it stays an exercise with its solution (Ezra, 2026-11-20: “only definitions and results really need examples?”).

- Put an `#exm-` div only after a definition or result (a `#def-`, `#thm-`, `#lem-`, `#cor-`, or `#prp-` div), as the [Show each idea applied and in a figure](#show-each-idea-applied-and-in-a-figure) section requires.
- Give an `#exm-` div one concrete case: named objects, numbers, or data. A statement that holds for every input, every distribution, or every learning algorithm is a result, so put it in a `#prp-` or `#thm-` div with a proof, and follow it with an example (Ezra, 2026-12-02, on lds#3582: “is this an example or a result?”). No check catches a general statement written as an example, because it can be worded as “apply the definition to …”, with no lexical sign that it covers every case, so the reviewer asks of each new `#exm-` div which concrete case it works.
- Keep a small question that the reader can work by hand as an `#exr-` div with its `#sol-` div. Do not turn it into an `#exm-` div because its answer is short.
- Put any real-data version of the same question right after the hand-worked exercise’s solution, as a second exercise with its own solution. The hand-worked version practices the method on numbers small enough to follow, and the real-data version practices applying the method to data with code.
- A hand-worked version and a real-data version of one question practice different skills, so they do not count as repeats of each other. Keep both in the notes, even when other versions with different numbers or data move to an exercise bank.

> **NOTE:**
>
> **Example 19 (A hand-worked exercise followed by its real-data version)**  
>
> > ❌
> >
> > ``` markdown
> > ::: {#exm-slope-three-points}
> > (the least-squares slope through three points, worked by hand)
> > :::
> > ```
>
> > ✅
> >
> > ``` markdown
> > ::: {#exr-slope-three-points}
> > Compute the least-squares slope through the points (0, 1), (1, 2), and (2, 4).
> > :::
> >
> > ::: {#sol-slope-three-points}
> > (every step, worked by hand)
> > :::
> >
> > ::: {#exr-slope-real-data}
> > Fit the least-squares slope of the outcome on one predictor in a real dataset.
> > :::
> >
> > ::: {#sol-slope-real-data}
> > (the code chunk and its output)
> > :::
> > ```
>
> The three-point slope is a question, not an illustration of a definition, so it stays an exercise. The real-data exercise follows it and asks for the same quantity with code.

# 18 Fade worked examples into exercises

Within a unit, give the reader less of each successive solution. A novice who solves a problem without guidance spends working memory on searching for a solution and has little left for learning the method ([Sweller 1988](#ref-sweller1988)), so worked examples teach a new method better than unguided practice ([Atkinson et al. 2000](#ref-atkinson2000)). As learners gain skill, the advantage reverses: a fully worked solution adds reading without adding learning, and can make learning worse. The reversal is called the *expertise reversal effect* ([Kalyuga et al. 2003](#ref-kalyuga2003)).

- Give the first example of a method as a fully worked solution.
- Leave one or more steps of the next example to the reader, as a short exercise.
- Give the last case as an exercise only, followed by its solution.
- In a later unit that uses the method again, link to the first worked example instead of working it again.

> **NOTE:**
>
> **Example 20 (Fading three cases of one method)**  
>
> > ✅
> >
> > ``` markdown
> > ::: {#exm-mean-height}
> > (the average height, with every step worked)
> > :::
> >
> > ::: {#exr-mean-weight}
> > Compute the average weight.
> > The sum of the weights is given; divide it by the number of people.
> > :::
> >
> > ::: {#sol-mean-weight}
> > (the division, computed by a code chunk)
> > :::
> >
> > ::: {#exr-mean-age}
> > Compute the average age.
> > :::
> >
> > ::: {#sol-mean-age}
> > (every step, computed by a code chunk)
> > :::
> > ```
>
> The reader sees the method once in full, then supplies one step, then does every step.

# 19 Leave a step to the reader only as an exercise

Write every step in the exposition. When you want readers to work out a step for themselves, pose it as an exercise with a solution. A fully explicit text helps readers with little background on every measure, while readers who already know the topic can learn more from a text that makes them fill in gaps ([McNamara et al. 1996](#ref-mcnamara1996)). Guidance that helps novices can also hinder more experienced learners ([Kalyuga et al. 2003](#ref-kalyuga2003)). An exercise serves both readers: the experienced reader gets a gap to fill, and the novice gets a solution to check. A gap left silently in the exposition serves only the experienced reader.

- **Introductory course:** work each step in the text, then add exercises after it.
- **Advanced course:** a routine step of a derivation may go to the reader, posed as an `#exr-` div with its `#sol-` div. Do not write “the reader can verify” in place of the exercise.

# 20 Write labs for both languages and any computer

These rules apply to all teaching materials, in every course and every teaching repository, not only to one course.

- Give labs and code exercises in both R and Python, side by side.
- Put each step’s Python and R pair in its own tabset with `group="language"`. Start a new tabset whenever prose or a new step sits between code chunks, so the reader sees one step’s code in one language at a time. The shared group makes one choice of language apply to every tabset on the page, as long as the tab headings use identical text in every tabset, such as always “R” and “Python”.
- When the versions of an analysis in different languages draw random numbers, draw them with [`SyncRNG`](https://github.com/GjjvdBurg/SyncRNG) from the same seed, or synchronize them by a similar method, so that every tab draws the same numbers (Ezra, 2026-11-15). `SyncRNG` runs the same generator in R and in Python. Each language’s own generator draws different numbers from the same seed, so R’s `set.seed()` and the `random_state` argument in pandas would give the tabs different samples, splits, and results.
- Write the R code with [tidymodels](https://www.tidymodels.org/), or show tidymodels and base R side by side. Do not give base R alone. [ISLR-tidymodels-labs](https://github.com/Morrison-Lab/ISLR-tidymodels-labs) shows the style.
- When a lab follows a textbook’s lab, use the book’s exercises, data and fitting functions, in the book’s order. For the ISL labs, fit Python models with `statsmodels`’ `sm.OLS`, as [ISLP_labs](https://github.com/intro-stat-learning/ISLP_labs) does. If an exercise departs from the book, say why in the lab.
- Never throw away an exercise you replace. Either keep both exercises, or keep the replaced one as an outtake: leave its file in place and stop including it.
- Make a lab section’s exercises apply the method in its heading (Ezra, 2026-11-12). A lab section on discriminant analysis has the reader fit a discriminant analysis model and interpret it. Loading and exploring the data come before those exercises, not instead of them. A lab section whose exercises never use its method gives the reader no practice with that method.
- Tell students where to get the data.
- Point students only to places they can open. Students read a course’s published site, not its repository, which is often private. So never send them to a file in the repository, to a `github.com` link into a private repository, or to “the copy in this repository”. Link a data file from the published site, from a public repository or package, or from the data’s original public source.
- Do not assume that students own a laptop. Assume only that they can use some computer, so setup steps must work on a shared or hosted machine.

# 21 Keep expository content out of labs

A lab applies what the exposition pages teach, and teaches nothing new itself (Ezra, 2026-11-19). A definition or a result that first appears in a lab is missed by every reader who studies only the exposition page, and is hard to find again, because readers do not look for theory in a lab.

- Put every definition, theorem, lemma, proposition, corollary, remark, and explanation of a concept on the exposition page for its topic.
- In the lab, link to that content where a step uses it, as in `compute the [standard errors](linear-regression.qmd#def-standard-error)`.
- When a lab step needs a concept that no exposition page covers yet, add the concept to the exposition page first, and link it from the lab.
- When a whole section of a lab page is exposition, move the section, with its examples and exercises, to an exposition page, and leave the lab with the applied exercises and their solutions.

A check can see a definition or result div in a lab, so gha’s `check-lab-exposition` check, proposed in [gha#2136](https://github.com/Morrison-Lab/gha/pull/2136), fails a pull request that adds one to a lab page in a repository that runs it. Until a repository runs it, a reviewer enforces the whole rule there. No check can tell an explanation from an instruction, so a reviewer always enforces the rest of the rule.

# 22 Phrase optional steps as conditions

An instruction that applies to only some readers reads as an order to all of them. Put the condition first, then the instruction, as in “If you use a language other than R or Python, …”.

- State the condition at the start of the sentence, as “If you …, do …”. The reader who is not in that case can stop reading at the comma.
- Do not open with a bare imperative that only some readers should follow.
- Where a step can be skipped, say what the reader loses or what to do instead.
- Give each case its own sentence.

The labs in the reference text write optional work this way. They state the condition first and then the consequence: “If you have not installed ggplot2, then the code below will still run, but the plot will be less attractive” ([James et al. 2021, sec. 10.9](#ref-james2021islr2), p. 445). They give an alternative to the reader who is short of time: “If you are in a rush, then you could set B equal to a smaller value (e.g. B = 500)” ([James et al. 2021, sec. 13.6](#ref-james2021islr2), p. 587). They label a step that has no condition and say when to do it: “this step is optional and should be performed only if we want each gene to be on the same scale” ([James et al. 2021, sec. 12.5](#ref-james2021islr2), p. 543).

> ❌ In another language, use a port of `SyncRNG` to get the same data; without one, draw your own data from the same model.
>
> ✅ If you use a language other than R or Python, use a port of `SyncRNG` to get the same data. If no port exists, draw your own data from the same model; your numbers will differ slightly from the key’s.

# 23 Introduce a specific case as a specific case

A sentence with an indefinite subject and a bare verb states a general fact: “A [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression) classifier has a decision boundary” holds for every such classifier. Used for one particular case, the same form claims something false, and the reader must guess that you meant only one.

- Use “a” or “any” with a bare verb only for a statement that holds in every case.
- Introduce a specific case with “Consider a …”, “Suppose a …”, or “Let … be …”, and give its particular values in the same sentence.
- Refer back to it with “the” or “this”, and not with “a” again.

This applies Grice’s maxims of Quality, because the sentence is not true as written, and of Manner, because it is ambiguous between one case and all of them ([Grice 1975](#ref-grice1975)).

> ❌ A binary logistic regression classifier in two dimensions has parameter vector $[-2, 1, 0.5]'$.
>
> ✅ Consider a binary logistic regression classifier in two dimensions with parameter vector $[-2, 1, 0.5]'$.

# 24 Keep each step’s code in one chunk, and put parallel chunks in a language tabset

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

# 25 Make every visible code chunk show a result

This rule applies to every executed code chunk in teaching materials, in every course and every teaching repository, in every language.

## 25.1 Show a result from each visible chunk

A code chunk that readers can see should produce a visible result: a figure, a table, or console output. A chunk that only assigns shows code with nothing to connect it to, so the reader cannot check what the code made. End such a chunk with an expression that shows its result:

- **Loaded data**: show its first rows, such as `hers |> head()`, which stays short whether the object is a tibble or a data frame.
- **A computed value**: print it.
- **A defined [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)**: call it once on a small example. If the call draws random numbers, check that a later chunk sets its own seed before the next random draw, so that the extra call does not change later results.
- **Set-up code**: show what it set up, such as a summary of the variables or settings that it created.
- **A result that the next chunk displays**: merge the two chunks, rather than printing the result twice.

A chunk [hidden](#hide-a-chunk-that-checks-the-page) with `#| include: false` is exempt, because the reader never sees its code.

> **NOTE:**
>
> **Example 21 (Showing the data that a chunk loads)**  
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

## 25.2 Hide a chunk that checks the page

A chunk that exists for the author and the build is not part of the analysis that the reader learns from. Hide it with `#| include: false`. Ezra put the case as a question (2026-11-14, on Morrison-Lab/lds#2513’s thread: “have you ever seen a textbook put results checks like the ones you wrote in reader facing content?”).

Hide a chunk when its only job is one of these:

- **Check the page’s own claims**: a `stopifnot()` call or an `assert` statement that fails the build unless a number quoted in the prose matches the number the code computes, such as an `identical()` or `all.equal()` comparison, or a tolerance for floating-point values.
- **Check that two versions agree**: a check that fails the build unless the Python tab matches the R tab.
- **Compute values for inline prose**: the values that `` `r` `` or `` `{python}` `` inline code reads.

Keep a chunk visible when it shows the analysis itself: a fit, a table, a figure, or output that the prose discusses. A check that teaches, such as a residual plot that tests a model assumption, is part of the analysis, so it stays visible.

> **NOTE:**
>
> **Example 22 (Hiding a check of the page’s own claim)**  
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

# 26 Show output without warnings or messages

This rule applies to every executed code chunk in teaching materials, in every course and every teaching repository, in every language.

Rendered code shows its output and nothing else. A reader should never see a line such as “`geom_smooth()` using formula = ‘y ~ x’”, a package-loading banner, or a deprecation warning under a chunk. Fix the cause rather than the display:

- **Name the argument whose default prints a message**: give `geom_smooth()` both `method` and `formula`, and give `geom_histogram()` one of `bins`, `binwidth`, or `breaks`.
- **Fix the code that raises a warning**, unless the warning is the expected result of what the page shows.
- **Silence a message only when it cannot be avoided and tells the reader nothing**: set `#| message: false` on the chunk that loads a package, rather than wrapping `library()` in `suppressPackageStartupMessages()`, so the code that readers see stays plain. The option silences every message in its chunk, so keep that chunk to the package load.
- **Hide a warning only when it is expected and understood**: set `#| warning: false` on the chunk, and check the result that the warning concerns, such as `stopifnot(fit$converged)`, in a chunk hidden with `#| include: false`.
- **Never hide a message or warning that you have not read**, whether by a chunk option or by a wrapper such as `suppressWarnings()` or `warnings.filterwarnings("ignore")`, because that hides a defect from the author as well as from the reader.

> **NOTE:**
>
> **Example 23 (Removing the message under a fitted line)**  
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

# 27 Present R results with modern packages

This rule applies to all R code in teaching materials, in every course and every teaching repository.

- Even when you fit a model with a base R function such as `lm()` or `glm()`, show its results with modern packages, not with base R output.
- Show coefficient tables with [parameters](https://easystats.github.io/parameters/) (`parameters() |> print_md()`) or [gtsummary](https://cran.r-project.org/package=gtsummary) (`tbl_regression()`), not with `summary()` or `coef(summary())` printouts.
- Draw figures with [ggplot2](https://ggplot2.tidyverse.org/), not with base graphics such as `plot()`, `lines()` and `abline()`.
- Draw model plots with packages built on ggplot2: [sjPlot](https://strengejacke.github.io/sjPlot/) or [ggeffects](https://strengejacke.github.io/ggeffects/) for predictions, and [performance](https://easystats.github.io/performance/)’s `check_model()` for diagnostic plots.
- Show model fit statistics with performance’s `model_performance()` or [broom](https://cran.r-project.org/package=broom)’s `glance()`.
- Ezra’s [rme](https://github.com/d-morrison/rme) notes show the style.

# 28 Manipulate data with dplyr, not base R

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

# 29 Include code from files instead of copying it

This rule applies to code that appears in more than one place in teaching materials.

- When the same code appears in several pages, or in a page and a script, keep one source file and include it where it is shown. A copy in each place drifts when one copy is fixed and the others are not (see [Reuse one written version of each result](#reuse-one-written-version-of-each-result)).
- Code that the page runs should be an executed chunk, as above. For code that is displayed but not executed on the page, such as a standalone script or a configuration file, Quarto’s [include-code-files](https://github.com/quarto-ext/include-code-files) extension fills a code block from a file. Add `filters: [include-code-files]` to the front matter, then write a code block with an `include` attribute, such as ```` ```{.python include="script.py"} ````.
- The extension also takes `start-line` and `end-line`, to show part of a file. Prefer a range that names the lines you want over a copy of those lines.
- The extension is a new dependency of the site: install it with `quarto add quarto-ext/include-code-files`, and commit the `_extensions` directory it creates.

# 30 Comment every code chunk to say what and why

This rule applies to all reader-facing code in teaching materials, in every course and every teaching repository, in every language.

- Put comments in each code chunk that explain both what the code is doing and why it does it.
- Leave out a comment that would give away the solution in an exercise prompt. Add the comments to the solution’s code instead.
- A comment that only restates the code, such as `# add 1 to x` above `x <- x + 1`, gives the *what* without the *why*. Say what the step accomplishes and why the analysis needs it, for example `# center age so the intercept is the mean outcome at the average age`.
- Comment each step that a student could not reconstruct from its name, such as a transformation, a modeling choice, a tuning value or a random seed.

# 31 Set `code-fold` by what the code does and whether the prose mentions it

This rule applies to every executed code chunk in teaching materials, in every course and every teaching repository.

Set `#| code-fold:` on each chunk to `show` or `true`. Never set `false`: it removes the toggle and gains nothing, because `show` also keeps the code and its output together. The choice depends on one question: does the prose mention the code?

- `#| code-fold: show` when the prose mentions the code. The choice of `show` holds whether the code produces output outside the chunk or not, and it covers a chunk that defines [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)s or objects that later chunks use. Such a chunk still ends by showing what it defined (see [Make every visible code chunk show a result](#make-every-visible-code-chunk-show-a-result)). The code starts open, and a reader who wants to focus on the output can hide it.
- `#| code-fold: true` when the prose does not mention the code. The code starts hidden, and a reader who wants it can open it.

For example:

- A chunk that fits a model the text walks through and prints its coefficients is `show`.
- A chunk that draws a figure the text discusses is `show`.
- A chunk that defines the helper functions a section introduces is `show`.
- A chunk that loads a package the text never mentions is `true`.

# 32 Put a full command in a code block, not in inline code

This rule applies to all teaching materials that name commands, in every course and every teaching repository.

- Put a full command that a reader will run, such as an install command, in its own fenced code block with a language, such as `r` or `python`. A rendered code block has a copy button, and inline code does not.
- Do not run the block when its output is not the point. Open the fence with the language alone, as in `r`, and not in braces, as in `{r}`, so Quarto shows the code and does not evaluate it.
- Keep inline code for a name inside a sentence, such as the name of a package, a variable or an argument.
- Introduce the block with a sentence that ends in a colon. Do not follow a semicolon or a colon in the sentence with inline code that the reader has to select by hand.

> **NOTE:**
>
> **Example 24 (Moving an install command out of a sentence)**  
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

# 33 Introduce every function in a programming primer

This rule applies to all teaching materials that run code, in every course and every teaching repository.

- Give the course a programming primer that introduces each package function the course’s chapters call. A student encounters the function there first, in a short note, a worked example and an exercise, and then sees it used in the chapters.
- Keep the primer complete by computing the list of functions, not by remembering it. Scan the code chunks of the chapters for the functions they call, and compare the list with the functions the primer mentions. Run the scan when a chapter adds a function, and again before a term starts.
- Add the missing functions in separate pull requests, one per package. A pull request that adds a function to a chapter adds it to the primer too, or links the primer entry that already introduces it.
- Functions that a chapter defines for itself are not package functions. A chapter introduces those where it defines them.

# 34 Make figures accessible

- Wrap each figure, including an interactive one, in a `#fig-` div with a caption.
- Give every plot alt text. For Observable Plot, set `ariaLabel`.
- Show the code that makes each figure, and let readers fold it away. Code folding does nothing for a cell that does not echo its code, so do not set `echo: false` on a cell you want students to read.
- Do not cross-reference an interactive figure from prose, because the PDF format renders no figure for it, so the reference has no target there (observed when rendering lecture notes to PDF).

# 35 Split a page before it grows too long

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

# 36 Keep sibling headings to about five

Aim for at most about five sibling headings under one parent heading, and split or group the headings when there are more than seven (Ezra, 2026-11-02). Sibling headings are headings of the same level under the same parent. The top-level headings of a page or book chapter count as siblings under the page.

A reader who scans a list of headings holds the whole list in mind while choosing among them. Miller’s [“magical number seven, plus or minus two”](https://en.wikipedia.org/wiki/The_Magical_Number_Seven,_Plus_or_Minus_Two) is the classic estimate of how many items a person can hold at once. Cowan’s [reconsideration](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/magical-number-4-in-shortterm-memory-a-reconsideration-of-mental-storage-capacity/44023F1147D4A1D44BDC0AD226838496) puts the capacity nearer four chunks. Those estimates concern memory, and a reader can look at a table of contents again, so the limit is a guideline and not a hard rule. Aim for five so that the guideline still holds when a few headings are added later.

- Group related sibling headings under a new parent heading that names what they share.
- Split a page with too many top-level headings into several pages, as in [Split a page before it grows too long](#split-a-page-before-it-grows-too-long).
- Leave a list of parallel parts, such as one heading per lab or per week, alone when the parts have no natural grouping, and say in the introduction how many there are.
- Do not delete a heading to meet the guideline: move its content under the heading it belongs to.

The `check-heading-siblings` check in [`gha`](https://github.com/Morrison-Lab/gha) ([gha#1390](https://github.com/Morrison-Lab/gha/pull/1390)) warns when a pull request adds a heading to a group of more than seven siblings. It warns only on pages a pull request touches, so regroup a page when you next edit it, and do not sweep the others.

# 37 Fold a one-paragraph section into its neighbor

Give a heading to a point that can stand alone, and fold a section of a single short paragraph into the section it qualifies or follows (Ezra, 2026-11-02). A heading that opens a one-paragraph section adds an entry to the list of headings and gives the reader nothing to find there. This is a guideline, not a minimum length: a definition, a distinct step or a named result can be short.

- Merge a caveat into the section it qualifies. If it qualifies a whole list, put it in the closing section on how to use the list.
- Use a callout for an aside to one nearby claim.
- Use a footnote for a minor qualification.
- If a point is one of several parallel points, make it an item in the parent’s list.
- Do not delete the content: move it to the section it belongs to.

# 38 Structure slides for the reader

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

# 39 Give each concept in a note sheet its own row

A note sheet is a reference table of formulas with brief labels and no prose. This is one case of [building every unit from smaller atomic units](#build-every-unit-from-smaller-atomic-units). Give each concept its own row. A row holds one formula and one short label.

- Never put two definitions in one row.
- Never merge rows to save space. Find the room another way, such as a smaller table font or a second table beside the first.
- Never put notation or assumptions inside a label. Give each assumption its own row, and state the notation once in its own row.
- Write each formula in its most compact form, built from pieces that have their own rows (see [Making expressions concise](../chapters/notation.llms.md#making-expressions-concise)).

The same rule applies to every other reference table, such as a table of notation.

> **NOTE:**
>
> **Example 25 (Splitting a merged row)**  
>
> > ❌ Row: `Dot product, sample mean`, with both formulas in one cell.
> >
> > ✅ Rows: `Dot product` with its formula, then `Sample mean` with its formula.
>
> The ❌ row makes the reader find where one concept ends and the next begins. The ✅ rows let the reader find one formula by one label.

# 40 Order a note sheet from complex sections to atomic rows

A note sheet’s sections and its rows run in opposite directions (Ezra, 2026-11-12):

- **Sections:** put the most complex material first and the most atomic last. Follow, roughly, the order of the notes sites and of the chapters within each, read in reverse: course topics before statistics, then probability, then mathematics. A short table of constants, such as values of logarithms, goes last.
- **Rows within a table:** put the most atomic row first, so each row uses only notation that a row above it defines.
- **Symbols:** name a compound object once from its parts, then write its short symbol in every later row. For example, define the design matrix from the design function once, and write the design matrix alone in the predictions and the normal equations.
- **Layout:** leave no blank space inside the sheet. Do not force a page break; let the sections flow, and keep only a guard that stops a section label from sitting alone at the foot of a page. Leftover space then falls at the end of the sheet.
- **Labels:** put each table’s label closer to its own table than to the table above it.

Atomic rows come first within a table because a reader scans a table from the top, and a row that uses a symbol defined below it sends the reader down the table to find it.

> **NOTE:**
>
> **Example 26 (Reordering a gradient descent table)**  
>
> > ❌ Rows: `Gradient descent update`, `Step size`, `Gradient`, `Power rule`.
> >
> > ✅ Rows: `Power rule`, `Gradient`, `Step size`, `Gradient descent update`.
>
> The ❌ table opens with an update rule that uses the step size and the gradient, which only the rows below it define. In the ✅ table, every row uses only the rows above it.

# 41 Talk about the ideas, not the notes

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

# 42 Refute common misconceptions

When a topic has a well-known misconception, state the misconception, say that it is wrong, and explain the correct idea. A text written this way is a *refutation text*. Across two decades of science-education studies, students who read refutation texts were more likely to give up a misconception than students who read an ordinary explanation of the correct idea ([Tippett 2010](#ref-tippett2010)). An explanation that never mentions the misconception lets the reader keep both ideas.

- Name the misconception in the words that students use.
- Say plainly that it is wrong.
- Show why it fails, with an example or a counterexample.
- Put the refutation where the concept is defined or first used, so the reader meets the correction together with the concept.

> **NOTE:**
>
> **Example 27 (Refuting a misreading of the p-value)**  
>
> > ❌ The p-value is the probability, computed under the null hypothesis, of a test statistic at least as extreme as the one observed.
> >
> > ✅ The p-value is the probability, computed under the null hypothesis, of a test statistic at least as extreme as the one observed. A common misreading takes the p-value to be the probability that the null hypothesis is true. That misreading is wrong. The p-value is computed by assuming that the null hypothesis is true, so it cannot also be the probability that the null hypothesis is true.
>
> The ❌ version is correct, but a student who already holds the misreading can fit the definition to it without noticing the conflict.

# 43 Revisit earlier units in later exercises

Include in each problem set a few exercises that use methods from earlier units. Students remember material longer when they meet it again after a delay, and answering questions on earlier material helps more than rereading it. The practice guide from the Institute of Education Sciences rates the evidence for spacing as moderate and for quizzes that re-expose students to key content as strong ([Pashler et al. 2007](#ref-pashler2007), recommendations 1 and 5b). Of ten study techniques in one review, only practice testing and distributed practice earned the top rating of high utility ([Dunlosky et al. 2013](#ref-dunlosky2013)).

- Give each problem set at least one exercise that needs a method from an earlier unit.
- Link that exercise’s hint to the earlier section, as for any other exercise.
- In a review sheet or a quiz, mix questions from several units instead of grouping them by unit.

# 44 Write grading rubrics as checklists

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
> **Example 28 (A rubric as a checklist)**  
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

# 45 Credit other courses without summarizing them

- Write your own version of another course’s material, and credit the source in a collapsed `.callout-note` titled “Source”, not in running prose. [Adapting another course’s material](../chapters/citations-evidence.llms.md#adapting-another-courses-material) gives the details, including when a `::: notes` div is a safe alternative.
- Quote the primary source directly, and check the wording and page against the original. [Quote the original](../chapters/citations-evidence.llms.md#quote-the-original) explains why.
- Title a section by its topic, not by its author or course. [Put the content first](../chapters/citations-evidence.llms.md#put-the-content-first) explains why.
- Where the book is the subject rather than its authors, name the book by its title, because a bare citation key renders as the author list.

# 46 Finish each unit completely

Complete each sentence, step, [term](../chapters/defining-terms.llms.md#def-term), result and exercise, and do not leave part of it implied, merged into a neighbor, or half done. A reader should never have to finish a unit for you. Several rules in this guide are cases of this one:

- **Sentence.** Write each sentence [in words or in math, not both](../chapters/mathematical-writing.llms.md#write-each-sentence-in-words-or-in-math-not-both), so a hybrid becomes one complete sentence of each kind.
- **Step.** Give each operation [its own line and justification](notation/one-operation-per-step.qmd), and do not “cancel” several operations as one step.
- **Term.** [Give each defined term its own div](#give-each-defined-term-its-own-div), and keep equalities and equivalences out of the definition by stating them as results.
- **Result.** [Restate a result](#build-the-lecture-from-exercises-and-solutions) first derived in a solution as a theorem after the exercise, so the result stands alone.
- **Exercise.** [Split an exercise with several parts](#build-the-lecture-from-exercises-and-solutions), so each exercise asks for one thing.

When you catch yourself taking a shortcut, finish the unit instead. A shortcut saves the writer a few lines and costs every reader the work of rebuilding them.

# 47 Rules that apply to all writing

These rules from the other chapters apply to teaching materials as to any other writing:

- [start a sentence with its subject](../chapters/conciseness.llms.md#lead-with-the-subject);
- [name the referent](../chapters/grammar.llms.md#demonstrative-pronouns) instead of a bare demonstrative;
- [say which thing](../chapters/word-choice.llms.md#say-which-thing);
- [state the literal claim](../chapters/word-choice.llms.md#avoid-vague-and-metaphorical-language) instead of an idiom;
- [avoid clichés](../chapters/avoid-cliches.llms.md).

Back to top

## References

Atkinson, Robert K., Sharon J. Derry, Alexander Renkl, and Donald Wortham. 2000. “Learning from Examples: Instructional Principles from the Worked Examples Research.” *Review of Educational Research* 70 (2): 181–214. <https://doi.org/10.3102/00346543070002181>.

Chambers, John M., William S. Cleveland, Beat Kleiner, and Paul A. Tukey. 1983. *Graphical Methods for Data Analysis*. Wadsworth & Brooks/Cole.

Dunlosky, John, Katherine A. Rawson, Elizabeth J. Marsh, Mitchell J. Nathan, and Daniel T. Willingham. 2013. “Improving Students’ Learning with Effective Learning Techniques.” *Psychological Science in the Public Interest* 14 (1): 4–58. <https://doi.org/10.1177/1529100612453266>.

Fiksel, Jacob, Leah R. Jager, Johanna S. Hardin, and Margaret A. Taub. 2019. “Using GitHub Classroom to Teach Statistics.” *Journal of Statistics Education* 27 (2): 110–19. <https://doi.org/10.1080/10691898.2019.1617089>.

Freeman, Scott, Sarah L. Eddy, Miles McDonough, et al. 2014. “Active Learning Increases Student Performance in Science, Engineering, and Mathematics.” *Proceedings of the National Academy of Sciences* 111 (23): 8410–15. <https://doi.org/10.1073/pnas.1319030111>.

Grice, H. Paul. 1975. “Logic and Conversation.” In *Syntax and Semantics 3: Speech Acts*, edited by Peter Cole and Jerry L. Morgan. Academic Press.

James, Gareth, Daniela Witten, Trevor Hastie, and Robert Tibshirani. 2021. *An Introduction to Statistical Learning: With Applications in r*. 2nd ed. Springer. <https://doi.org/10.1007/978-1-0716-1418-1>.

Kalyuga, Slava, Paul Ayres, Paul Chandler, and John Sweller. 2003. “The Expertise Reversal Effect.” *Educational Psychologist* 38 (1): 23–31. <https://doi.org/10.1207/S15326985EP3801_4>.

McNamara, Danielle S., Eileen Kintsch, Nancy Butler Songer, and Walter Kintsch. 1996. “Are Good Texts Always Better? Interactions of Text Coherence, Background Knowledge, and Levels of Understanding in Learning from Text.” *Cognition and Instruction* 14 (1): 1–43. <https://doi.org/10.1207/s1532690xci1401_1>.

Pashler, Harold, Patrice M. Bain, Brian A. Bottge, et al. 2007. *Organizing Instruction and Study to Improve Student Learning*. {IES} Practice Guide NCER 2007-2004. National Center for Education Research, Institute of Education Sciences, U.S. Department of Education. <https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/20072004.pdf>.

Sweller, John. 1988. “Cognitive Load During Problem Solving: Effects on Learning.” *Cognitive Science* 12 (2): 257–85. <https://doi.org/10.1207/s15516709cog1202_4>.

Timbers, Tiffany A., and Mine Çetinkaya-Rundel. 2026. “Ten Simple Rules for Teaching Data Science.” *PLOS Computational Biology* 22 (6): e1014338. <https://doi.org/10.1371/journal.pcbi.1014338>.

Tippett, Christine D. 2010. “Refutation Text in Science Education: A Review of Two Decades of Research.” *International Journal of Science and Mathematics Education* 8 (6): 951–70. <https://doi.org/10.1007/s10763-010-9203-x>.

Walker, Ruth. 2009. *Education at Bat: Seven Principles for Educators*. Usable Knowledge, Harvard Graduate School of Education. <https://www.gse.harvard.edu/ideas/usable-knowledge/09/01/education-bat-seven-principles-educators>.

Wikipedia contributors. 2026. *Toy Problem — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Toy_problem>.

Wiktionary contributors. 2026a. *Example — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/example>.

Wiktionary contributors. 2026b. *Toy — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/toy>.
