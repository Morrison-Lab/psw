# Paper organization

Code

Published

Last modified: 2026-12-27 13:58:30 (PST)

Effective organization helps readers navigate your scientific paper and understand your findings. The structure of your paper should guide readers logically from your research question through your methods to your results and conclusions.

# 1 Write to clarify your thinking

Write down a question or an idea as soon as you have it, before you search for an answer. Writing it down helps you in these ways:

- You see what you need to know.
- You state the problem more precisely.
- You often answer the question yourself while writing it.

The computer scientist Leslie Lamport argues that a person who thinks without writing only thinks that they are thinking ([Lamport 2019](#ref-lamport2019think)).

# 2 Standard paper structure

## 2.1 Put the sections in the usual order

Most scientific papers follow the IMRaD structure:

- **Introduction**: Present the research question and background
- **Methods**: Describe how the study was conducted
- **Results**: Present the findings
- **Discussion**: Interpret the findings and their implications

Some papers combine Results and Discussion into a single section.

A paragraph that describes the order of a document, such as the road map at the end of an introduction or a course overview that lists its modules, must match the order the document has. Check it each time sections move, because moving a section does not move the sentence that lists it (Ezra, 2026-12-04, on the overview of the lds landing page in lds#3729). Where the order lives in a file, such as a website’s sidebar, generate the description from that file or cut it to what does not change, as psc’s rule to [avoid hard-coding data](https://morrison-lab.github.io/psc/chapters/coding-style.html#sec-avoid-hardcoding-external-data) says of every prose list.

## 2.2 Build the paper around one contribution

Choose the one contribution that a reader should remember, and state it in the title ([Mensh and Kording 2017](#ref-mensh2017ten), rule 1). Each further contribution takes space and attention from the first, so readers are less likely to be convinced by any of them. To test a draft, ask a reader to give its contribution in one sentence.

Before you draft, write an outline with one sentence for each paragraph that you plan ([Mensh and Kording 2017](#ref-mensh2017ten), rule 9). The sentence says what the paragraph will tell the reader, not only its topic. Then read the sentences in order:

- **A sentence that does not support the contribution**: cut its paragraph, or move it to the supplement. Keep the description of the sample and every analysis that you planned, even one that does not support the contribution.
- **A sentence that does not follow from the one before it**: reorder the paragraphs, or add the missing step.

> **NOTE:**
>
> **Example 1 (Outlining a Results section)**  
>
> R’s [`ToothGrowth` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ToothGrowth.html) give the length of the cells that grow teeth in 60 guinea pigs. Each animal received vitamin C at one of three doses (0.5, 1, or 2 mg per day), from one of two sources: orange juice or ascorbic acid, which is vitamin C itself. There were 10 animals in each of the six groups. The help page does not name the unit of length.
>
> > ❌ Title: “Vitamin C and tooth growth in guinea pigs”
> >
> > 1.  Descriptive statistics
> > 2.  Effect of dose
> > 3.  Orange juice and ascorbic acid
> >
> > ✅ Title: “At 0.5 and 1 mg of vitamin C per day, guinea pigs given orange juice had longer tooth-growth cells than those given ascorbic acid”
> >
> > 1.  The study had 60 guinea pigs, 10 at each combination of dose and source.
> > 2.  The mean cell length was greater at each higher dose, whichever source the animals received.
> > 3.  At 0.5 and 1 mg per day, the mean was 5 to 6 units greater with orange juice than with ascorbic acid.
> > 4.  At 2 mg per day, the two means were nearly equal, 26.1 units with each source.
>
> The ❌ outline lists topics, so it does not show what the paper contributes. The ✅ outline states findings, and each one after the first supports the title. Sentence 1 describes the sample. Sentence 2 shows that the mean cell length varied with the dose, which is why sentences 3 and 4 compare the two sources one dose at a time.

## 2.3 Answer first in a data analysis report

A data analysis report answers a question for someone who will act on the answer, such as a collaborator, a client, or an agency. That reader may stop after the first page, so a report does not keep the order of a paper:

- **Write down the question first, in the reader’s words**: Say what the reader has to decide. If you answered a different question from the one they asked, say so at once.
- **Answer it on the first page**: Give the main estimate with its uncertainty, what it means for the decision, and what the data cannot settle. As Ehrenberg ([1982](#ref-ehrenberg1982writing)) puts it, “Never hold back what matters.”
- **Organize the body by question, not by step**: Give each question its own section, with the method, the finding, and its limits together. The handout [*Structure of a Data Analysis Report*](https://homepage.cs.uri.edu/faculty/hamel/courses/2018/spring2018/csc310/paper-structure.pdf) describes a similar “question-oriented” body as one alternative to separate Methods and Results sections.
- **Move detail to an appendix**: Put the code, the diagnostic plots, and the full tables there, and point to each one from the sentence that depends on it.
- **Turn software output into sentences and tables**: Do not paste a printed model summary for the reader to interpret.

> **NOTE:**
>
> **Example 2 (Opening a report to a weaving mill)**  
>
> Suppose a mill asks at which tension its looms break the fewest threads. R’s [`warpbreaks` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/warpbreaks.html) count the breaks on 54 looms, 9 for each of two wools at each of three tensions.
>
> > ❌ This report describes an analysis of warp breaks. We first checked the data for errors. We then compared several models, which Section 2 describes.
> >
> > ✅ You asked which tension breaks the fewest threads. The answer depends on the wool.
> >
> > - **For wool B, use high tension.** We estimate 10.0 fewer breaks per loom than at medium tension (95% CI, 2.3 to 17.7).
> > - **For wool A, avoid low tension.** We estimate 20.0 more breaks per loom than at high tension (95% CI, 5.0 to 35.0). The data do not settle the choice between medium and high. We estimate 0.6 more breaks at high tension, and the interval runs from 9.0 fewer to 10.1 more.
>
> The ❌ version tells the reader what the authors did, in the order that they did it. The ✅ version answers the question, gives the uncertainty, and says what the data leave open. It also reports the two wools separately. An average over both would have hidden the clear answer for wool B.

Published advice disagrees about two choices:

- **Methods or results first**: Ehrenberg ([1982](#ref-ehrenberg1982writing)) puts the main results before the methods. A [handout for a statistical consulting course](https://ubc-stat.github.io/stat-550/schedule/handouts/report-formatting.html) puts the methods first, after a summary. Both put the main answer near the start, before the methods, so begin there and choose the later order to suit the reader.
- **Analyses that you tried and dropped**: The same handout says not to mention discarded ideas. The American Statistical Association’s statement on [*P* value](https://morrison-lab.github.io/sds/inference.html#def-p-value)s asks authors to disclose every analysis that they ran and how they chose which ones to report ([Wasserstein and Lazar 2016](#ref-wasserstein2016asa), Principle 4). This guide follows the statement: list the dropped analyses in the appendix, and say in the main text how many there were and where the list is. The reader needs that count to judge the *P* values that remain.

# 3 Organizing the Results section

The Results section presents your findings clearly and logically. How you organize this section depends on your research design and the complexity of your analyses.

## 3.1 Single outcome studies

When analyzing a single primary outcome, organize results by:

- Descriptive statistics first
- Main analysis results
- Sensitivity analyses or subgroup analyses

## 3.2 Multiple outcomes analyzed separately

When analyzing multiple outcomes separately, **group your results section by outcome** rather than by analysis type. This organization improves clarity and readability by keeping all information about each outcome together.

### 3.2.1 Why group by outcome

Grouping by outcome helps readers:

- Follow the story of each outcome from descriptive statistics through final results
- Compare findings across outcomes more easily
- Understand the complete picture for each outcome before moving to the next
- Navigate directly to outcomes of interest

### 3.2.2 How to organize by outcome

For each outcome, present:

1.  Descriptive statistics
2.  Main analysis results
3.  Sensitivity analyses
4.  Subgroup analyses (if applicable)

**Structure:**

    Results
    ├── Outcome 1: Mortality
    │   ├── Descriptive statistics
    │   ├── Main analysis
    │   ├── Sensitivity analyses
    │   └── Subgroup analyses
    ├── Outcome 2: Hospital readmission
    │   ├── Descriptive statistics
    │   ├── Main analysis
    │   ├── Sensitivity analyses
    │   └── Subgroup analyses
    └── Outcome 3: Quality of life
        ├── Descriptive statistics
        ├── Main analysis
        ├── Sensitivity analyses
        └── Subgroup analyses

### 3.2.3 What to avoid

**Don’t group by analysis type** when outcomes are analyzed separately:

    Results (POOR ORGANIZATION)
    ├── Descriptive statistics
    │   ├── Mortality
    │   ├── Hospital readmission
    │   └── Quality of life
    ├── Main analyses
    │   ├── Mortality
    │   ├── Hospital readmission
    │   └── Quality of life
    └── Sensitivity analyses
        ├── Mortality
        ├── Hospital readmission
        └── Quality of life

This forces readers to jump back and forth between sections to understand the complete story for any single outcome.

### 3.2.4 Exception: Shared descriptive statistics

If your descriptive statistics apply to all outcomes (for example, baseline characteristics in a clinical trial), present them once at the beginning before discussing individual outcomes.

# 4 Figures and tables

In a reading copy (a website, a preprint, or a draft circulated to coauthors), place figures and tables near the relevant text that describes them. A journal submission often needs a different layout ([Section 4.5](#sec-submission-layout)). Either way, number figures and tables sequentially and reference them in the text before they appear.

Each figure and table should have a clear, informative caption that allows readers to understand it without reading the main text.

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
> **Example 3 (Relabeling axes and a legend)**  
>
> > ❌ x-axis `age_yrs`, y-axis `sbp`, legend `trt_grp`: `ctrl`, `tx`
> >
> > ✅ x-axis “Age (years)”, y-axis “Systolic blood pressure (mm Hg)”, legend “Treatment group”: “Control”, “Treatment”
>
> In R with `ggplot2`, set the axis and legend titles with `labs()`, and recode the category levels before plotting, for example with `forcats::fct_recode()`.

## 4.2 Captions are captions, not headings

Give every figure and table a numbered caption, including those in the supplementary material. A table without a caption is incomplete, even when its contents are correct.

Attach each caption to its figure or table with your writing tool’s caption feature (in Quarto, the last line of a `#fig-` or `#tbl-` div), not as a section heading.

**Poor caption**: a section heading that reads “Supplementary Figure S43: Distribution of follow-up time”, placed above the figure

**Better caption**: “Distribution of follow-up time”, written as a caption attached to the figure, with its label and number generated by your writing tool rather than typed by hand (a supplementary “S” prefix may need extra setup in the tool)

A heading posing as a caption usually appears in the table of contents, takes on heading styling, and is not attached to its figure. Its number is typed by hand, so it falls out of step with the real numbering when figures are added, removed, or reordered.

## 4.3 Give a summary table one column per group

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

## 4.4 Line up the numbers in a table for comparison

Numbers are simpler to compare in a column than in a row ([Government Statistical Service 2018, 8](#ref-gss2018tables)). So lay out each column of numbers for that comparison:

- **Align the numbers to the right**, and align the column’s heading with them. Text is aligned to the left.
- **Give every number in a column the same number of decimal places** when the column holds one quantity. Add a trailing zero where a number needs one.
- **Use a font whose digits all have the same width**, if the format lets you choose. In a column that follows these three rules, ones sit under ones and tens under tens, so a longer positive number is always larger than a shorter one.
- **Separate thousands with a comma:** write “21,198”, not “21198”, unless the journal asks for another separator.
- **Order the rows by the numbers** that the text discusses, unless the rows have an order of their own, such as age groups or doses. An alphabetical order helps only a reader who looks up one row.
- **Keep one order of rows.** When several tables list the same groups, choose one order and keep it in all of them.

A table that has [one column per group](#summary-table-by-group) follows these rules in part. Each of its rows holds a different variable, so its rows keep the order in which the text discusses the variables.

Guidelines for tables in ecology ask for the first three rules ([Remshard and Queenborough 2023](#ref-remshard2023design)). The same paper checked the tables in published articles: “only 24% (n = 256) tables met the recommended right-flush alignment of numeric columns”. The guidance for British official statistics asks for alignment to the right, equal decimal places, and commas between thousands ([Government Analysis Function 2022](#ref-gaf2022tables)).

Ranking the rows emphasizes the relative positions of the entries, even when random variation largely determines those positions ([Government Statistical Service 2018, 10](#ref-gss2018tables)). So when the differences between neighboring rows could be due to chance, keep a standard order instead, such as the one that earlier papers on the topic use.

> **NOTE:**
>
> **Example 4 (The populations of the Pacific states)**  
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

## 4.5 Manuscript layout for journal submission

Many journals ask for figures and tables to follow the main text of a submitted manuscript rather than appear inline. Unless the journal’s instructions say otherwise, lay out a submission manuscript as follows:

- **Put all main-text figures and tables at the end of the main manuscript**, after the main text and the references, and before the supplementary material. The main text still cites each one by number.
- **Insert a page break before the supplementary material header**, so the supplement starts on a new page.
- **Keep each caption with its figure or table.** Insert a page break before the first figure or table and between consecutive ones, so that each one starts on a page where it fits with its caption. Do not let a caption fall on a different page from its figure or table, or split across a page break, unless it cannot be avoided, as when a figure or table and its caption together are taller than a full page.

In Quarto, the `{{< pagebreak >}}` shortcode inserts a page break in PDF and Word output, and a `::: {#refs}` div places the references where you put the div instead of at the end of the document. Write the figures and tables after that div.

## 4.6 Check the rendered layout

Captions, page breaks, and figure placement are properties of the rendered document’s layout. Problems with them are easy to miss when reading the source, and a check of the text and numbers alone will not catch them. Before calling a rendered manuscript reviewed, page through the PDF or Word output and check its layout, not only its text and numbers:

- Does every figure and table have a numbered caption?
- Does each caption sit on the same page as its figure or table?
- For a journal submission, do the main-text figures and tables come after the references and before the supplement, and does the supplementary material start on a new page?

# 5 Subsection headings

## 5.1 Write a descriptive heading

Use descriptive subsection headings to guide readers through your results. Headings should clearly indicate the content of each section.

**Poor heading**: “Analysis 1”

**Better heading**: “Association between treatment and mortality”

**Best heading**: “Treatment reduced mortality by 30%” (when appropriate and not overstating findings)

Write each heading as a verb phrase that names what the section does, such as “Interpreting the coefficients”, or as a plain statement of the result, as in the best heading above. Prefer the verb to a noun made from it: “Interpreting the coefficients” rather than “Interpretation of the coefficients”. A heading is not a question and does not tease the answer. Do not begin a heading, or a phrase after its colon, with who, what, when, where, why, how or which. A heading is not only a prepositional phrase either, such as “From a data table to the design matrix” or “In code”. A prepositional phrase with nothing after it names a direction or a place, not what the section does. A heading may open with a prepositional phrase when a clause follows it, as a result’s title often does: “Without an intercept, the residuals need not add up to zero”.

These rules hold for the title of an example, exercise, or remark div too. A definition’s title names the [term](../chapters/defining-terms.llms.md#def-term) it defines, and a result’s title is a sentence (see the [Title a result with the sentence it states](../chapters/theorems.llms.md#title-a-result-with-the-sentence-it-states) section).

**Poor headings**:

- “What the coefficients mean”
- “Fitting: where the cost comes from”
- “How sure are the coefficients?”
- “Regularization of the model”
- “From a data table to the design matrix”
- “In code”

**Better headings**:

- “Interpreting the coefficients”
- “Fitting the model by maximum likelihood”
- “Quantifying the uncertainty of the coefficients”
- “Regularizing the model”
- “Building the design matrix from a data table”
- “Fitting the model in R”

The check [`check-heading-titles`](https://github.com/Morrison-Lab/gha/blob/main/website/reference/check-heading-titles.qmd) fails a pull request that adds a heading or div title breaking these rules.

Do not put a hyperlink in the title of a div, such as a definition, a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), an example, an exercise, a remark, or a callout (Ezra, 2026-12-23). The title names what the div holds, and the body explains it, so leave the title’s words plain and link them where the body uses them. This covers a Markdown link, a bare URL, a cross-reference such as `@thm-x`, and a link that Quarto or an extension adds to code when the page renders.

> ❌ `#### The [chain rule](calculus.qmd#thm-chain-rule) for vectors`
>
> ✅ `#### The chain rule for vectors`

## 5.2 Give each heading one topic

An “and” in a heading often means the section covers two topics. Ask whether the pair is one unit. If it is not, split the section in two, or name the concept that covers both. If it is, keep the “and”.

How the “and” joins its parts says how likely the pair is one unit.

- **Unlike parts, a strong sign of two topics**: the “and” joins a prepositional phrase to another phrase, a phrase to a clause, or one action to another. A comma before the “and” in a title of two parts is a sign of this case too. Split the section, or name the concept that covers both parts.
- **Two noun phrases, often one unit**: “Terms and evidence” names one module, and so do “Words and sentences” and “Papers and presentations”. Keep such a pair when the section treats it as one subject. Split it when the section treats each noun on its own.

**Poor headings**:

- “Using the Hessian condition, and where it stops”
- “In papers and in talks”
- “Say what changed and why”

**Better headings**:

- “Using the Hessian condition to find a minimum”, with a second section that states where the condition stops
- “Writing a paper”, with a second section “Giving a talk”
- “Say why each change was made”, since the answer to why also says what changed

A pull request can add headings and div titles with an “and” in them to a Quarto file. The check [`check-heading-titles`](https://morrison-lab.github.io/gha/reference/check-heading-titles.html#review-list-of-titles-with-a-conjunction) lists these titles, strong cases first. The list is on the summary page of the pull request’s “Content checks” run. An “and” in a title never fails the pull request, because only you can tell whether a pair is one unit. Put `<!-- check-and-in-titles: allow: <reason> -->` on the heading’s line to leave it out of the list.

## 5.3 Give each page one topic

A page covers one topic, so a reader who wants that topic knows which page to open. Three signs show that a page holds two:

- **A title that joins two nouns with “and”, where neither depends on the other.** “Definite matrices and determinants” names two subjects that a reader looks up separately.
- **A vague catch-all title.** A title such as “Miscellaneous” or “Other topics” names no subject, so nothing in it says what the page is for.
- **Top-level sections that do not build on each other.** If you could reorder the sections, or delete one, without the others noticing, each section is a page.

Split the page when one of these signs holds, and give each new page a title that names its own topic.

Keep a page whose title joins two nouns when one is a special case of the other. “Variance and covariance” is one topic under a compound name, because the variance of a variable is its covariance with itself.

> **NOTE:**
>
> **Example 5 (Splitting a page that holds two topics)**  
>
> The [mathematics prerequisites site](https://morrison-lab.github.io/mds/) once had a page titled “Definite matrices and determinants”. Definiteness and the determinant are separate subjects, so determinants moved to a page of their own. The outlines below are a sketch of the split, not the page’s exact sections.
>
> > ❌ One page, “Definite matrices and determinants”, with the sections “Positive definite matrices,” “The determinant,” and “Cofactor expansion”.
> >
> > ✅ Two pages: “Definite matrices,” with the section “Positive definite matrices,” and “Determinants,” with the sections “The determinant” and “Cofactor expansion”.
>
> In the ❌ outline, the title names two subjects, and the sections fall into two groups that do not build on each other. In the ✅ outline, each title names one subject, and each page’s sections build on its title.

When you split a page, keep each moved section’s `{#sec-...}` id, and check that no link or cross-reference still points at the old page.

# 6 Heading levels

A page’s title is not a numbered level, so the sections of the page start at level 1. A page whose sections start at level 2 numbers them 0.1, 0.2 and so on under `number-sections: true`. Each heading is at most one level deeper than the heading before it. Four mistakes break this outline:

- **A skipped level.** A `###` heading directly after a `#` heading leaves a missing level 2, so the table of contents shows a gap and section numbers can read `1.0.1`.
- **A page that starts too deep.** A page whose first heading is level 2 or deeper usually kept the headings of the larger page it was split out of. Raise the headings when you move a section into its own page, and when you write a shared include, remember that it takes its level from the page that includes it.
- **A first heading that repeats the title.** A section copied into its own page often keeps its heading, so the page opens with its title twice. Drop the heading. If something links to `page.html#sec-newton`, keep that link working with an empty anchor such as `[]{#sec-newton}` at the top of the page. The anchor adds an empty paragraph, and a Quarto `@sec-newton` reference does not resolve through it, so a page that uses such a reference keeps its heading instead.
- **A heading with no sibling.** A level of headings divides its parent only when the parent holds at least two headings at that level, just as a section 1.1 implies a section 1.2. A lone heading adds a level of nesting and separates nothing, so a parent never holds exactly one numbered child heading (Ezra, 2026-11-20). The fix is usually to add another sibling heading, or to promote a child of the lone heading to be its sibling, not to remove the lone heading: a section that earned a heading often has a neighbor whose content sits untitled in the parent’s body. Remove the lone heading only when it names the same topic as its parent, as when one level 1 heading wraps the whole page and names the page’s topic in other words, with every section that divides the topic a level below it. Then drop the lone heading and raise the headings under it by one level. An unnumbered heading, such as a closing References section, may stand alone, because it ends the page instead of dividing it.

The `####` title of a definition, example or exercise div is not a heading in this sense.

> **NOTE:**
>
> **Example 6 (Dropping a heading that wraps the whole page)**  
>
> The [mathematics prerequisites site](https://morrison-lab.github.io/mds/) once had a page titled “Algebra” whose whole body sat under one heading, “Elementary Algebra,” until [mds#11](https://github.com/Morrison-Lab/mds/pull/11) removed that heading.
>
> > ❌ Title “Algebra”, then one heading, “Elementary Algebra”, then under it the headings “Equalities” and “Inequalities”.
> >
> > ✅ Title “Algebra”, then the headings “Equalities” and “Inequalities” at the top level of the page.
>
> In the ❌ outline, the table of contents has one entry, which restates the title, and the sections that divide the topic sit one level below it. In the ✅ outline, those sections are the entries of the table of contents.

> **NOTE:**
>
> **Example 7 (Adding siblings beside a lone subsection)**  
>
> The [bias-variance page](https://morrison-lab.github.io/lds/chapters/bias-variance.html) of the machine learning notes had one subsection, 1.1 “Reading the decomposition”, under its section 1, until the fix shown in the ✅ outline. The noise model, the definitions of the [bias](https://morrison-lab.github.io/lds/chapters/bias-variance.html#def-bias) and [variance](https://morrison-lab.github.io/lds/chapters/bias-variance.html#def-variance) of a prediction, and the decomposition itself sat untitled above it.
>
> > ❌ Section 1, then under it only 1.1 “Reading the decomposition”.
> >
> > ✅ Section 1, then under it four subsections:
> >
> > - 1.1 “The noise in the outcome”
> > - 1.2 “Bias and variance of a prediction”
> > - 1.3 “The bias-variance decomposition”
> > - 1.4 “Reading the decomposition”
>
> The ✅ outline keeps the lone heading and gives its untitled neighbors headings of their own.

The [`check-heading-levels` workflow](https://morrison-lab.github.io/gha/reference/check-heading-levels.html) in Morrison-Lab/gha flags the first three mistakes on the heading lines a pull request adds. Its [`check-heading-siblings` workflow](https://morrison-lab.github.io/gha/reference/check-heading-siblings.html) flags the fourth when a pull request adds or changes the lone heading or its parent, at the top level of a page or, for a numbered heading, at any depth ([gha#2170](https://github.com/Morrison-Lab/gha/pull/2170)).

The same test applies one level up, to a website’s navigation. A sidebar section, or a navbar menu, is a grouping level: like a heading with subsections, it groups the entries under it, so it needs at least two entries. A section that holds one page adds a click and separates nothing, so link that page directly in the sidebar, at the section’s level, and keep the section’s label as the link text (Ezra, 2026-12-10). For example, the Introduction module of the [functional programming notes](https://morrison-lab.github.io/ifp/chapters/functional-programming.html) holds one page, so its sidebar entry is a link to that page, labeled with the module’s number and name, not a collapsible section of that name with the page under it ([ifp#11](https://github.com/Morrison-Lab/ifp/pull/11)). The `check-heading-siblings` workflow flags a sidebar section or navbar menu with one entry when a pull request adds, changes, or deletes a line of it ([gha#2387](https://github.com/Morrison-Lab/gha/pull/2387)).

List the pages of a website’s menu in the order in which they build on each other: put each page after the pages whose content it uses (Ezra, 2026-09-28). Order the groups of pages in the same way. A reader who starts at the top of the menu then has what each page needs.

To find the order, compare the pages two at a time:

- **One page uses a definition, a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), or an example from the other page.** List the page that holds that content first. The links from one page to another show many of these uses.
- **Neither page uses the other page’s content.** Choose either order.
- **Each page uses content from the other page.** No order of the two pages is enough by itself. Choose the order that leaves the fewest uses of later content. Then, for each use that remains, move the content to the page that comes first, or move the passage that uses the content to the page that comes second. When neither move works, keep a link that says where the content is, as the [Avoid forward references](#avoid-forward-references) section describes.

Do not list the pages in the order in which you wrote them, or in alphabetical order, when some of the pages use content from others. Neither order shows what a reader needs first.

A page that only leads readers to the other pages can come first, although it links to later pages. Such pages include a home page, an overview, and a checklist of the site’s rules.

When you move a page in the menu, look for each place that still follows the old order:

- a link that now leads the reader to a later page
- a [paragraph that describes the order of the pages](#keep-a-road-map-in-step-with-the-document)
- a second menu that lists the same pages, when the site has both a navbar and a sidebar

In gha, the [`check-forward-crossrefs` check](https://morrison-lab.github.io/gha/reference/check-forward-crossrefs.html) reads the pages in the order of the sidebar and warns when a change to that order creates a forward reference. The [`check-nav-sync` check](https://morrison-lab.github.io/gha/reference/check-nav-sync.html) fails when the navbar and the sidebar list the pages in different orders.

> **NOTE:**
>
> **Example 8 (Moving a page after the pages that it uses)**  
>
> The navbar of the [mathematics prerequisites site](https://morrison-lab.github.io/mds/) once listed the page “Proof Writing” second. The worked example on that page was a [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) about a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), and the proof used a definition and [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) from the page “Linear Algebra”.
>
> > ❌ Notation, Proof Writing, Algebra, Calculus, Linear Algebra, Vector Calculus
> >
> > ✅ Notation, Algebra, Calculus, Linear Algebra, Vector Calculus, Proof Writing
>
> In the ❌ menu, the reader reaches the proof three pages before the content that the proof uses. In the ✅ menu, which [mds#13](https://github.com/Morrison-Lab/mds/pull/13) introduced, the reader reaches that content first. That pull request also deleted a sentence on the page “Notation” that sent readers ahead to “Proof Writing”, and added a link from “Proof Writing” back to “Notation”.
>
> The new order did not remove every use of later content. For instance, an example on the page “Notation” used the [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix), which the page “Linear Algebra” defined. A later pull request, [mds#56](https://github.com/Morrison-Lab/mds/pull/56), moved the sentence about the identity matrix from “Notation” to “Linear Algebra”.

# 7 Keep the text in reading order

A reader takes the text in the order it is written. The rules in this section keep each sentence, paragraph, and page readable from what comes before it.

## 7.1 Avoid forward references

A forward reference points the reader to content they have not reached yet. Common forms are:

- “as discussed below”
- “see the next section”
- “we will return to this later”
- a technical [term](../chapters/defining-terms.llms.md#def-term) or result used before the definition or theorem that introduces it

The reader must hold an unresolved pointer while reading the sentence that depends on it.

Fix a forward reference by moving the content ahead of the pointer, so that each definition or result precedes the sentences that use it. Then change “below” to “above”, or delete the directional word. Do not fix a forward reference by removing the hyperlink to the later definition or theorem while leaving the term in the sentence: the sentence still uses a concept the reader has not encountered, and the reader also loses the link to its definition.

When there is no good way to reorder the material, because every order would break the argument or split a group the reader needs together, keep the forward reference, and make it a working link. A linked forward reference is better than no link at all. Say what the link points to and where it is, as in “Table 2 (later in this section)”, with “Table 2” linked to the table. Do not delete the link and leave only the name. The reader then loses both the warning and the jump.

> **NOTE:**
>
> **Example 9 (Removing a forward reference)**  
>
> > ❌ The adjusted estimates, discussed in the next section, differ from the crude estimates. The adjustment, described below, uses age and sex.
> >
> > ✅ The adjustment uses age and sex. The adjusted estimates differ from the crude estimates.
>
> In the ❌ version, both pointers send the reader to content that comes later, so the reader sees “adjusted” before the paper says what was adjusted. In the ✅ version, the sentence that defines the adjustment comes first, so neither pointer is needed.

Four cases are not forward references to fix:

- An overview near the start that previews the structure of the whole document, such as “Section 2 describes the data, and Section 3 gives the results”. The reader is not meant to resolve the preview immediately.
- An overview of a group of items, such as “The next four exercises establish the properties of the logistic [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)”. Put it in its own paragraph before the first item, not inside the first item, because it describes the whole group and an item that carries it reads wrongly alone, or on its own slide. [Write about the subject, not about the text](../chapters/conciseness.llms.md#write-about-the-subject-not-about-the-text): say “The negative gradient decreases the cost function the most”, not “This exercise shows that the negative gradient is the best direction”.
- A sentence that names a figure or table placed beside it, such as “Table 2 shows the estimates”. The reader encounters the table at once.
- An exercise, with its solution, that asks the question that a following definition or theorem answers, as the [rule to ask before defining](../chapters/exercises.llms.md#ask-before-defining) requires. The exercise uses the idea before its name on purpose, and the definition or theorem that follows it gives the name.

A word such as “below” in an ordinary comparison, as in “values below the detection limit”, is not a pointer at all.

When you insert or move a section, check the references that name a position, such as “the two sections above”, “the previous section”, or “the next exercises”. Name the target instead, as in “the sections on mortality and morbidity”, so that a later insertion does not make the position wrong. When the target has a cross-reference label, link it instead of describing its position: write “Exercises `@exr-a` through `@exr-b` establish the properties”, not “The next exercises establish the properties”.

## 7.2 Lead with what is true

Do not state a claim and then retract or replace it a sentence or two later. Each sentence in such a passage can be true and cited; the defect is in the order. The reader builds a picture from the first sentence and has to discard it on reading the second. Common forms are:

- a claim followed by a sentence that opens “However, in practice”
- “In principle X; in practice Y.”
- a sentence whose only job is to withdraw the one before it

This order comes naturally when you learn the facts in that order. You started from the simple version, found the correction, and the prose retraces your path. The reader did not take that path and does not need to.

Fix the passage by reordering it, not by softening the retraction. State first, in full, what the method, program, or system does. Then present the simpler version or the earlier approach as an alternative, and the planned work as future work.

> **NOTE:**
>
> **Example 10 (Stating what a script does first)**  
>
> > ❌ The script reads every file in the data folder. In practice, it skips files whose names start with an underscore.
> >
> > ✅ The script reads every file in the data folder whose name does not start with an underscore.
>
> In the ❌ version, the reader learns that the script reads every file, and then has to drop that picture. In the ✅ version, one sentence says which files the script reads.

Stating a wrong idea first is right when the reader already holds it and the passage exists to correct it, as in [Refute common misconceptions](../chapters/teaching.llms.md#refute-common-misconceptions). What matters is whose idea it was: the reader’s, held before reading, or the writer’s own first draft.

The same rule applies to a review comment or reply that you revise. Where the platform allows replies, reply to the earlier comment with what is now true, instead of rewriting it. Where you can only edit the comment, replace its text with what is now true, and do not describe what it used to say.

## 7.3 State a rule before the case that prompted it

State a rule in its general form first, then list the cases that it covers, and then show the case that prompted it as an example. This order holds for any text that tells its reader what to do:

- a section of a style guide,
- a coding standard, and
- a laboratory protocol.

A rule often starts from one case, such as a comment on one sentence of a draft. A section that opens with that case seems to cover only that case, so a reader with a different case may not apply the rule.

To find the general form, ask why the rule holds in the first case, and then name every case that the same reason covers. If the reason covers only the first case, state the narrow rule.

> **NOTE:**
>
> **Example 11 (Widening a rule about gradients)**  
>
> The [Writing a quantity’s symbol on the left](../chapters/derivations.llms.md#writing-a-quantitys-symbol-on-the-left) section of this guide began as a rule about [gradient](https://morrison-lab.github.io/vcods/vector-calculus-gradients.html#def-vector-derivative)s. A review comment asked for the general principle instead ([psw#489](https://github.com/Morrison-Lab/psw/pull/489)).
>
> > ❌ When you state a gradient, write its symbol as the left-hand side of its expression.
> >
> > ✅ When you state the value of a quantity, write the quantity’s symbol as the left-hand side of the expression.
>
> The reason for the rule is that later steps need a symbol to cite, and that reason covers a [Hessian](https://morrison-lab.github.io/vcods/vector-calculus-hessian.html#def-hessian) and a [mean function](https://morrison-lab.github.io/sds/model-validation.html#def-mean-function) too. The ❌ draft listed those cases, but only after several sentences about gradients. The ✅ version opens with the rule for every quantity, lists the cases next, and keeps the gradient as its example.

A lesson is different, because its reader learns the idea by working toward it. There, start from a problem, as the [Order each page from its problem to its answer](../chapters/teaching.llms.md#order-each-page-from-its-problem-to-its-answer) section says.

## 7.4 Keep the narrative intact when you insert or remove content

An edit that inserts or removes a passage also changes the text around it (Ezra, 2026-12-10). Removing a passage includes moving it to another page or site, splitting a page, sending the passage to the outtakes, and deleting a duplicate. After the edit, read from the paragraph before the change to the paragraph after it, as a reader who never saw the old version, and check that each sentence still follows from the text now in front of it.

- After removing a passage, read what stays behind. Rewrite or delete a transition that introduced the removed passage, such as “Next, we prove that the [hyperplane](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-hyperplane) misses the origin”, since it now introduces something else. Link each [term](../chapters/defining-terms.llms.md#def-term) or [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) that the remaining text uses and the removed passage defined to the place where it now lives.
- After moving a definition or result away from its example, open the example with a sentence that states in words what the example applies, linked to its new home. Without that sentence the example illustrates nothing in the text before it. Do not copy the definition or result back to give the example something to follow: link it, as the rule to [link an earlier site’s definition](../chapters/naming-terms.llms.md#link-an-earlier-sites-definition) asks.
- After inserting a passage, read both of its edges. The sentence before the insertion should lead into it, and the sentence after the insertion should follow from the inserted text, not only from the text the insertion pushed away. Do not insert a passage between a statement and its example, or between a claim and the sentence that supports it.
- After rewording a passage, read the sentence after it too. An opening such as “For example”, “Therefore”, or “This” refers back to the passage, so it can stop making sense although no one edited it.
- After either kind of edit, check the references that name a position, as the [Avoid forward references](#avoid-forward-references) section describes.

A reviewer applies the same test (Ezra, 2026-12-10). Read the paragraphs around each changed line, not only the changed lines, and check that the unchanged text before and after an edit still reads as one argument. A coherence defect that an edit causes often sits entirely in lines the diff does not show, such as an example whose definition the diff removed from the page. The [`check-stranded-transitions` check](https://morrison-lab.github.io/gha/reference/check-stranded-transitions.html) in Morrison-Lab/gha flags an unchanged line that opens with such a transition right after a changed passage. The check cannot tell whether that line still follows, so a person or a reviewer reads the two together.

> **NOTE:**
>
> **Example 12 (Rereading the sentence after an edit)**  
>
> A page of calculus notes derived a formula for an [accumulation function](https://morrison-lab.github.io/mds/calculus-ftc.html#def-accumulation-function) $\antideriv$ and then evaluated it at one point. An edit reworded the passage between the two, which gives the value at $0$.
>
> > ❌ For $\realvar \in (0, 3]$, the accumulation function is $\antiderivf{\realvar} = 2 \realvar$. The first case in its definition gives $\antiderivf{0} = 0$. For example, $\antiderivf{1.5} = 3$.
> >
> > ✅ For $\realvar \in (0, 3]$, the accumulation function is $\antiderivf{\realvar} = 2 \realvar$. The first case in its definition gives $\antiderivf{0} = 0$. The formula gives the value at $\realvar = 1.5$: $\antiderivf{1.5} = 3$.
>
> In the ❌ version, “For example” announces an instance of the sentence before it, and the value at $1.5$ is not an instance of the value at $0$. In the ✅ version, the last sentence names the formula it applies.

> **NOTE:**
>
> **Example 13 (Anchoring an example whose result moved away)**  
>
> A page of machine learning notes finds a [hyperplane](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-hyperplane) of the horsepower and weight values whose predicted fuel economy is 25 miles per gallon. The [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) that a hyperplane with a nonzero [offset](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-affine-offset) misses the origin moved to the linear algebra notes, and the example that applied the result stayed behind.
>
> > ❌ The hyperplane misses the origin. For the hyperplane of inputs with a predicted fuel economy of 25 miles per gallon, check that the origin is not on it.
> >
> > ✅ The hyperplane misses the origin. [A hyperplane with a nonzero offset does not contain the origin](https://morrison-lab.github.io/lads/linear-algebra-affine-subspaces.html#thm-hyperplane-origin). For the hyperplane of inputs with a predicted fuel economy of 25 miles per gallon, whose offset is not zero, check that the origin is not on it.
>
> In the ❌ version, the reader meets a check with no reason to make it, because the result that motivates the check now lives on another page. In the ✅ version, the first sentence states the result, and its link leads to the result’s new home, so the example reads as an application of the result.

## 7.5 Order paragraphs for the reader

The start of each paragraph should show the reader what the paragraph is about and why it comes next.

### 7.5.1 Make each paragraph follow from the one before

A page reads as one argument when each paragraph starts from what the reader already has and answers a question that the text before it raised. The rule to [start a sentence from what the reader already knows](../chapters/conciseness.llms.md#start-a-sentence-from-what-the-reader-already-knows) orders the sentences of a paragraph. Paragraphs, exercises, examples, figures, and tables follow the same order: what the reader already knows comes first, and new information comes last.

- **Open from what the reader has:** begin each paragraph with an idea that the reader already has, usually one that the text before it ended on, and move from there to the new idea. A paragraph that shares nothing with the one before it is a [non sequitur](../chapters/conciseness.llms.md#connect-each-sentence-to-the-one-before).
- **Answer the question that the text raised:** each paragraph answers a question that the text before it made the reader ask. A paragraph that introduces a dataset comes after the text that raises the question, and says what in that question needs the data.
- **Introduce everything before it is used:** an exercise or example comes after every table, figure, [term](../chapters/defining-terms.llms.md#def-term), and dataset that it needs. A table, figure, term, or dataset that appears only in the exercise’s solution does not count, since the reader meets the exercise first. An exercise or example that needs a later table, figure, term, or dataset breaks this rule even when it never cites it. The [rule to ask before defining](../chapters/exercises.llms.md#ask-before-defining) puts an exercise before the definition or theorem that answers it, on purpose. Such an exercise uses the idea without the term or theorem that the following div states. The rule to introduce everything before its first use still forbids an exercise or example that needs a table, figure, term, or dataset that the page has not yet given. Ordering exercises and examples this way is the rule to [avoid forward references](#avoid-forward-references) applied to them, and that rule’s exceptions hold too. When no order works, add or keep a working link that says where the content is.
- **Name every referent:** “the question”, “the examples”, and “this data” each refer to something, so the text must state the question, the examples, or the data before the phrase. A figure does not ask a question: the text asks it, and the figure answers it. A sentence that refers to something the reader never met carries a [presupposition](../chapters/referring-to-terms.llms.md#def-presupposition) that the text does not support. The [guidance on what a reader has encountered](../chapters/referring-to-terms.llms.md#do-not-presuppose-what-the-reader-has-not-encountered) forbids such a presupposition.

The same order holds across the pages of a site and the chapters of a book. Put content on the earliest page, in reading order, that needs it, not on a later page whose topic it fits better. For a term, the [guidance on linking terms](../chapters/referring-to-terms.llms.md#define-in-the-earliest-document) already says to define it in the earliest document that needs it. Judge a move, split, or merge of pages by the reader’s whole path through them, not by the one page that it tidies. Moving a definition to a later page turns every earlier use of it into a forward reference, whether that use is a link or a plain mention of the term, so count those uses before the move. State the count, with the reason for the move, in the comment or issue that proposes the move and in the pull request description.

To check a page, do a read-through: read the page from top to bottom as a student who is meeting it for the first time. At each paragraph, name the question that it answers and the earlier text that raised that question. At each exercise or example, list the tables, figures, terms, and datasets that it needs, and check that each one comes before it. Do a read-through after writing a page, and review a change to it as the [section on keeping the narrative intact](#keep-the-narrative-intact-when-you-insert-or-remove-content) describes.

> **NOTE:**
>
> **Example 14 (Saying what question a dataset answers)**  
>
> > ❌ A [classification rule](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) splits the set of all [feature vectors](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-feature-vector) into pieces, one for each class that it predicts. Each piece holds the feature vectors that the rule assigns to its class.
> >
> > The Western Collaborative Group Study followed 3154 middle-aged men for coronary heart disease. The examples on this page classify the men of that study.
>
> > ✅ A [classification rule](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) splits the set of all [feature vectors](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-feature-vector) into pieces, one for each class that it predicts. Each piece holds the feature vectors that the rule assigns to its class.
> >
> > A rule of this kind can answer a question about one man: given his systolic blood pressure, will he develop coronary heart disease? To learn how often the rule’s answers are right, we need men whose blood pressure and outcome are both known. The Western Collaborative Group Study followed 3154 middle-aged men and recorded both.
>
> In the ❌ version, the second paragraph turns from classification rules to a cohort study with nothing to connect them, and “the examples” names examples that the reader has not met. In the ✅ version, the second paragraph opens from the rule that the first paragraph describes, states a question that such a rule answers about one man, says what data would show how well the rule answers it, and only then brings in the study that has that data.

> **NOTE:**
>
> **Example 15 (Placing an exercise after the table it needs)**  
>
> A page of machine learning notes asks students to translate a sentence into the words that statisticians use.
>
> > ❌ An exercise asks: rewrite “We trained a model on the features to predict the output, and learned the bias along with the other weights” the way a statistician would say it. Its solution then gives a table that pairs each machine learning word with the statistics word for it, such as *features* with *predictors* and *bias* with *intercept*.
>
> > ✅ A table pairs each machine learning word with the statistics word for it, such as *features* with *predictors* and *bias* with *intercept*. An exercise then asks: using the table, rewrite “We trained a model on the features to predict the output, and learned the bias along with the other weights” the way a statistician would say it.
>
> In the ❌ version, the student meets the exercise before the words that it tests, so the exercise asks for knowledge that the page has not given. In the ✅ version, the table comes first, and the exercise asks the student to apply it.

> **NOTE:**
>
> **Example 16 (Stating the question that a figure answers)**  
>
> > ❌ Figure 6 asks an inference question about four inputs of the `Auto` data at once, each input holding the other three fixed: horsepower, weight, acceleration, and model year.
>
> > ✅ Among cars that match in three of horsepower, weight, acceleration, and model year, how much does miles per gallon differ with the fourth? Figure 6 answers this inference question. For each of the four inputs, it shows the estimated difference in miles per gallon for one standard deviation more of that input, holding the other three fixed.
>
> In the ❌ version, the figure is said to ask a question that the text never states, so the reader has to guess what the figure is for. In the ✅ version, the first sentence asks the question, and the figure answers it.

A program can do part of the read-through. The [`check-forward-crossrefs`](https://morrison-lab.github.io/gha/reference/check-forward-crossrefs.html) check in gha reads the pages that a site’s sidebar lists, in order, and warns about three kinds of use:

- an exercise, example, solution, definition, or [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) div that cites a label defined later on its own page;
- a citation of a label defined on a later page;
- a plain mention of a term whose definition comes later (by default, only a term of two or more words).

On a pull request, the check compares the site with the pull request’s merge base and reports the forward references that the change creates, including one that a deletion creates, such as removing the earlier of two copies of a definition. It does not see a change inside a submodule. Its whole-tree mode reports the forward references on the whole site. In both modes it reports each term once per page. So the number it reports is not the count of uses that a move strands, nor a bound on it: it misses repeated mentions and one-word terms, and it can include an edited line that already held a use, or an ordinary word that matches a term. Count the uses by hand. By default it warns rather than fails. It warns on an exercise that asks before defining only when a line of the exercise or its solution cites the definition’s label or names a term of two or more words that the definition states. Such a line uses the term or label before the definition gives it, so reword the line to describe the idea without the term or the label. The check cannot see a citation of a label further down the same page in prose outside an exercise, example, solution, definition, or result div, or an exercise that needs a table without citing it. So it supports the read-through and does not replace it.

### 7.5.2 Begin a paragraph with its topic sentence

Give each paragraph one topic, and begin it with a *topic sentence* that states the topic or the paragraph’s main claim ([Strunk 1920](#ref-strunk1920elements), rules 8, 9). Every later sentence supports, explains, or limits that first one. The rule to [open from what the reader has](#make-each-paragraph-follow-from-the-one-before) applies inside the topic sentence: start it with an idea that the reader already has, and end it with the paragraph’s claim. A reader who skims the page then reads its main claims in order.

> **NOTE:**
>
> **Example 17 (Moving the finding to the start of a paragraph)**  
>
> These paragraphs describe R’s [`ChickWeight` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ChickWeight.html).
>
> > ❌ We estimated each chick’s daily weight gain by fitting a line to its weights with [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares). We then averaged those gains within each diet. The averages were 5.8, 8.6, 11.4, and 9.5 grams per day on diets 1, 2, 3, and 4. Chicks on diet 3 gained weight fastest.
> >
> > ✅ Of the four diets, diet 3 had the fastest estimated weight gain. We estimated each chick’s daily weight gain by fitting a line to its weights with least squares, and averaged those gains within each diet. The averages were 5.8, 8.6, 11.4, and 9.5 grams per day on diets 1, 2, 3, and 4.
>
> The ❌ version makes the reader hold four numbers before learning what they show. Both versions leave out the intervals of the four averages to keep the example short, and a paper needs them.

To check a draft, read only the first sentence of each paragraph, in order. Together, those sentences should give the argument of the section. Where those sentences do not, look for a cause and repair it:

- **The claim is buried:** move it to the start of its paragraph.
- **The paragraph holds two topics:** split it.
- **The paragraph supports no claim of the section:** move it or delete it.

## 7.6 Check that the document does not contradict itself

Two sentences in one document can each read well and still contradict each other. A reader who notices has a reason to doubt both. A reader who does not notice may remember the false one. So compare the document’s statements with each other before you share it.

Contradictions reach print. Nuijten et al. ([2016](#ref-nuijten2016prevalence)) used a program to recalculate p-values from papers in eight psychology journals, published from 1985 to 2013. In about half of the papers where the program found tests of a [null hypothesis](https://morrison-lab.github.io/sds/inference.html#def-null-hypothesis), at least one [p-value](https://morrison-lab.github.io/sds/inference.html#def-p-value) did not match the [test statistic](https://morrison-lab.github.io/sds/inference.html#def-test-statistic) and degrees of freedom printed beside it.

Make four comparisons:

- **Numbers with each other.** Check that a number given in two places is the same in both, that parts add up to their total, and that each p-value fits the test statistic and degrees of freedom beside it. If two numbers disagree, go back to the analysis to find the right one.
- **General statements with numbers.** Find each sentence that says how a quantity behaves in general, and check it against every number, table, and figure that it covers, anywhere in the document. If a number does not fit the sentence, check the number against its source. Correct the number if it is wrong, and otherwise correct the sentence.
- **Confident statements with limitations.** First list every limitation, every “may”, and every claim that the document calls uncertain. Then read each other sentence, and ask whether it would still be true if the uncertain claim turned out to be false. If it would not, weaken the sentence, or state the limitation in it. A search for the words of the limitation can miss the contradiction, because the confident sentence often uses different words.
- **New passages with old ones.** After you add a passage, reread the section that it joins and every other place that discusses the same subject, such as the abstract and the limitations. Look for a sentence that limits or denies what the new passage says. If you find one, decide from the evidence which statement is right, and correct the other. A reviewer who reads only the changed lines will not see the old sentence.

If two statements differ on purpose, say so where the reader meets the second one, and give the reason.

Two other rules ask for a similar reading. [Checking a summary](../chapters/supporting-claims.llms.md#check-summaries) compares the summary with the text that it summarizes, and [keeping the narrative intact](#keep-the-narrative-intact-when-you-insert-or-remove-content) asks whether the text still flows after an edit. The four comparisons apply to any two statements in the document.

> **NOTE:**
>
> **Example 18 (Matching a general statement to the reported means)**  
>
> R’s [`ToothGrowth` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ToothGrowth.html) give the length of the cells that grow teeth in 60 guinea pigs. Each animal received vitamin C at one of three doses, from one of two sources: orange juice or ascorbic acid. A report on the data contains two sentences, a page apart:
>
> > ❌ At every dose, the animals that received orange juice had longer cells, on average, than those that received ascorbic acid.
> >
> > At 2 mg per day, the average length was 26.1 units with each source.
>
> The first sentence covers every dose, and the second reports a dose where the two averages round to the same number. The number is correct, so the general statement has to change:
>
> > ✅ At 0.5 and 1 mg per day, the animals that received orange juice had longer cells, on average, than those that received ascorbic acid.
> >
> > At 2 mg per day, the average length was 26.1 units with each source.

## 7.7 Links to videos and other media

Place each link to a video, podcast, demo, or other external material by what the material covers:

- **One section or passage:** put the link in a short note right after that text.
- **Several sections, but not the topic of the whole document:** put the note after the first of those sections.
- **The topic of the whole document:** put the link in a Further reading section at the end, and [order that section by difficulty](../chapters/citations-evidence.llms.md#order-reference-lists-by-difficulty).

Do not collect links of the first two kinds in a list at the end of the document. If the text the note supports is a question followed by its answer, put the note after the answer, not between them.

A reader who has just finished a section is ready to use material about it. The same reader at the end of the document must guess which link goes with which section, and may never reach the list. A Further reading section can end the document because its items are about the topic of the whole document, so the reader does not have to match them to sections.

For each link:

- Write one line, such as “Video: Weinberger derives the descent direction (from 3:09).”
- Name the speaker and say what the material shows, in simple, literal words.
- Link the exact start time when the material covers more than the topic.
- Cite the source.

If a document already ends with a list of such links, move each link to the place that these rules give it. If the document already has a note for the link, delete the copy in the list instead of writing a second note. If the link has no place in the document, do not delete it. Move it to an outtakes file, which stays with the source files but is not part of the document. Delete the heading of the list when nothing is left under it.

Link public sites freely, because anyone can open them. Link a public course site even when it posts the solutions to its own exercises (Ezra, 2026-10-02). Students can usually find those solutions without the link, on their own or through an AI assistant, so leaving out the link rarely hides the solutions. To keep a graded question secure, [ask it in a setting that you control](../chapters/teaching.llms.md#match-datasets-and-assignments-to-the-reference-texts). Do not link private repositories, such as ones that hold graded homework or exams.

Back to top

## References

Ehrenberg, A. S. C. 1982. “Writing Technical Papers or Reports.” *The American Statistician* 36 (4): 326–29.

Government Analysis Function. 2022. *Data Visualisation: Tables*. Office for National Statistics. <https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-tables/>.

Government Statistical Service. 2018. *Effective Tables and Graphs in Official Statistics: Guidance for Producers*. Guidance Second edition, version 2.1. Office for National Statistics. <https://www.readkong.com/page/effective-tables-and-graphs-in-official-statistics-4977351>.

Lamport, Leslie. 2019. *Think and Write with Leslie Lamport*. Podcast interview, Mentors.fm. <https://mentors.fm/2019/08/13/think-and-write-with-leslie-lamport/>.

Mensh, Brett, and Konrad Kording. 2017. “Ten Simple Rules for Structuring Papers.” *PLOS Computational Biology* 13 (9): e1005619. <https://doi.org/10.1371/journal.pcbi.1005619>.

Nuijten, Michèle B., Chris H. J. Hartgerink, Marcel A. L. M. van Assen, Sacha Epskamp, and Jelte M. Wicherts. 2016. “The Prevalence of Statistical Reporting Errors in Psychology (1985–2013).” *Behavior Research Methods* 48 (4): 1205–26. <https://doi.org/10.3758/s13428-015-0664-2>.

Remshard, Miriam, and Simon A. Queenborough. 2023. “Design of Tables for the Presentation and Communication of Data in Ecological and Evolutionary Biology.” *Ecology and Evolution* 13 (7): e10062. <https://doi.org/10.1002/ece3.10062>.

Strunk, William, Jr. 1920. *The Elements of Style*. Harcourt, Brace; Howe. <https://www.gutenberg.org/ebooks/37134>.

Wasserstein, Ronald L., and Nicole A. Lazar. 2016. “The ASA’s Statement on p-Values: Context, Process, and Purpose.” *The American Statistician* 70 (2): 129–33. <https://doi.org/10.1080/00031305.2016.1154108>.
