# Paper organization

Code

Published

Last modified: 2026-12-28 07:38:31 (PST)

Effective organization helps readers navigate your scientific paper and understand your findings. The structure of your paper should guide readers logically from your research question through your methods to your results and conclusions.

This chapter gives the rules for the sections, figures, and tables of a paper. The [Organizing a document](../chapters/organizing-a-document.llms.md) chapter gives rules for any document, including a paper: how to write headings, keep a road map up to date, put the text in order, check it for contradictions, and place links to media.

# 1 Standard paper structure

## 1.1 Put the sections in the usual order

Most scientific papers follow the IMRaD structure:

- **Introduction**: Present the research question and background
- **Methods**: Describe how the study was conducted
- **Results**: Present the findings
- **Discussion**: Interpret the findings and their implications

Some papers combine Results and Discussion into a single section.

## 1.2 Build the paper around one contribution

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

## 1.3 Answer first in a data analysis report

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

# 2 Organizing the Results section

The Results section presents your findings clearly and logically. How you organize this section depends on your research design and the complexity of your analyses.

## 2.1 Single outcome studies

When analyzing a single primary outcome, organize results by:

- Descriptive statistics first
- Main analysis results
- Sensitivity analyses or subgroup analyses

## 2.2 Multiple outcomes analyzed separately

When analyzing multiple outcomes separately, **group your results section by outcome** rather than by analysis type. This organization improves clarity and readability by keeping all information about each outcome together.

### 2.2.1 Why group by outcome

Grouping by outcome helps readers:

- Follow the story of each outcome from descriptive statistics through final results
- Compare findings across outcomes more easily
- Understand the complete picture for each outcome before moving to the next
- Navigate directly to outcomes of interest

### 2.2.2 How to organize by outcome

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

### 2.2.3 What to avoid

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

### 2.2.4 Exception: Shared descriptive statistics

If your descriptive statistics apply to all outcomes (for example, baseline characteristics in a clinical trial), present them once at the beginning before discussing individual outcomes.

# 3 Figures and tables

In a reading copy (a website, a preprint, or a draft circulated to coauthors), place figures and tables near the relevant text that describes them. A journal submission often needs a different layout ([Section 3.5](#sec-submission-layout)). Either way, number figures and tables sequentially and reference them in the text before they appear.

Each figure and table should have a clear, informative caption that allows readers to understand it without reading the main text.

## 3.1 Label variables in plain words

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

## 3.2 Captions are captions, not headings

Give every figure and table a numbered caption, including those in the supplementary material. A table without a caption is incomplete, even when its contents are correct.

Attach each caption to its figure or table with your writing tool’s caption feature (in Quarto, the last line of a `#fig-` or `#tbl-` div), not as a section heading.

**Poor caption**: a section heading that reads “Supplementary Figure S43: Distribution of follow-up time”, placed above the figure

**Better caption**: “Distribution of follow-up time”, written as a caption attached to the figure, with its label and number generated by your writing tool rather than typed by hand (a supplementary “S” prefix may need extra setup in the tool)

A heading posing as a caption usually appears in the table of contents, takes on heading styling, and is not attached to its figure. Its number is typed by hand, so it falls out of step with the real numbering when figures are added, removed, or reordered.

## 3.3 Give a summary table one column per group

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

## 3.4 Line up the numbers in a table for comparison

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

## 3.5 Manuscript layout for journal submission

Many journals ask for figures and tables to follow the main text of a submitted manuscript rather than appear inline. Unless the journal’s instructions say otherwise, lay out a submission manuscript as follows:

- **Put all main-text figures and tables at the end of the main manuscript**, after the main text and the references, and before the supplementary material. The main text still cites each one by number.
- **Insert a page break before the supplementary material header**, so the supplement starts on a new page.
- **Keep each caption with its figure or table.** Insert a page break before the first figure or table and between consecutive ones, so that each one starts on a page where it fits with its caption. Do not let a caption fall on a different page from its figure or table, or split across a page break, unless it cannot be avoided, as when a figure or table and its caption together are taller than a full page.

In Quarto, the `{{< pagebreak >}}` shortcode inserts a page break in PDF and Word output, and a `::: {#refs}` div places the references where you put the div instead of at the end of the document. Write the figures and tables after that div.

## 3.6 Check the rendered layout

Captions, page breaks, and figure placement are properties of the rendered document’s layout. Problems with them are easy to miss when reading the source, and a check of the text and numbers alone will not catch them. Before calling a rendered manuscript reviewed, page through the PDF or Word output and check its layout, not only its text and numbers:

- Does every figure and table have a numbered caption?
- Does each caption sit on the same page as its figure or table?
- For a journal submission, do the main-text figures and tables come after the references and before the supplement, and does the supplementary material start on a new page?

Back to top

## References

Ehrenberg, A. S. C. 1982. “Writing Technical Papers or Reports.” *The American Statistician* 36 (4): 326–29.

Government Analysis Function. 2022. *Data Visualisation: Tables*. Office for National Statistics. <https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-tables/>.

Government Statistical Service. 2018. *Effective Tables and Graphs in Official Statistics: Guidance for Producers*. Guidance Second edition, version 2.1. Office for National Statistics. <https://www.readkong.com/page/effective-tables-and-graphs-in-official-statistics-4977351>.

Mensh, Brett, and Konrad Kording. 2017. “Ten Simple Rules for Structuring Papers.” *PLOS Computational Biology* 13 (9): e1005619. <https://doi.org/10.1371/journal.pcbi.1005619>.

Remshard, Miriam, and Simon A. Queenborough. 2023. “Design of Tables for the Presentation and Communication of Data in Ecological and Evolutionary Biology.” *Ecology and Evolution* 13 (7): e10062. <https://doi.org/10.1002/ece3.10062>.

Wasserstein, Ronald L., and Nicole A. Lazar. 2016. “The ASA’s Statement on p-Values: Context, Process, and Purpose.” *The American Statistician* 70 (2): 129–33. <https://doi.org/10.1080/00031305.2016.1154108>.
