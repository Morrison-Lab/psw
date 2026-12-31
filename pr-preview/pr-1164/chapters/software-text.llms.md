# Writing for code review and software

Code

Published

Last modified: 2026-12-31 03:15:28 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Software projects depend on short documents:

- pull requests
- issues
- reviews and review comments
- commit messages
- READMEs
- [data dictionaries](#data-dictionary)
- code comments
- release notes

Readers of these documents often arrive without context on the change, so the rules in the other chapters apply to them too. This chapter lists the general rules that matter most here and adds a few that belong to software.

# 1 Apply the general rules

- [Write in the active voice](../chapters/conciseness.llms.md#write-in-the-active-voice) and name the actor before the action.
- [Limit complex sentence structures](../chapters/conciseness.llms.md#limit-complex-sentence-structures): write one main idea per sentence and avoid piling several subordinate clauses into one.
- Cut filler and prefer plain words ([Word choice](../chapters/word-choice.llms.md)).
- [Scan for clichés](../chapters/avoid-cliches.llms.md) before you post non-trivial prose. Skip the scan for code, terse status lines, and short replies, which are too short to contain a cluster of tells.
- [Put lists in bullet points](../chapters/conciseness.llms.md#put-lists-in-bullet-points).

# 2 Report changes and findings

## 2.1 Say what changed and why

- Open a pull request description with the behavior a reader would see before and after the change.
- Explain the reason for the change in the commit message, not only the content of the diff.
- State what you checked and what you did not.
- Link the issue, the data, or the document that motivates the change.

> ❌ Update plotting code.
>
> ✅ Label the y-axis in original units, so the figure no longer shows log-odds.

## 2.2 Settle each question you raise

Answer each question that a review, a reply, or a status note raises. When you can check the answer, check it and state it. When you cannot, say what you did not check, why, and who will check it. A sentence that only reports that a question is open leaves the reader to find out who owns it, and nobody may own it.

A review that follows an earlier review settles each earlier finding by name: fixed, with the commit or line that fixed it, or still open, with what remains.

> ❌ Whether the earlier findings are still open is not settled by this review.
>
> ✅ The two earlier findings are fixed: the unlinked [term](../chapters/defining-terms.llms.md#def-term) on line 12 now links its definition, and the passive sentence on line 40 now names its actor.
>
> ✅ I did not re-read the earlier findings, because this review covers only the new commit; the next full review checks them.

“State what you checked and what you did not”, in the [Say what changed and why](#say-what-changed-and-why) section, asks for the second ✅ form only when the first is out of reach. The ❌ sentence also breaks the rules of two sections of Conciseness: the [Write in the active voice](../chapters/conciseness.llms.md#write-in-the-active-voice) section and the rule to [make the actor the subject, not a clause](../chapters/conciseness.llms.md#make-the-actor-the-subject-not-a-clause) in the [Lead with the subject](../chapters/conciseness.llms.md#lead-with-the-subject) section.

## 2.3 Report a problem with what a reader needs to reproduce it

You may report a problem as an issue in a repository, as a question on a forum, or in a message to a colleague. The reader cannot see your screen. So give that reader what is needed to cause the same problem on another computer.

Some of those facts are hard to give. In a survey of the developers and users of three software projects, most of the developers found three items helpful:

- the steps that reproduce the problem
- the stack trace, which lists the function calls that were running when the program failed
- a test case

The same three items were the hardest ones for users to provide ([Zimmermann et al. 2010](#ref-zimmermann2010bug), Abstract).

> **NOTE:**
>
> **Definition 1 (Minimal reproducible example)**  
>
> A **minimal reproducible example** of a problem is code, with the data that it needs, that causes the problem on another person’s computer and contains nothing that the problem does not need ([Wikipedia contributors 2026c](#ref-wikipedia_minimal_reproducible_example)).

> **NOTE:**
>
> R users often call a [minimal reproducible example](#def-minimal-reproducible-example) a “reprex”, after the [reprex package](https://reprex.tidyverse.org/), which runs the code and formats it with its output.

> **NOTE:**
>
> **Example 1 (Code that is not a minimal reproducible example)**  
>
> The whole script of a long analysis is not a [minimal reproducible example](#def-minimal-reproducible-example) of an error in one of its steps, because most of its lines have nothing to do with the error. The line that failed is not a minimal reproducible example either if it uses an object that the reader does not have.

The [Send a written question](../chapters/writing-to-think.llms.md#send-a-written-question) section lists four parts of any written question. A report of a problem needs more parts. Put all the parts of the report in this order, and leave out only what does not apply or what the reader already has:

1.  **Title.** Name the command or the feature that went wrong, and say what it did. Readers decide from the title whether to open a report.
2.  **Goal.** Say in one sentence what you are trying to do. The reader may know a better way to do it.
3.  **Example.** Give a [minimal reproducible example](#def-minimal-reproducible-example). The [Getting Help with Code](https://morrison-lab.github.io/psc/chapters/coding-practices.html#sec-getting-help-with-code) section of the lab’s guide to coding says how to make one in R. If the problem involves no code, number the steps that cause it, such as each menu item that you chose.
4.  **What happened.** Copy the whole output as text, with any error message. A reader can search the words of a text and paste them into a program, but cannot do so with a picture of the words. If the error message does not say which function failed, add the stack trace, which R prints with [`traceback()`](https://stat.ethz.ch/R-manual/R-devel/library/base/html/traceback.html). Add a picture only if the problem is how something looks, and say in words what is wrong in it.
5.  **What you expected.** Say what you expected instead, and why. If you leave out what you expected, the reader may look at the output and find nothing wrong.
6.  **Versions.** Give the version of each program and package that the example or the steps use, and the operating system.
7.  **What you tried.** Name any documentation and earlier reports that you read, and give the outcome of each change that you made.
8.  **Question.** Ask your question last, unless you only want to tell the maintainers about a fault.

Check the report before you send it:

- **Separate what you saw from what you guess.** Call a guess about the cause a guess. A wrong guess that is stated as a fact sends the reader to the wrong place.
- **Report one problem.** Two problems can have different causes, and a report of two problems stays open until someone has solved both problems.
- **Remove private information.** Replace data about real people with invented data or with a public dataset. Rewrite the code so that it needs no password and contains no personal name, not even in the name of a folder. If it cannot run without one of them, put a placeholder there, and say what the reader must fill in. Take passwords and personal names out of the output too, the names of folders included, and mark each place where you took something out.
- **Run the example again.** Copy it from the report into a new session of the program, fill in any placeholder, and confirm that it causes the problem that you describe. If you gave numbered steps instead, follow them again as you wrote them. If the problem comes and goes, say how many times you ran the example or followed the steps and how many of those times the problem appeared.

If you solve the problem yourself later, add the solution where you reported the problem. Another person with the same problem may find your report, and a reply that says only “Solved, thanks” does not help that person.

A request for a new feature has no failure to reproduce. Describe the task that you cannot do now, and then the change that you propose. The maintainers may know another way to do the task.

> **NOTE:**
>
> **Example 2 (Asking about an error from [`anova()`](https://rdrr.io/r/stats/anova.html))**  
>
> Two versions of a report ask about the same error. They use R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html) ([Chambers et al. 1983](#ref-chambers1983graphical)).
>
> > ❌ Title: [`anova()`](https://rdrr.io/r/stats/anova.html) not working
> >
> > I get an error when I compare my models. There is a bug in R. Can anybody help? A picture of my screen is attached.
> >
> > ✅ Title: [`anova()`](https://rdrr.io/r/stats/anova.html) stops with an error for two [linear model](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression)s of the same data frame
> >
> > I want to test whether solar radiation improves a linear model of ozone that already has temperature.
>
> > ``` downlit
> > fit_small <- lm(Ozone ~ Temp, data = airquality)
> > fit_large <- lm(Ozone ~ Temp + Solar.R, data = airquality)
> > anova(fit_small, fit_large)
> > #> Error in `anova.lmlist()`:
> > #> ! models were not all fitted to the same size of dataset
> > ```
>
> > I expected a table with a [partial F test](https://morrison-lab.github.io/sds/r-squared-nested-models.html#def-partial-f-test), because both models use the same data frame. I ran the code in a new session of R version 4.6.2 (2026-10-29) on Ubuntu 26.04.1 LTS, with no packages loaded beyond the ones that R loads itself.
> >
> > The [help page of `anova.lm()`](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/anova.lm.html) says that missing values can cause this error. `Solar.R` is missing on 7 of the 153 days. My guess is that the two models leave out different days.
> >
> > How do I fit both models to the same days?
>
> The title of the ❌ version does not say what [`anova()`](https://rdrr.io/r/stats/anova.html) did. The report gives no code, and any error message is in a picture, so its reader can neither run the code nor search for the message. The report also states a guess about R as a fact.
>
> The three lines of code in the ✅ version are a [minimal reproducible example](#def-minimal-reproducible-example): the data come with R, and the error needs every line. The guess is labeled as a guess, and it is right. One reply can answer the question: fit both models to the days on which `Solar.R` is not missing.

# 3 Decide writing style here, not by imitation

The repo maintainers make each writing-style decision explicitly and record it in this book. Take a writing-style choice from this book, not from the prose around your edit. A neighboring page shows what someone wrote once, not what the maintainers decided. When this book does not say how to write something, raise the question as an [issue on psw](https://github.com/Morrison-Lab/psw/issues), with your recommendation, instead of copying a nearby page. Code style follows the same rule in [psc](https://morrison-lab.github.io/psc/).

# 4 Comment code sparingly

- Write a comment that says why the code does what it does, and let the code say what it does.
- Keep each comment as short as it can be while still giving the reason.
- Update or delete a comment when the code changes.

# 5 Check CRAN before you name an R package

Before you propose a name for an R package, check that nobody already uses it. Search these places, and report the result with the name:

- the package page on [CRAN](https://cran.r-project.org/), at `https://cran.r-project.org/web/packages/<name>/index.html`, which returns 404 when the name is free;
- the CRAN archive, at `https://cran.r-project.org/src/contrib/Archive/<name>/`, because a removed package still holds its name;
- [Bioconductor](https://www.bioconductor.org/).

A name that CRAN has used is usually unavailable for a new package and confuses users, so pick a different name.

# 6 Write for the people who use the project

A README, a data dictionary, and release notes are for people who did not do the work behind the project. Many of them never read its code.

## 6.1 Answer a newcomer’s questions in the README

A README is the first file that a visitor to a repository reads. Hosting sites such as [GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) show it on the repository’s main page. Write it for someone who has never heard of the project, and answer that reader’s questions in this order:

1.  **What is it?** Say in one sentence what kind of project it is, such as an R package, a dataset, or the analysis behind a paper, and what it does. Link the website or the paper, if there is one.
2.  **Why would I use it?** Name the problem that it solves, and how it differs from the other ways to solve that problem.
3.  **Is it ready to use?** Say whether the project is being developed, finished, or no longer maintained.
4.  **How do I start?** For software, give the commands that install it, and then the shortest example that shows some output. For a dataset or an analysis, say which file to open or run first. For a book or a website, link the published version.
5.  **Where do I get help?** Link the full documentation, and say where to ask a question or report a problem.
6.  **Who maintains it, and what may I do with it?** Name the maintainers and the license. Say how to cite the project and how to contribute to it.

GitHub’s page says that READMEs typically answer five of these questions, all but the third. Many READMEs leave some of the six answers out. One study read a random sample of 393 English READMEs of software projects on GitHub, leaving out files smaller than 2 KB. In that sample, 97.0% said what the project was and 88.5% said how to use it, but only 25.7% said why someone would use it and 21.4% gave its status ([Prana et al. 2019](#ref-prana2019readme), Table 3).

Three habits keep a README useful:

- **Keep it short.** Move anything that a newcomer does not need, such as a full reference or a design history, to its own document, and link that document.
- **Run the commands before you publish them.** Copy them from the README into a fresh clone of the repository, on a computer or in a container that has never run the project. On your own computer, a package that you installed long ago hides a missing installation step.
- **Update it with the project.** Change the README in the same pull request as the change that makes it wrong, such as a renamed function, a new installation step, or a new maintainer.

Two kinds of repository need more:

- **The analysis behind a paper.** Say where the data are and how a reader gets access to them. Give the order in which to run the scripts, the script that makes each table and figure, and the versions of the software.
- **A dataset.** Say who collected the data, when, where, and how, and how the files were made from the raw data. Describe each file in a sentence. Link the [data dictionary](#data-dictionary), which defines each variable. Cornell University’s [guide to READMEs for research data](https://data.research.cornell.edu/data-management/sharing/readme/) has a template.

> **NOTE:**
>
> **Example 3 (Opening this guide’s README)**  
>
> > ❌ This repository holds the Quarto source of psw. Run `quarto render` to build it.
> >
> > ✅ A style guide for writing in science, technology, engineering, and mathematics (STEM), with a focus on writing about statistical data analysis.
> >
> > Read it at <https://morrison-lab.github.io/psw/>.
>
> The ❌ version does not say what psw is, and its command helps only someone who wants to change the guide. The ✅ version is how [this guide’s README](https://github.com/Morrison-Lab/psw/blob/main/README.md) opens. It says what the project is, and then sends the reader to the website, because most people come to read the guide, not to build it. The commands that build the site come later in the file.

## 6.2 Describe each variable in a data dictionary

Column names are short, so they rarely say what the columns hold. When you share a dataset, share a data dictionary with it.

> **NOTE:**
>
> **Definition 2 (Data dictionary)**  
>
> A **data dictionary** is a document that says what each variable in a dataset means and which [values the variable can take](https://morrison-lab.github.io/mds/algebra-sums.html#def-range-of-variable) ([Buchanan et al. 2021](#ref-buchanan2021getting); [Wikipedia contributors 2026b](#ref-wikipedia_data_dictionary); [Wiktionary contributors 2026](#ref-wiktionary_data_dictionary)).

> **NOTE:**
>
> “Codebook” often means the same as “[data dictionary](#def-data-dictionary)” ([Buchanan et al. 2021](#ref-buchanan2021getting)). In a narrower sense, a codebook lists the codes that stand for a dataset’s variables and their values ([Wikipedia contributors 2026a](#ref-wikipedia_codebook)).

> **NOTE:**
>
> **Example 4 (A listing that is not a data dictionary)**  
>
> R’s [`str()` function](https://stat.ethz.ch/R-manual/R-devel/library/utils/html/str.html) prints the name, the type, and the first few values of each column of a data frame. For R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html), that output is not a [data dictionary](#def-data-dictionary), because it does not say what any column means.

Start the dictionary with the facts that apply to the whole table:

- **Rows.** Say what one row is, such as one person, one visit, or one day. Name the columns that together identify a row.
- **Known problems.** Say which values are wrong or doubtful, and which ones a reader cannot compare, such as readings from before and after a change of instrument.

Then give each column of the data a row of its own in the dictionary:

- **Name.** Copy the name exactly as the data file spells it.
- **Meaning.** Say what was measured, and where, when, and how. A description that only repeats the name tells the reader nothing.
- **Values.** For a measurement, give the units. Also give the smallest and the largest value that you expect, or the ones in the data if the data are final, and say which of the two you give. For a category, give the meaning of each code.
- **Missing values.** Give each code for a missing value, and its reason.
- **Source.** For a column that you computed, give the formula and the columns that it uses.

If you do not know one of these facts, say so.

A code that the dictionary leaves out can pass for a measurement. In the 2017–2018 data of the [National Health and Nutrition Examination Survey](https://www.cdc.gov/nchs/nhanes/index.html), the column `ALQ130` holds the average number of alcoholic drinks that a person had on the days when that person drank. The survey’s [codebook](https://wwwn.cdc.gov/nchs/data/nhanes/public/2017/datafiles/ALQ_J.htm) says that 777 means “refused” and 999 means “don’t know”. One person has the code 777, and five have the code 999. Someone who took those six entries for numbers of drinks would raise the mean of the 3,495 entries that are not blank by about 1.6 drinks.

> **NOTE:**
>
> **Example 5 (Describing two columns of air quality data)**  
>
> R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html) ([Chambers et al. 1983](#ref-chambers1983graphical)) have six columns. Two versions of a dictionary describe the columns `Ozone` and `Temp`.
>
> > ❌ [Table 1](#tbl-data-dictionary-names) describes the columns.
> >
> > | Name    | Meaning     | Values |
> > |:--------|:------------|:-------|
> > | `Ozone` | Ozone level | Number |
> > | `Temp`  | Temperature | Number |
> >
> > Table 1: Two columns of the air quality data, described by their names.
> >
> > ✅ Each row is one day in New York, from May 1 to September 30, 1973. The columns `Month` and `Day` identify the row. The ozone and the temperature were measured at different places, so the temperature is not the one at the ozone monitor. R’s help page lists no wrong or doubtful values, and it does not say which instruments took the readings. [Table 2](#tbl-data-dictionary-meanings) describes the columns `Ozone` and `Temp`.
> >
> > | Name | Meaning | Values | Missing values |
> > |:---|:---|:---|:---|
> > | `Ozone` | Mean ozone from 1 to 3 p.m. at Roosevelt Island | Parts per billion, 1 to 168 in the data | `NA` on 37 days, reason not given on R’s help page |
> > | `Temp` | Highest temperature of the day at LaGuardia Airport | Degrees Fahrenheit, 56 to 97 in the data | None |
> >
> > Table 2: Two columns of the air quality data, with the place, the time, the units, and the missing values of each.
>
> The ❌ version repeats the column names in other words. The ✅ version gives the place, the time, and the units of each column, and it warns a reader who wants to plot ozone against temperature. It also says what its author could not find out.

Before you share the dictionary, give it to someone who has never worked with the data. Ask that person to explain one row of the data in full sentences. Each question that they ask you shows a fact that the dictionary leaves out.

Keep the dictionary in a file of its own beside the data. When you change the data, update the dictionary in the same commit. The [chapter on `data-dict.yaml`](https://morrison-lab.github.io/wai/chapters/data-dict.html) in the lab’s notes on working with AI describes a file format for [data dictionaries](#def-data-dictionary) of Parquet files and database tables, and a program that checks the data against the dictionary.

## 6.3 Write release notes for the user

- Describe each change by its effect on the user, not by the file that changed.
- Put breaking changes first, because the user must act on them.

# 7 Nest document source files by heading level

Split a long Quarto document into files that follow its headings:

- The page file holds the YAML header, the macros include, every first-level heading, and an include of the body of each first-level section.
- A section body holds that section’s second-level headings, and an include of the body of each subsection.
- Continue the same way at each deeper level.
- A file holds the headings nested below its own section’s heading, never that heading itself, so no file only adds one heading to one include.

Readers and reviewers then find the outline in one place, and an author edits each file as a unit. Apply the structure to a page when you edit it, and leave pages you are not editing as they are.

Back to top

## References

Buchanan, Erin M., Sarah E. Crain, Ari L. Cunningham, et al. 2021. “Getting Started Creating Data Dictionaries: How to Create a Shareable Data Set.” *Advances in Methods and Practices in Psychological Science* 4 (1). <https://doi.org/10.1177/2515245920928007>.

Chambers, John M., William S. Cleveland, Beat Kleiner, and Paul A. Tukey. 1983. *Graphical Methods for Data Analysis*. Wadsworth & Brooks/Cole.

Prana, Gede Artha Azriadi, Christoph Treude, Ferdian Thung, Thushari Atapattu, and David Lo. 2019. “Categorizing the Content of GitHub README Files.” *Empirical Software Engineering* 24 (3): 1296–327. <https://doi.org/10.1007/s10664-018-9660-3>.

Wikipedia contributors. 2026a. *Codebook — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Codebook>.

Wikipedia contributors. 2026b. *Data Dictionary — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Data_dictionary>.

Wikipedia contributors. 2026c. *Minimal Reproducible Example — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Minimal_reproducible_example>.

Wiktionary contributors. 2026. *Data Dictionary — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/data_dictionary>.

Zimmermann, Thomas, Rahul Premraj, Nicolas Bettenburg, Sascha Just, Adrian Schröter, and Cathrin Weiss. 2010. “What Makes a Good Bug Report?” *IEEE Transactions on Software Engineering* 36 (5): 618–43. <https://doi.org/10.1109/TSE.2010.63>.
