# Paper organization

Code

Published

Last modified: 2026-12-31 00:48:44 (PST)

> **NOTE:**
>
> Two AI tools drafted this chapter. GitHub Copilot drafted these parts:
>
> - the first paragraph of the introduction
> - the “Put the sections in the usual order” section
> - most of “Organizing the Results section”
>
> Claude, an AI model made by Anthropic, drafted the rest. It also revised some of the text by Copilot. The author reviews each change to the chapter before it is published.

Effective organization helps readers navigate your scientific paper and understand your findings. The structure of your paper should guide readers logically from your research question through your methods to your results and conclusions.

This chapter gives the rules for the sections of a paper. The [Organizing a document](../chapters/organizing-a-document.llms.md) chapter gives rules for any document, including a paper: how to write headings, keep a road map up to date, put the text in order, check it for contradictions, and place links to media. The [Figures and tables](../chapters/figures-and-tables.llms.md) chapter gives the rules for figures, tables, and their captions.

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

Back to top

## References

Ehrenberg, A. S. C. 1982. “Writing Technical Papers or Reports.” *The American Statistician* 36 (4): 326–29.

Mensh, Brett, and Konrad Kording. 2017. “Ten Simple Rules for Structuring Papers.” *PLOS Computational Biology* 13 (9): e1005619. <https://doi.org/10.1371/journal.pcbi.1005619>.

Wasserstein, Ronald L., and Nicole A. Lazar. 2016. “The ASA’s Statement on p-Values: Context, Process, and Purpose.” *The American Statistician* 70 (2): 129–33. <https://doi.org/10.1080/00031305.2016.1154108>.
