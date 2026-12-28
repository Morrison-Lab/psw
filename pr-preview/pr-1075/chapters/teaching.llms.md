# Writing for teaching

Code

Published

Last modified: 2026-12-27 20:57:44 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. Anthropic’s AI model Claude drafted later revisions and additions. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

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

The rest of this chapter gives the rules for teaching materials. The [Dividing notes into units](../chapters/note-units.llms.md) chapter gives the rules for definitions, results, remarks, and the other blocks of the notes. The [Illustrating teaching materials](../chapters/teaching-illustrations.llms.md) chapter gives the rules for data, examples, and figures. The [Laying out teaching materials](../chapters/teaching-layout.llms.md) chapter gives the rules for pages, headings, slides, and note sheets. The [Writing exercises](../chapters/exercises.llms.md) chapter gives the rules for exercises and their solutions. The [Writing code for teaching](../chapters/teaching-code.llms.md) chapter gives the rules for labs and for the code that readers see. The chapters on [paper organization](../chapters/paper-organization.llms.md) and [manuscript submission](../chapters/manuscript-submission.llms.md) give the rules for papers.

# 2 Build the lecture from exercises and solutions

Active learning, in which students work through tasks themselves during class, improves exam performance over lecture alone ([Freeman et al. 2014](#ref-freeman2014active)). A practice guide from the Institute of Education Sciences rates the evidence as strong for two related practices: quizzes that bring students back to key content, and deep explanatory questions such as “why” and “how do you know” ([Pashler et al. 2007](#ref-pashler2007), recommendations 5b and 7). The exercise-first structure is this guide’s own convention for putting that result into practice. Pose each task as an exercise, give students time to try it, and then show the solution.

## 2.1 Order each page from its problem to its answer

A page of course notes answers one problem. The [rule to make each paragraph follow from the one before](../chapters/organizing-a-document.llms.md#make-each-paragraph-follow-from-the-one-before) orders the paragraphs of a page. The rules in this section order the page as a whole, from the problem it opens with to the answer it closes with. In between, each section answers a question that the problem or the section before it raised.

- **Open each page with a motivating problem** (Ezra, 2026-12-09). Before the first definition, pose one real problem from the course’s field whose answer needs the page’s main idea, as an `#exr-` div followed by its `#sol-` div. Prefer a documented real-world case, such as a known software bug or a real dataset, and link its source. A drill, such as “list the days that begin with T”, gives the reader no reason to care about the topic. A graded item cannot serve as the problem either. The solution answers informally, names the idea that the answer needs, and links that idea’s definition. That link goes to a later part of the page, which the [rule to avoid forward references](../chapters/organizing-a-document.llms.md#avoid-forward-references) allows for an exercise that asks before defining.

- **Place the problem before the first section heading,** after the page’s “Source” callout, with a slide break before it. The problem motivates the whole page, so it belongs under no single section, and a later move of the first section cannot carry it away. It gets no heading of its own, since a heading would make it one more section rather than the frame for all of them.

- **Open each section with the question that it answers.** Ask the question about the subject, as the rule to [write about the subject, not about the text](../chapters/conciseness.llms.md#write-about-the-subject-not-about-the-text) requires, not “In this section we …”. The question comes from the motivating problem or from what the section before it left open.

- **End each section with what its [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) leaves open.** The last paragraph says what the reader can now do, or what the result cannot yet answer, so that the question opening the next section is one the reader already has.

- **Carry one running example through the page.** Apply each new idea to the dataset or case of the motivating problem before bringing in another, so the reader meets one new idea at a time. Describe the dataset once, in its own callout, as the [rule to describe each dataset once](#describe-each-dataset-once) says.

- **Go from the concrete case to the general idea and back.** Each idea arrives in this order:

  1.  the problem;
  2.  an informal answer, in a solution;
  3.  the formal statement, in a definition div or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) div;
  4.  the statement applied to the problem.

  This order combines the rules to [ask before defining](../chapters/exercises.llms.md#ask-before-defining), to [lead with the simplest correct form of a definition](../chapters/note-units.llms.md#lead-with-the-simplest-correct-form-of-a-definition), and to [show each idea applied and in a figure](../chapters/teaching-illustrations.llms.md#show-each-idea-applied-and-in-a-figure).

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

# 3 Explain the subject clearly

Tell students exactly what each sentence, example, and dataset is about, and correct the mistakes that they bring to the subject.

## 3.1 Introduce a specific case as a specific case

A sentence with an indefinite subject and a bare verb states a general fact: “A [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression) classifier has a decision boundary” holds for every such classifier. Used for one particular case, the same form claims something false, and the reader must guess that you meant only one.

- Use “a” or “any” with a bare verb only for a statement that holds in every case.
- Introduce a specific case with “Consider a …”, “Suppose a …”, or “Let … be …”, and give its particular values in the same sentence.
- Refer back to it with “the” or “this”, and not with “a” again.

This applies Grice’s maxims of Quality, because the sentence is not true as written, and of Manner, because it is ambiguous between one case and all of them ([Grice 1975](#ref-grice1975)).

> ❌ A binary logistic regression classifier in two dimensions has parameter vector $[-2, 1, 0.5]'$.
>
> ✅ Consider a binary logistic regression classifier in two dimensions with parameter vector $[-2, 1, 0.5]'$.

## 3.2 Talk about the ideas, not the notes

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

## 3.3 Refute common misconceptions

When a topic has a well-known misconception, state the misconception, say that it is wrong, and explain the correct idea. A text written this way is a *refutation text*. Across two decades of science-education studies, students who read refutation texts were more likely to give up a misconception than students who read an ordinary explanation of the correct idea ([Tippett 2010](#ref-tippett2010)). An explanation that never mentions the misconception lets the reader keep both ideas.

- Name the misconception in the words that students use.
- Say plainly that it is wrong.
- Show why it fails, with an example or a counterexample.
- Put the refutation where the concept is defined or first used, so the reader meets the correction together with the concept.

> **NOTE:**
>
> **Example 7 (Refuting a misreading of the p-value)**  
>
> > ❌ The p-value is the probability, computed under the null hypothesis, of a test statistic at least as extreme as the one observed.
> >
> > ✅ The p-value is the probability, computed under the null hypothesis, of a test statistic at least as extreme as the one observed. A common misreading takes the p-value to be the probability that the null hypothesis is true. That misreading is wrong. The p-value is computed by assuming that the null hypothesis is true, so it cannot also be the probability that the null hypothesis is true.
>
> The ❌ version is correct, but a student who already holds the misreading can fit the definition to it without noticing the conflict.

# 4 Prepare the course materials

Place each topic, choose the datasets, set the assignments, keep lists in data files, write the rubrics, and credit other courses.

## 4.1 Put each topic where its readers first need it

Course notes that build on each other form a prerequisite sequence. Place each topic by its position in that sequence.

- **Put each topic on the earliest page whose readers need it.** Define a concept once, there, and link to that definition from the later pages. Material that two later pages both need belongs on the first page of the sequence that both of them build on, not copied into each of them.
- **Never rely on a later page for something a page needs.** A link to a later page, or to a page on a parallel branch of the sequence, is fine as further reading on an advanced topic. It never defines or explains what the page itself needs.
- **Link back after moving content up the sequence.** When material moves from a later page to one that comes before it, the later page then links to the new location.
- **Place a topic by two questions.** Does the material hang together as one subject? Which readers need it first? The course that uses the material follows from those two answers, and is no reason for either (Ezra, 2026-11-05). The same two questions decide where to split a site that has grown too large.

> ❌ `The rest is course content for CSCI 201, so it stays here.`
>
> ✅ `This is one coherent topic, and the discrete mathematics notes are the earliest site whose readers need it.`

> ❌ An introductory statistics page sends readers to a regression site for the definition of a [residual](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-residual).
>
> ✅ The introductory page defines the residual itself, and points to the regression site’s multilevel-model chapter as further reading.

## 4.2 Match datasets and assignments to the reference texts

Students can ask an AI assistant for a complete solution to any homework problem, so a problem is no more secure for never having been published (Ezra, 2026-11-04). Choose assignments for their fit with the course, not for novelty.

- Use as an in-class example the dataset that the reference texts and the other instructors of the course use for that topic. Depart from it only for a stated reason.
- Assign as homework the kinds of exercise that the reference texts and the other instructors generally assign for that topic, and use the same datasets they do.
- When adapting an exercise, figure, or example from a source, analyze the dataset that the source uses, or follow the source’s own simulation recipe, and cite the source. Use a different dataset only when it is better for the point being taught, and say why in the pull request (Ezra, 2026-11-15).
- Keep assessment that must be secure, such as an exam, in a setting the instructor controls, because a take-home problem cannot be.

Check the reference text itself before naming its datasets. Open the chapter and list the dataset each section uses, rather than recalling them.

## 4.3 Store structured data in structured formats

This rule applies to all teaching materials, in every course and every teaching repository.

- Keep a list or table of like items, such as courses, readings, channels or glossary [term](../chapters/defining-terms.llms.md#def-term)s, in a CSV, YAML or JSON file with one record per item. The page reads the file and builds the table or list with a short function, instead of holding a hand-written Markdown table.
- A data file can be counted, filtered, sorted and reused by another page, and a new row is a one-line change that a reviewer recognizes as a data change.
- List the file under the page’s `resources:` when the site publishes it.
- Convert an existing hand-written table in its own pull request, and render the page before and after to confirm that the output text is identical.
- A short list that no other page reads can stay as prose.

## 4.4 Write grading rubrics as checklists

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
> **Example 8 (A rubric as a checklist)**  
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

## 4.5 Credit other courses without summarizing them

- Write your own version of another course’s material, and credit the source in a collapsed `.callout-note` titled “Source”, not in running prose. [Adapting another course’s material](../chapters/citations-evidence.llms.md#adapting-another-courses-material) gives the details, including when a `::: notes` div is a safe alternative.
- Quote the primary source directly, and check the wording and page against the original. [Quote the original](../chapters/citations-evidence.llms.md#quote-the-original) explains why.
- Title a section by its topic, not by its author or course. [Put the content first](../chapters/citations-evidence.llms.md#put-the-content-first) explains why.
- Where the book is the subject rather than its authors, name the book by its title, because a bare citation key renders as the author list.

# 5 Rules that apply to all writing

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
