# Preparing a manuscript for submission

Code

Published

Last modified: 2026-12-28 08:08:17 (PST)

This chapter collects the conventions that journals expect of a research manuscript at submission. Apply them by default, without waiting for a reviewer to ask.

The target journal’s *Instructions for Authors* override everything here: word limits, abstract headings, reference style, where figures go, and file formats. Read them first. When no journal has been chosen yet, use the defaults below. They follow the [ICMJE Recommendations](https://www.icmje.org/recommendations/) and the *AMA Manual of Style*, which most clinical and health-services journals use.

# 1 Set up the manuscript

Settle the order of the parts, choose the [guideline for your study design](#reporting-guidelines), and then write the title page and the abstract.

## 1.1 Document order

Assemble the main document in this order:

1.  Title page.
2.  Structured abstract, then keywords and, if the journal uses them, Key Points. Put a [plain-language summary](#plain-language-summary) here too if the journal asks for one.
3.  Main text in IMRaD order: Introduction, Methods, Results, Discussion (with a limitations paragraph), and Conclusions. See [Paper organization](../chapters/paper-organization.llms.md).
4.  Back matter:
    - acknowledgments;
    - author contributions;
    - funding;
    - conflict of interest disclosures;
    - data and code availability; and
    - the ethics statement.
5.  References.
6.  Tables, numbered in citation order.
7.  Figures, numbered in citation order.
8.  The supplement, or a separate supplement file if the journal requires one.

Tables and figures go at the end of the main text, not inline. For page breaks and caption placement, follow the [Manuscript layout for journal submission](#sec-submission-layout) section. Some journals want figures uploaded as separate files, with the figure legends listed after the references. When that is the instruction, follow it, and keep the end-of-document copies only for review drafts.

## 1.2 Reporting guidelines

Find the guideline for the study design on the [EQUATOR Network](https://equator-network.org/) website, which catalogs reporting guidelines for health research ([Simera et al. 2010](#ref-simera2010catalogue)). Follow the guideline while writing, and submit the completed checklist if the journal asks for it. [Table 1](#tbl-reporting-guidelines) lists the common guidelines. Check the EQUATOR Network website for the current version of a guideline before citing it.

| Design | Guideline |
|----|----|
| Observational (cohort, case-control, cross-sectional) | STROBE |
| Observational, using routinely collected or EHR data | RECORD (extends STROBE) |
| Randomized trial | CONSORT |
| Trial protocol | SPIRIT |
| Systematic review or meta-analysis | PRISMA |
| Diagnostic accuracy | STARD |
| Prediction model, including machine learning | TRIPOD (TRIPOD+AI) |
| Quality improvement | SQUIRE |
| Economic evaluation | CHEERS |
| Qualitative research | SRQR or COREQ |
| Animal research | ARRIVE |
| Statistical reporting in general | SAMPL |

Table 1: Common reporting guidelines by study design

## 1.3 Title page

The title page carries:

- A specific, informative **title** that names the [population](../chapters/defining-terms.llms.md#def-population), the exposure or intervention, the outcome, and the design where they fit. State the paper’s [one contribution](../chapters/paper-organization.llms.md#one-contribution) in it. Avoid abbreviations, questions, and puns, and check the character limit.
- A **running head** (short title), if the journal asks for one.
- **Authors**: full names, degrees if required, affiliations, and ORCID iDs. The authors agree on the byline order among themselves.
- The **corresponding author**’s name, postal address, and email.
- **Word counts** for the abstract and the main text. The main-text count usually runs from the Introduction through the Discussion and excludes the abstract, references, tables, and figure legends.
- Counts of tables, figures, and references.
- A trial or protocol registration number, when one applies.

Authorship follows the four [ICMJE criteria](https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html):

- a substantial contribution to conception, design, data acquisition, or analysis;
- drafting the work or revising it critically;
- final approval of the version to be published; and
- agreement to be accountable for the work.

Contributors who do not meet all four go in the acknowledgments, with their permission. When the journal asks for contribution statements, use the [CRediT taxonomy](https://credit.niso.org/).

## 1.4 Abstract

### 1.4.1 Structured abstract

- Use a **structured** abstract with the journal’s headings. A generic set is Background, Objective, Methods, Results, and Conclusions. Clinical journals often split Methods into Design, Setting, and Participants; Exposures; and Main Outcomes and Measures.
- Most limits fall between 250 and 350 words.
- The Results give the sample size and the main effect estimates with their [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval)s, not only *P* values. Phrase each effect estimate as an estimate (“we estimated that …”), per [Statistics and numbers](#statistics-and-numbers). Report the primary outcome first.
- The Conclusions follow from the results and match the design. Use causal language only when the identification strategy supports it, and name that strategy.
- If a [limitation](#limitations) could change the main finding, state it in the abstract.
- [Check the abstract](../chapters/supporting-claims.llms.md#check-summaries) against the main text, and check it again after each correction to the text.
- Leave out citations, undefined abbreviations, and references to tables or figures.
- Give 3 to 6 keywords, preferably [MeSH](https://meshb.nlm.nih.gov/) [term](../chapters/defining-terms.llms.md#def-term)s.

### 1.4.2 Plain-language summary

Some journals and funders ask for a second summary beside the abstract:

> **NOTE:**
>
> **Definition 1 (Plain-language summary, lay summary)**  
>
> A **plain-language summary**, or **lay summary**, is a short account of a paper for readers from outside its field, such as patients, journalists, and policy makers ([Wikipedia contributors 2026](#ref-wikipedia_plain-language); [Wiktionary contributors 2026a](#ref-wiktionary_lay), [2026b](#ref-wiktionary_summary)).

Write it as a new text. An abstract with a few words swapped still has the abstract’s order, detail, and assumptions about the reader.

- **Follow the instructions for length**: Published guidelines set limits from 50 to 750 words ([Stoll et al. 2022](#ref-stoll2022plain)), so check what your journal or funder asks for.
- **Answer the reader’s questions in order**: Say what you wanted to know and why it matters, what you did, what you found, how sure you are, and what the finding does not show.
- **Make the same claim as the paper**: [Compare the summary with the paper](../chapters/supporting-claims.llms.md#check-summaries), as you would an abstract. Everyday words can drop a limit that the technical words carried: “is associated with” often turns into “raises”.
- **Give the main number, and say what it counts**: Leave the test statistics and the model’s name in the paper. The [Say what numbers and symbols mean](../chapters/inclusive-writing.llms.md#say-what-numbers-and-symbols-mean) section shows how to explain a number.
- **Ask someone from outside the field to read it**: Use the [paraphrase test](../chapters/inclusive-writing.llms.md#test-your-writing-with-a-reader), and rewrite each part that the reader explains differently from what you meant.

> **NOTE:**
>
> **Example 1 (Summarizing a comparison of two means)**  
>
> Suppose a paper compares ozone on warm and cooler days, using R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html) ([Chambers et al. 1983](#ref-chambers1983graphical)). Its abstract might say:
>
> > Among 116 days with an ozone measurement at Roosevelt Island, New York, we estimated that mean early-afternoon ozone was 39.8 parts per billion higher on days with a maximum temperature of at least 80 °F than on cooler days (95% CI, 30.0 to 49.7).
>
> Two [plain-language summaries](#def-plain-language-summary) of that finding:
>
> > ❌ Hot weather nearly triples smog, a new study proves.
> >
> > ✅ Breathing ozone, one of the gases in smog, can irritate the lungs. We wanted to know whether the air had more ozone on warm days. We compared early-afternoon measurements from one place in New York City on 116 days between May and September 1973. On days that reached 80 °F, the air had about 40 more parts of ozone in every billion parts of air than on cooler days. That number is an estimate: a difference anywhere from about 30 to 50 parts also fits our measurements. We did not test why the two kinds of days differ, so we cannot say that the heat itself raised the ozone.
>
> The ❌ version turns an association into a cause, says “proves” about one estimate, and names smog, although the paper measured only ozone. The ✅ version opens with why ozone matters, which the [Environmental Protection Agency explains](https://www.epa.gov/ground-level-ozone-pollution/health-effects-ozone-pollution).

Published advice about numbers disagrees. Some guidelines recommend natural frequencies, such as “3 in 100 people”, and some advice is to leave out every number ([Stoll et al. 2022](#ref-stoll2022plain)). In a randomized trial with 245 participants, Buljan et al. ([2020](#ref-buljan2020framing)) did not find a difference in understanding between summaries that used natural frequencies and summaries that used percentages. This guide keeps the main number, because a reader cannot judge the size of a finding without it.

In two studies, most summaries scored as hard to read:

- Lang et al. ([2025](#ref-lang2025jargon)) scored 1,241 summaries of research paid for by one funder in the United Kingdom. Only 2.8% reached the level that the score calls plain English.
- Gainey et al. ([2024](#ref-gainey2024plain)) scored 53 summaries from 20 health journals. On average they needed a reading level of about grade 16, and none met the grade 8 level recommended for a general audience.

A readability score counts features such as word length and sentence length. It cannot tell whether a reader understood the summary, so use it to find long sentences, not in place of a reader.

# 2 Main text

## 2.1 Introduction

Three short paragraphs are usually enough: what is known, the gap, and the objective or hypothesis. End with a sentence that states the aim. Do not preview the results. The abstract has already given them. Advice differs on this point: Mensh and Kording ([2017](#ref-mensh2017ten), rule 6) advise ending the introduction with a compact summary of the findings. If recent articles in your journal do the same, follow the journal.

## 2.2 Methods

Give enough detail that another analyst could reproduce the analysis:

- study design and setting, with the dates of each period;
- data sources and how records were linked;
- participants: eligibility, exclusions with counts, and a flow diagram when the exclusions are not trivial;
- the exposure or intervention, including its timing;
- primary and secondary outcomes, with units and how each was measured;
- covariates, and why they were included;
- the statistical analysis:
  - the estimand;
  - the model, its assumptions, and how they were checked;
  - [how you handled missing data](#missing-data);
  - clustering or other correlation;
  - multiple comparisons;
  - sensitivity analyses; and
  - software, with versions;
- ethics approval or exemption, and consent or its waiver; and
- the reporting guideline that the paper follows.

## 2.3 Results

### 2.3.1 Put the results in order

- Open with the analytic sample and its characteristics (Table 1).
- Report the primary outcome, then the secondary outcomes, in the same order that the Methods introduced them.
- Put each sensitivity analysis right after the main analysis whose assumptions or methods it varies. Give the main finding of the sensitivity analysis, and say whether that finding changes the paper’s answer. When you analyzed several outcomes separately, [finish each outcome](../chapters/paper-organization.llms.md#how-to-organize-by-outcome), sensitivity analyses included, before you start the next one. Put the full output of each sensitivity analysis in the [supplement](#supplement).
- Report the numbers and save interpretation for the Discussion.
- Give the key estimates in the text and point to the table for the rest. Do not restate every cell.
- Cite every table and figure in the text, in numerical order, at its first relevant mention.
- Report the [missing data](#missing-data), and whether they change the answer.

### 2.3.2 Report a regression model for its purpose

Say what the model is for, because the purpose decides which numbers belong in the paper ([Carlin and Moreno-Betancur 2025](#ref-carlin2025uses)):

- **To describe:** report the difference between groups, with its [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), and justify each variable that you adjusted for.
- **To predict:** report how well the model predicts new data. Give the whole model too, with the [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term) and all the [coefficients](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter), so that other people can use it.
- **To estimate a causal effect:** report the estimate with its confidence interval, name the variables that you chose to handle [confounding](https://morrison-lab.github.io/rme/chapters/causal-inference.html#def-confounding-obs), and state the assumptions behind that choice.

When the model compares groups on one variable of interest, give the reader these details with the estimate:

- the outcome, with its units;
- the two values being compared, such as smokers and nonsmokers, or the size of the increase, such as 10 pounds;
- the other variables in the model, and how each was coded;
- the reference group of each [categorical variable](https://morrison-lab.github.io/sds/data.html#def-categorical-var) that the table shows;
- the number of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) that the model used.

A review of 95 health papers published in *PLOS ONE* in 2019 that used [linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) found that 58% reported a measure of uncertainty, such as an interval or a standard error ([Jones et al. 2025](#ref-jones2025regression)).

Do not interpret the coefficients of the other variables as findings. You chose those variables for the comparison of interest, not for comparisons of their own. Westreich and Greenland ([2013](#ref-westreich2013table2)) call this mistake the “Table 2 [fallacy](../chapters/supporting-claims.llms.md#def-fallacy)”, after the table where such coefficients usually appear. Two causes are common:

- **The coefficient answers a different question:** it compares people who have the same values of every other variable in the model, so it leaves out any part of an effect that passes through those variables.
- **A confounder may be missing:** the variables that handle confounding for one comparison may not handle it for another.

Reporting advice differs on whether to show those coefficients at all. Westreich and Greenland ([2013](#ref-westreich2013table2)) suggest a main table that has only the estimates for the variable of interest, with a footnote that lists the other variables. The [SAMPL guidelines](https://www.equator-network.org/reporting-guidelines/sampl/) ask for the coefficient of every variable. Do both:

- keep the main table to the variable of interest;
- put the full model in the [supplement](#supplement), and say there that the other coefficients are not estimates of effects.

If a second variable matters to your question, choose the adjustment variables for it separately. If the model has an [interaction](https://morrison-lab.github.io/rme/chapters/Intro-to-GLMs.html#def-interaction), report the comparison at stated values of the other variable.

> **NOTE:**
>
> **Example 2 (Reporting a model of birth weight)**  
>
> Suppose a study describes the difference in birth weight between mothers who smoked during pregnancy and mothers who did not. It fits a [linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) to the [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html) in the R package MASS.
>
> > ❌ Smoking lowered birth weight by 402 g, and each extra pound of the mother’s weight raised it by 4 g.
> >
> > ✅ We estimated that babies of mothers who smoked during pregnancy weighed 402 g less on average (95% CI, 186 to 617) than babies of mothers who did not, among mothers of the same age, race, and weight before pregnancy. We adjusted for these three variables because our question compares mothers who are alike in them. This difference describes the two groups, and we do not claim that smoking caused it. *Table note:* Linear regression of birth weight in grams on 189 births, with straight lines for age in years and for weight in pounds at the last menstrual period, and with three race categories. eTable 2 gives the full model. Its other coefficients are not estimates of effects.
>
> The ❌ version states both estimates as facts, with causal verbs and no interval. It also gives the coefficient of the mother’s weight as a second finding, although the study chose that variable for the comparison by smoking. Without the adjustment, the estimated difference is 284 g, not 402 g, which is one more reason to name the variables that you adjusted for.

## 2.4 Discussion

### 2.4.1 Order of the Discussion

A standard Discussion runs through:

1.  the principal findings, in one paragraph, without repeating the numbers;
2.  comparison with prior work, with citations;
3.  interpretation and possible mechanisms, labeled as interpretation;
4.  [limitations](#limitations), each with its likely direction and size and what was done about it, covering whichever of these apply:
    - confounding;
    - selection;
    - measurement;
    - generalizability; and
    - power, when the interval includes effects that would matter in practice; and
5.  implications for practice, policy, or research.

### 2.4.2 Limitations

A limitation is useful to a reader when it says how the finding could be wrong. A list of possible problems does not tell the reader how. For each limitation, give:

- **The problem in this study**: Say what happened here, not what can happen in studies of this kind.
- **The finding that it affects**: Name the estimate or the claim.
- **The likely direction and size of the error**: The STROBE guidelines for observational studies ask for [both the direction and the magnitude of any potential bias](https://med.uth.edu/internalmedicine/strobe-guidelines/) (item 19). If you do not know the direction, say so.
- **What you did about it**: Report the check, or say that you could not check.

Then change the paper’s Conclusions to fit. Stating a limitation and then concluding as if it did not exist helps nobody. In a review of 300 biomedical articles published in 2007 ([ter Riet et al. 2013](#ref-terriet2013limitations)), 219 stated at least one limitation, and 183 of those (84%) did not make their conclusions more cautious. The other 81 did not mention any limitation.

Put the most serious limitation first. If it could change the main finding, put it in the abstract too. Leave out a limitation that every study shares, such as sampling error, which the interval already shows.

> **NOTE:**
>
> **Example 3 (Reporting a limitation of self-reported heights)**  
>
> Suppose a paper estimates the mean height of male statistics students at the University of Adelaide from the [`survey` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/survey.html) in the R package MASS. The students answered a questionnaire. The 106 men who gave a height averaged 178.8 cm (95% CI, 177.2 to 180.4).
>
> > ❌ This study has several limitations. The data were self-reported, the sample was small, and some values were missing.
> >
> > ✅ The students reported their own heights, and we did not measure them. A national survey in 2017–18 did both. In it, Australians aged 18 to 24 overstated their height by 1.0% on average, and men of all ages overstated theirs by a median of 1.3% ([Australian Bureau of Statistics 2018](#ref-abs2018selfreported)). If our students did the same, our mean of 178.8 cm is about 2 cm too high, which is more than the distance from the mean to either end of its [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval). Another 12 men gave no height. Their writing hands spanned 18.4 cm on average, against 19.9 cm for the men who gave a height, and taller men tended to have wider hands. So the 12 were probably shorter than the rest, and leaving them out also makes our mean too high. Estimating their heights from their hands lowers the mean by only 0.3 cm.
> >
> > *In the Conclusions:* The mean height that the men reported was 178.8 cm, and their mean measured height is probably about 2 cm lower.
>
> The ❌ version could appear in almost any paper. The ✅ version tells the reader which way the estimate is off and by about how much, uses the data that the authors have on the men who gave no height, and changes the Conclusions to match.

## 2.5 Conclusions

Write two to four sentences that the data support, with no new results.

## 2.6 Report the missing data

By default, R’s `lm()` drops each record that lacks a value the model needs, so an analysis can lose records without the author noticing. A review found 103 papers in the *Lancet* and the *New England Journal of Medicine* from 2008 to 2013 that filled in missing values by [multiple imputation](https://en.wikipedia.org/wiki/Imputation_(statistics)#Multiple_imputation). Of those papers, 34 gave no information on how much was missing ([Hayati Rezvan et al. 2015](#ref-rezvan2015rise)).

Report the missing values so that readers can judge how much they matter ([Sterne et al. 2009](#ref-sterne2009multiple); [Lee et al. 2021](#ref-lee2021framework)). In the Methods, give:

- **What you did.** Name the method, such as dropping the incomplete records or multiple imputation, and say whether you chose it before you saw the data.
- **What you assumed.** Say whether you assume that, among records that match on every value you observed, the chance that a value is missing depends on the value itself. The data cannot answer that question, so give your reason.

In the Results, give:

- **How many.** Count the missing values of each variable, and the records that each analysis used.
- **Why.** Give the reasons that you know, such as a broken instrument or a skipped visit.
- **Which records.** Say how the records with missing values differ from the complete ones.
- **Whether it matters.** Repeat the analysis with another method or another assumption, and report both answers.

If the two answers differ, explain why in the Discussion, and say there which one you trust more.

> **NOTE:**
>
> **Example 4 (Reporting missing ozone readings)**  
>
> R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html) ([Chambers et al. 1983](#ref-chambers1983graphical)) have one row for each of the 153 days from May to September 1973, with the ozone level and the highest temperature in New York. Two reports describe how ozone rises with temperature.
>
> > ❌ We [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) a [linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) of ozone on temperature. We estimated that ozone was 2.4 parts per billion higher for each additional degree Fahrenheit.
> >
> > ✅ We fitted a linear regression of ozone on temperature. Ozone was missing on 37 of the 153 days, and temperature on none. The data do not say why. After we saw these counts, we chose to drop the 37 days, so the regression used 116. This method assumes that, among days with the same temperature, the chance of a missing reading does not depend on the ozone level. The readings suggest that the chance also depends on the month: 21 of the 37 missing readings are from June, and the June days that have readings had less ozone than May days at the same temperature. We therefore repeated the regression with the month as a second predictor. The second regression needs the assumption only among days with the same temperature in the same month. We estimated that ozone was 2.4 parts per billion higher for each additional degree Fahrenheit without the month (95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), 2.0 to 2.9) and 2.7 higher with it (2.1 to 3.3).
> >
> > *In the Discussion:* The estimate without the month is lower because May was the coolest month but had the most ozone for its temperature, which flattened the line. We trust the estimate with the month more, because its assumption is more plausible.
>
> A reader of the ❌ version may assume that every day counted.

## 2.7 State a causal aim as causal

An association between an exposure and an outcome says that the outcome differs between exposed and unexposed people. A [causal effect](https://morrison-lab.github.io/rme/chapters/causal-inference.html#def-ate) says how the outcome would change if the same people were exposed or not. If the study asks about a causal effect, say so, even when the study did not randomize anyone:

- **Title and Introduction.** Name the causal effect that the study aims to estimate.
- **Methods.** Say which association estimates that effect. Then say how the analysis handles [confounding](https://morrison-lab.github.io/rme/chapters/causal-inference.html#def-confounding-obs), and state its other assumptions.
- **Results.** Report the association as an estimate. When the study did not randomize, use a causal verb only in a sentence that names the assumptions, as the [Statistics and numbers](#statistics-and-numbers) section shows.
- **Discussion.** Argue for and against reading the association as the causal effect.

Hernán ([2018](#ref-hernan2018cword)) recommends causal words in the same sections, except that the Results should never say “causal effect”.

If the question is only descriptive or predictive, say that instead, and do not end with advice to change the exposure. Such advice assumes that the exposure causes the outcome.

> **NOTE:**
>
> **Example 5 (Stating a causal aim)**  
>
> The [`nlschools` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/nlschools.html) in the R package MASS record the language test scores of 2287 Dutch pupils, aged about 11, and whether each pupil’s class also held pupils from the grade below. Both reports below use the same regression model.
>
> > ❌ We studied the association between multi-grade classes and language scores. Multi-grade classes were associated with lower scores, so schools should teach each grade separately.
> >
> > ✅ We aimed to estimate the effect of a multi-grade class on a pupil’s language score. We compared pupils with the same verbal IQ and family socioeconomic status, and allowed for differences between classes. We assumed that the class type affects neither of those two measures, that the class type and the score share no other cause, and that the regression model is correct. We estimated that the mean score was 2.0 points lower in multi-grade classes (95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), 0.8 to 3.2). The comparison removes the part of the difference that comes from verbal IQ and family status. However, small schools may combine grades more often, and the data do not record school size. If small schools differ in other ways that affect scores, the estimate is biased, and we cannot say in which direction.
>
> The ❌ report gives causal advice, but it never states a causal aim or an assumption that a reader could question.

Published advice about these words disagrees:

- **Keep causal words for experiments.** In 2017, a manuscript editor at the JAMA Network [told authors](https://amastyleinsider.com/2017/09/19/use-cause-effect-language-jama-network-journals/) to replace all cause-and-effect wording in observational studies, for example with “association”. In 2026, the reporting requirements that JAMA sent to one group of authors still kept causal language for randomized trials ([Gelman 2026](#ref-gelman2026jama)).
- **Judge the design and its assumptions.** A JAMA editor’s note from 2026 says that a difference-in-differences study can support a causal conclusion when its main assumption holds ([Dahabreh and Lewis 2026](#ref-dahabreh2026causal)).
- **State the causal aim.** Hernán ([2018](#ref-hernan2018cword)) argues that avoiding the word “causal” makes the question of a study ambiguous.

The cautious words do not remove the causal message. Haber et al. ([2022](#ref-haber2022causal)) rated how strongly the wording of 1170 articles implied causation. None of the articles reported a randomized trial.

- More than half of the raters (26 of 47) judged that “associate” itself carries some causal meaning.
- Of the 400 articles that recommended an action, 44.5% worded the recommendation with a stronger causal claim than the sentence that linked the exposure to the outcome.

This guide sides with stating the aim, because a reader can question an assumption only after the paper states it. The journal’s instructions still come first, and they can change, so read the current ones. If the journal reserves “effect” for trials, ask the question in other words, such as “Do pupils learn less language in a multi-grade class than they would in a single-grade class?”, and still state the assumptions.

# 3 Prepare the parts outside the main text

Tables, figures, and the supplement hold the detail that the main text cites.

## 3.1 Tables

- Number every table in citation order (Table 1, Table 2, and so on), and give every table a caption.
- Put the caption above the table. It says what, who, where, and when, in one phrase.
- Make each table self-contained, so that a reader can understand it without the text.
- Put units in the column headers, and use the same units and decimal places down a column.
- Use horizontal rules only: above the header, below the header, and at the bottom. Avoid vertical rules, shading, and color unless the journal allows them.
- Below the table, define every abbreviation it uses, even ones already defined in the text. Mark notes with superscript letters (a, b, c) in order of appearance, and name the test or model behind each estimate or *P* value.
- Give denominators, as in “45 (12.3%)”, or put the group size in the column header.
- In a randomized trial, Table 1 has no *P* values for baseline differences. For observational comparisons, standardized mean differences are more informative than *P* values.
- Make the table fit the page width. Split a wide table or move it to the supplement.
- Keep the table’s footnotes with the table.

## 3.2 Figures

- Number every figure in citation order, and give every figure a caption.
- Put the legend below the figure: a title phrase, then sentences that explain panels, symbols, error bars (“Error bars indicate 95% CIs”), and abbreviations.
- Label axes with units, and use the same fonts across figures.
- Size each figure for the page. The plot should fill the available width, meaning the text width or the journal’s stated figure width, with no large blank margins or empty space inside the image. All of its text should meet the journal’s stated minimum size, and in any case be about 8 points or larger at the printed size. Set the figure’s width and height to that width and an aspect ratio that fits the content, rather than exporting at a default size and letting the document shrink it. In a Quarto document, set these with the chunk options `fig-width` and `fig-height`. Wide diagrams such as Sankey plots often fail the size rule: the plot ends up tiny in a field of white space. For a ggplot in R, the [ggview](https://github.com/idmn/ggview) package previews the plot at its exact final width and height (`canvas()`) and saves it at that size (`save_ggplot()`), so you can fix the layout before rendering the document. The preview needs the RStudio IDE; in another editor, save the plot with `save_ggplot()` and open the saved file instead. Remove `canvas()` from any plot that the document prints. A printed plot that still carries it goes to the IDE’s viewer pane instead of the document, so the render either stops with an error or leaves the figure out. A plot saved with `save_ggplot()` can keep its `canvas()`, since that is where the saved size comes from. Check each figure on the rendered page. Figure text far smaller than the caption beneath it is almost certainly below 8 points.
- Use colorblind-safe palettes. Pair color with shape or line type, so that color is never the only way to tell groups apart.
- Show the data where possible. Points with intervals usually say more than bars of means. With either one, include zero on the axis of a variable such as a weight or a count (the [Match sizes on the page to the numbers](../chapters/figures-and-tables.llms.md#sec-misleading-scales) section gives the reason).
- Save plots in a vector format (PDF, EPS, or SVG). Save raster images at 300 dpi or more, or 600 to 1200 dpi for line art.
- Label the panels of a multi-panel figure A, B, C, and refer to them in the legend.
- Add alt text when the journal supports it.

## 3.3 Supplement

- Prepare the supplement as a separate document, or as a clearly separated part after a page break. Give it its own title page with the paper’s title and authors, and a table of contents.
- Number its items in the journal’s scheme: “eTable 1”, “eFigure 1”, and “eMethods” in JAMA style, or “Table S1” and “Figure S1” elsewhere. The numbering and caption rules for the main text apply here too.
- Cite each supplement item from the main text, in order.
- Put these in the supplement:
  - extended methods;
  - full model output;
  - the full output of the sensitivity analyses that the [Results](#put-the-results-in-order) summarize;
  - additional tables;
  - code and software versions;
  - data-processing details; and
  - pipeline or audit notes, such as data-quality checks, step-by-step exclusions, and reconciliation with earlier reports.
- Hold the supplement to the same standard as the main text.

# 4 Statistics and numbers

## 4.1 Format each number

- Give each estimate with its 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), in one consistent format, such as “0.82 (95% CI, 0.71 to 0.95)”. Use “to” rather than a dash when a bound is negative.

- Describe an estimate as an estimate, in the abstract too. Write “Under the stated difference-in-differences assumptions, we estimated that the intervention reduced time in notes by 1.26 minutes (95% CI, 0.68 to 1.84)”, not “Under the stated difference-in-differences assumptions, the intervention reduced time in notes by 1.26 minutes”. A point estimate stated as a bare fact seems to be a known value rather than an estimate from the data.

- Report exact *P* values to 2 or 3 decimal places (“*P* = .03”), and “*P* \< .001” below that. AMA style uses a capital italic *P* and no leading zero. Never write “*P* = 0.000” or “NS”.

- Lead with estimates and intervals, not significance. Avoid “trend toward significance” and “marginally significant”. Use “significant” only in its statistical sense.

- When an interval is wide, say that the estimate **had more uncertainty**, rather than calling it “less precise” or “imprecise”. An interval that crosses the null is compatible with both benefit and harm, so say that too, rather than reporting “no effect”.

- Summarize roughly symmetric data with the mean (SD), skewed data with the median (IQR), and categorical data with counts and percentages.

- When you summarize data with a mean, describe how much the data vary with the [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd), not with the standard error of the mean, and write “mean (SD)”, not “mean ± SD” ([Lang and Altman 2015](#ref-lang2015sampl)). The standard error of the mean is the estimated standard deviation of the [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) over repeated samples. It says how precisely the sample estimates the mean, and it shrinks as the sample grows. A reader who sees “±” cannot tell which of the two follows it. For the lengths of tooth-growth cells (odontoblasts) in 60 guinea pigs, from R’s [`ToothGrowth` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ToothGrowth.html):

  > ❌ The mean cell length was 18.8 ± 1.0.
  >
  > ✅ The mean (SD) cell length was 18.8 (7.6).

  The ❌ version gives the standard error without saying so, and makes the lengths seem far less varied than they are.

- Report no more decimal places than the data support. Give percentages to one decimal place, or whole numbers when n \< 100, and ratios to two decimal places. Use the same precision for the same quantity everywhere, and give a point estimate and both bounds of its interval the same number of decimal places: “1.26 (95% CI, 0.68 to 1.84)”, not “1.26 (95% CI, 0.675 to 1.84)”.

- Spell out a number that begins a sentence, or rewrite the sentence. Use digits for measurements and statistics.

- Follow the journal’s conventions for units and thousands separators, with a space between a number and its unit (“5 mg”).

- Report how you did the analysis as well as its numbers ([Lang and Altman 2015](#ref-lang2015sampl)):

  - which analyses you planned before you saw the data, and which are exploratory;
  - how you treated outliers;
  - whether each test was one-sided or two-sided, with the reason for a one-sided test;
  - when you can state it, the smallest effect that would matter in practice (in a clinical study, the smallest clinically important difference).

- Name the estimand and the estimator for every effect, for example “the average treatment effect on the treated, estimated with the Callaway and Sant’Anna difference-in-differences estimator”.

- Make the numbers in the abstract, text, tables, and figures agree. Generate every number that comes from the analysis with code, such as an inline R expression in Quarto, rather than typing it into the prose. A typed number goes stale when the data or the analysis changes, and nothing warns you that it no longer matches the tables.

## 4.2 Do not sort results by significance

Report the estimate, its interval, and its [*P* value](https://morrison-lab.github.io/sds/inference.html#def-p-value) if you computed one, and do not divide your findings into significant ones and nonsignificant ones. A *P* value of .04 and a *P* value of .06 give nearly the same evidence, so they should not lead to opposite sentences. A *P* value above .05 does not show that the effect is zero.

> **NOTE:**
>
> **Example 6 (Reporting an estimate with a P value above .05)**  
>
> The [Physicians’ Health Study](https://phs.bwh.harvard.edu/phs1.htm) randomly assigned 22,071 male physicians in the United States to aspirin or placebo. Its report gives a [relative risk](https://morrison-lab.github.io/sds/categorical-tests.html#def-risk-ratio) of ulcer of 1.22, with a 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) from 0.98 to 1.53 and a *P* value of .08, from 169 cases of ulcer among 11,037 men given aspirin and 138 among 11,034 given placebo ([Steering Committee of the Physicians’ Health Study Research Group 1989](#ref-steering1989final)).
>
> > ❌ Aspirin did not increase the risk of ulcer (*P* = .08).
> >
> > ✅ We estimated that the risk of ulcer was 22% higher with aspirin than with placebo (169 of 11,037 men and 138 of 11,034, or 1.5% and 1.3%; relative risk, 1.22; 95% CI, 0.98 to 1.53; *P* = .08). The interval runs from a 2% lower risk to a 53% higher risk.
>
> The ❌ version reads a *P* value above .05 as proof of no effect, and hides an estimate that a patient would want to know.

Statisticians on both sides of a long debate report *P* values, but disagree about comparing them with a threshold and calling the result “significant”:

- **Stop using it**: the editors of a special issue of *The American Statistician* ask authors to drop “statistically significant” and its variants, such as asterisks in a table, and to report each *P* value as a number ([Wasserstein et al. 2019, 2](#ref-wasserstein2019moving)).
- **Keep the tests**: a task force of the American Statistical Association concludes that *P* values and significance tests make the conclusions of a study more rigorous when they are properly applied and interpreted. It adds that a threshold can help when someone must act on the finding, if the threshold is chosen from the goals of the study and the consequences of a wrong decision ([Benjamini et al. 2021](#ref-benjamini2021asa)).

Both ask for the uncertainty of each estimate, which this guide requires. This guide follows the editors in not sorting findings by a threshold, and leaves the word itself to you and your journal. If you do use “significant”, choose the threshold before you see the data, and report it. If you chose it afterward, say so.

## 4.3 Give absolute effects beside relative ones

For an outcome that either happens or does not, report how often it happened in each group as well as the ratio between the groups. The CONSORT guideline for randomized trials asks for both ([Hopewell et al. 2025](#ref-hopewell2025consort), item 26). A ratio hides how common the outcome is: a [relative risk](https://morrison-lab.github.io/sds/categorical-tests.html#def-risk-ratio) of 0.5 describes a fall from 2 in 10 to 1 in 10, and also a fall from 2 in 10,000 to 1 in 10,000.

> **NOTE:**
>
> **Example 7 (Reporting the rate of heart attack in each group)**  
>
> In the Physicians’ Health Study, the rate of heart attack was 254.8 per 100,000 men per year with aspirin and 439.7 with placebo ([Steering Committee of the Physicians’ Health Study Research Group 1989](#ref-steering1989final)).
>
> > ❌ We estimated that aspirin lowered the risk of heart attack by 44% (relative risk, 0.56; 95% CI, 0.45 to 0.70).
> >
> > ✅ We estimated that aspirin lowered the risk of heart attack by 44% (relative risk, 0.56; 95% CI, 0.45 to 0.70), from 439.7 to 254.8 heart attacks per 100,000 men per year.
>
> The ✅ version shows that the difference is about 185 heart attacks per 100,000 men per year, or fewer than 2 per 1,000 men per year.
>
> The two rates have a ratio of 0.58, not 0.56, so the published relative risk is not the plain ratio of these rates. When your own numbers differ this way, say why, such as an adjustment for age.

When a percentage changes, say whether the change is in percentage points or in percent. A rise from 4% to 6% is a rise of 2 percentage points, and it is also a rise of 50%.

## 4.4 Describe a confidence interval without misreading it

Do not write a sentence that claims more than a [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) shows. Greenland et al. ([2016](#ref-greenland2016statistical)) number the common misreadings. Four of them, with their numbers, are:

- **“The true value has a 95% probability of lying in this interval”** (misreading 19). The 95% describes the method: over many valid studies, 95% of the intervals would contain the true value. For a probability statement about the [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) itself, report a [credible interval](https://morrison-lab.github.io/sds/bayesian-inference.html#def-credible-interval), which needs a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior).
- **“The data rule out every value outside the interval”** (misreading 20). The interval depends on the assumptions of the model and on the choice of 95%.
- **“The two intervals overlap, so the difference is not significant”** (misreading 21). Two intervals can overlap even though the interval for the difference excludes zero. Estimate the difference and report its own interval. An interval for the difference that includes zero does not show that the groups are the same either (see the [Do not sort results by significance](#significance) section).
- **“This interval excludes the null value and that one includes it, so this one is more precise”** (misreading 23). The width of an interval shows how much uncertainty the estimate has. Whether the interval includes the null value does not.

> **NOTE:**
>
> **Example 8 (Comparing two groups whose intervals overlap)**  
>
> The [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html) in the R package MASS record 189 births at one hospital. The mean birth weight was 3056 g for the 115 mothers who did not smoke during pregnancy (95% CI, 2917 to 3195) and 2772 g for the 74 mothers who did (95% CI, 2619 to 2925).
>
> > ❌ The [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval)s overlap, so birth weight did not differ by smoking.
> >
> > ✅ Mean birth weight was 284 g lower for the mothers who smoked than for the mothers who did not (95% CI, 79 to 489; Welch’s *t* interval).
>
> The two intervals share the values from 2917 to 2925 g, but the interval for the difference excludes zero. The difference compares the two groups as observed, so it does not by itself show that smoking caused the lower weight.

## 4.5 Report a Bayesian analysis in full

A [Bayesian](https://morrison-lab.github.io/sds/bayesian-inference.html#def-bayesian-paradigm) analysis needs choices that a [frequentist](https://morrison-lab.github.io/sds/bayesian-inference.html#def-frequentist-paradigm) analysis does not, such as a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior), so report them along with the usual details. The main items in the Bayesian Analysis Reporting Guidelines ([Kruschke 2021](#ref-kruschke2021bayesian)) are:

- **Model.** Give the outcome, the predictors, and the [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik), and say what each [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) means.
- **Choice of prior.** Give a prior for every parameter, with the reason for it, and a [prior predictive check](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior-predictive-check).
- **Computation.** Name the software and its version. For [Markov chain Monte Carlo](https://morrison-lab.github.io/sds/mcmc.html#def-mcmc), give the evidence that the chains converged, meaning that they agree on where the parameter lies, and the effective sample size for each parameter, which is the number of independent draws that would be as precise.
- **Posterior.** Check that the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) can reproduce the data with a [posterior predictive check](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior-predictive-check). Then summarize the [posterior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) of each parameter of interest with a central value and a [credible interval](https://morrison-lab.github.io/sds/bayesian-inference.html#def-credible-interval). Say which central value and which kind of interval you used, such as a median with an equal-tailed interval, and what probability the interval holds.
- **Decisions.** If you decide whether an effect is present, give the rule, its threshold, and the reason for the threshold. If you compare models, give the posterior probability of each model or the Bayes factor, which says how many times as probable the data are under one model as under the other.
- **Sensitivity.** Show how the estimates, and any decisions, change under other reasonable priors.
- **Code and data.** Share both, with simulated data if you cannot share the real data.

Call the interval a credible interval, not a [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval). A credible interval gives a probability for the parameter, given the model and the prior, and a confidence interval describes how a method performs over repeated samples.

## 4.6 Give the number beside a word such as “likely”

Readers turn the same word into very different numbers. In a survey of 881 Dutch speakers, 90% of the readings of the Dutch word for “probable” fell between 41% and 86%, and statisticians varied about as much as everyone else ([Willems et al. 2020](#ref-willems2020variability)).

- State the number, and keep the word only beside the number. A study in 24 countries tested the probability words of the Intergovernmental Panel on Climate Change (IPCC). Readers took them to mean probabilities closer to 50% than the authors intended, and printing a range of numbers beside each word narrowed the gap ([Budescu et al. 2014](#ref-budescu2014interpretation)).
- Say what the number counts. A forecast of “a 30% chance of rain tomorrow” means rain on 30% of the days with such a forecast. People in four European cities preferred to read it as rain for 30% of the time ([Gigerenzer et al. 2005](#ref-gigerenzer2005rain)).
- If you are unsure of the number, give a range. Across a set of experiments, a range lowered readers’ trust in a number less than words such as “it could be somewhat higher or lower” did ([van der Bles et al. 2020](#ref-vanderbles2020effects)).
- If a report needs the same words many times, give each word one fixed range, and print the range each time you use the word. In the IPCC’s scale, “likely” means 66% to 100% ([Mastrandrea et al. 2010](#ref-mastrandrea2010guidance)), so write “likely (66% to 100%)”.
- Do not write that a hypothesis is “unlikely” because its [*P* value](https://morrison-lab.github.io/sds/inference.html#def-p-value) is small. A *P* value [is not the probability that the hypothesis is true](https://morrison-lab.github.io/sds/inference.html#rem-p-value-not-posterior).

> **NOTE:**
>
> **Example 9 (Replacing “unlikely” with a count)**  
>
> The [`Titanic` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/Titanic.html) in R count who survived when the ship sank.
>
> > ❌ Third-class passengers were unlikely to survive.
> >
> > ✅ Of the 706 third-class passengers, 178 (25.2%) survived.
>
> In the survey of Dutch speakers, the average reading of the word for “unlikely” was 16%, so a reader of the ❌ version may guess too low.

# 5 Check the wording

Read the whole manuscript once for its words, from its abbreviations to its verb tenses.

## 5.1 Abbreviations

- Define each abbreviation at its first use in the abstract, again at its first use in the main text, and use it consistently after that.
- Define abbreviations again in each table footnote and figure legend.
- Abbreviate only [term](../chapters/defining-terms.llms.md#def-term)s that appear several times, and never in the title.
- Standard terms such as CI, SD, and IQR need no definition in most journals. Check the journal’s list.

## 5.2 Prose

- Follow the rest of this guide: plain words, short sentences, and the [active voice](../chapters/defining-terms.llms.md#def-active-voice).
- Use the past tense for what was done and found (Methods and Results) and the present tense for established knowledge and for what the findings mean.
- Match causal language to the design. Write “was associated with” for associations, and use causal verbs only when the design and its stated assumptions justify them (see the [State a causal aim as causal](#causal-claims) section).
- Avoid stock phrases and [AI tells](../chapters/avoid-cliches.llms.md#def-ai-tell), such as “novel”, “groundbreaking”, “delve”, “crucial”, and “not just X but Y” constructions. See [Avoiding clichés](../chapters/avoid-cliches.llms.md).
- Keep pipeline, audit, and process notes out of the main text. These belong in the supplement or nowhere:
  - scripts and file names;
  - variable names;
  - merge requests and code versions;
  - reviewer conversations;
  - references to earlier drafts; and
  - to-do notes.
- Use one [term](../chapters/defining-terms.llms.md#def-term) per concept throughout the paper.
- Define every group, period, and outcome before you use it.

# 6 References

## 6.1 Reference list

- Use the journal’s reference style. AMA and Vancouver, numbered in order of first citation, are the usual defaults.
- Generate the reference list from a `.bib` file with a CSL style, rather than formatting it by hand.
- A citation inside a table or figure is numbered at the point where that table or figure is first cited.
- Cite primary sources. Check that every reference exists and supports the sentence it is attached to, and check for retractions. See [Citations and evidence](../chapters/citations-evidence.llms.md).
- Include DOIs when the style allows them.

## 6.2 Software

Another version of the same software can give a different answer. For example, R 3.6.0 [changed how `sample()` draws at random](https://developer.r-project.org/blosxom.cgi/R-3-6-branch/NEWS/2019/04/19), so the same code and seed can pick different records in an older version. Yet many papers leave the version out. A study took one mention of software from each of 210 papers on coronaviruses, and 46% of the mentions gave a version ([Du et al. 2022](#ref-du2022software)).

For each program or package that produced a number, table, or figure in the paper:

- give its name and version in the Methods, and say what you used it for; and
- cite it in the reference list, as you would cite a paper.

Give the authors, the name, the version, the year, and the DOI of that version. If the version has no DOI, give the web address of the software and its version number, or the commit if it has no version number.

In R, `citation("nlme")` prints the references that the authors of the nlme package ask for, and `packageVersion("nlme")` prints the installed version. Call `citation()` with no package name for the reference to R itself.

You need not cite every package that the code loads. List the rest, with versions, in the supplement or in a lock file that you share with the code, such as the `renv.lock` file that the R package [renv](https://rstudio.github.io/renv/) writes.

The authors of a package may ask you to cite a paper or a book about it. That reference alone may not say which version you used: `citation("MASS")` prints a book from 2002. Smith et al. ([2016](#ref-smith2016software)) advise citing the software itself as well as the paper that its authors ask for. If the journal limits the number of references, cite what the authors ask for, and give the version in the Methods.

> **NOTE:**
>
> **Example 10 (Citing the software behind an estimate)**  
>
> > ❌ We [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) the model in R.
> >
> > ✅ We fitted the model with the `lme()` function of the nlme package, version 3.1-164 ([Pinheiro et al. 2023](#ref-pinheiro2023nlme); [Pinheiro and Bates 2000](#ref-pinheiro2000mixed)), in R 4.3.3 ([R Core Team 2024](#ref-rcoreteam2024)).
>
> A reader of the ❌ version cannot tell which of R’s many packages fitted the model. The ✅ version cites both references that the authors of nlme ask for: the package and a book about it.

## 6.3 Datasets

When a claim rests on a dataset, cite the dataset beside the claim ([Data Citation Synthesis Group 2014](#ref-force112014data)). Give:

- who made it;
- its title;
- its year;
- its version, or the date you downloaded it if it has none;
- the repository that holds it; and
- its [DOI](https://en.wikipedia.org/wiki/Digital_object_identifier) or another permanent identifier.

If you collected the data yourself, deposit them in a repository that assigns a DOI, if the participants’ consent and the law allow it. Cite the deposit in the same way.

A web page can link the name of the dataset instead, as the [Link the words, not a trailing citation](../chapters/citations-evidence.llms.md#link-the-words) section says. A manuscript needs the entry in the reference list, because a printed page has no links.

A copy of a dataset often comes with a package or a website. Name the copy that you used, and also cite the work that first published the data.

> **NOTE:**
>
> **Example 11 (Citing data that come with a package)**  
>
> > ❌ We used the `penguins` data in R.
> >
> > ✅ We used the `penguins` data in the R package palmerpenguins, version 0.1.0 ([Horst et al. 2020](#ref-horst2020palmerpenguins)). The data were first published by Gorman et al. ([2014](#ref-gorman2014penguins)).
>
> The [help page of `penguins`](https://allisonhorst.github.io/palmerpenguins/reference/penguins.html) names the paper that first published the data.

# 7 Finish the submission

Add the [statements that most journals ask for](#required-statements), set the layout, and check every part.

## 7.1 Required statements

Most journals require each of these, either in the text or in the submission forms:

- funding sources and the funder’s role;
- conflict of interest disclosures, usually on the [ICMJE disclosure form](https://www.icmje.org/disclosure-of-interest/);
- ethics approval and consent;
- data availability and code availability;
- trial or protocol registration;
- use of AI tools in writing or analysis, if the journal’s policy asks; and
- prior presentation or preprints.

## 7.2 Manuscript layout for journal submission

Many journals ask for figures and tables to follow the main text of a submitted manuscript rather than appear inline. Unless the journal’s instructions say otherwise, lay out a submission manuscript as follows:

- **Put all main-text figures and tables at the end of the main manuscript**, after the main text and the references, and before the supplementary material. The main text still cites each one by number.
- **Insert a page break before the supplementary material header**, so the supplement starts on a new page.
- **Keep each caption with its figure or table.** Insert a page break before the first figure or table and between consecutive ones, so that each one starts on a page where it fits with its caption. Do not let a caption fall on a different page from its figure or table, or split across a page break, unless it cannot be avoided, as when a figure or table and its caption together are taller than a full page.

In Quarto, the `{{< pagebreak >}}` shortcode inserts a page break in PDF and Word output, and a `::: {#refs}` div places the references where you put the div instead of at the end of the document. Write the figures and tables after that div.

## 7.3 Rendering and layout in Quarto

- Render from source every time, and never edit the output file by hand.
- Place page breaks and captions as described in the [Manuscript layout for journal submission](#sec-submission-layout) section.
- Put table captions above (`tbl-cap-location: top`) and figure captions below (`fig-cap-location: bottom`).
- Use double spacing, line numbers, and page numbers if the journal asks for them.
- Check that every cross-reference resolves.

## 7.4 Check the rendered layout

Captions, page breaks, and figure placement are properties of the rendered document’s layout. Problems with them are easy to miss when reading the source, and a check of the text and numbers alone will not catch them. Before calling a rendered manuscript reviewed, page through the PDF or Word output and check its layout, not only its text and numbers:

- Does every figure and table have a numbered caption?
- Does each caption sit on the same page as its figure or table?
- For a journal submission, do the main-text figures and tables come after the references and before the supplement, and does the supplementary material start on a new page?

## 7.5 Submission checklist

A document that renders without errors is not ready to submit. The first item is a hard gate: no one should call a manuscript ready, or merge a change to it, until someone has looked at every page of the current render. Before calling a manuscript ready:

1.  Export the render to PDF and look at every page, in both the main text and the supplement.
2.  Every table and figure has a number and a caption, and the text cites each one in order.
3.  No caption is on a different page from its table or figure, or split across a page break, no table runs off the page, no figure is cropped or blurry, and every figure fills the available width without large blank margins, with its smallest text about 8 points or larger.
4.  The tables and figures come after the references, and a page break comes before the supplement.
5.  The output has no broken cross-references (`??`, `@fig-`, `Table ?`), raw Markdown, code output, warnings, or stray “NA” cells.
6.  The numbers in the abstract match the Results, tables, and figures.
7.  Every abbreviation is defined at first use in the abstract, the text, and each table and figure.
8.  Every estimate has a 95% CI, or a [credible interval](#bayesian-analysis) in a Bayesian analysis, is phrased as an estimate, and shares its decimal places with its interval, and *P* values and decimals follow [Statistics and numbers](#statistics-and-numbers).
9.  The [missing data](#missing-data) are counted, with the method that handled them and its assumption, and each [limitation](#limitations) says how the finding could be wrong.
10. A [causal aim](#causal-claims) is stated with its assumptions, and the [full model](#regression-models) behind each regression estimate is in the paper or its supplement.
11. The main text has no pipeline or audit notes, file names, or to-do notes.
12. The reporting-guideline checklist is complete, with page numbers.
13. Every reference resolves, appears in order, and supports its sentence. The reference list includes the [software](#cite-software) and [datasets](#cite-datasets).
14. The title page is complete: authors, affiliations, corresponding author, and word counts.
15. The required statements are present.
16. The word, table, figure, and reference counts are within the journal’s limits.
17. The prose has been checked for [AI tells](../chapters/avoid-cliches.llms.md#def-ai-tell), and the claims and numbers have been fact-checked.
18. The cover letter is drafted. It states the question, the main finding, why this journal, that the work is not under consideration elsewhere, and any suggested or excluded reviewers.

The [Answering reviewers](../chapters/answering-reviewers.llms.md) chapter covers the response that you write when the reviews arrive.

Back to top

## References

Australian Bureau of Statistics. 2018. *Self-Reported Height and Weight*. <https://www.abs.gov.au/articles/self-reported-height-and-weight>.

Benjamini, Yoav, Richard D. De Veaux, Bradley Efron, et al. 2021. “The ASA President’s Task Force Statement on Statistical Significance and Replicability.” *The Annals of Applied Statistics* 15 (3): 1084–85. <https://doi.org/10.1214/21-AOAS1501>.

Budescu, David V., Han-Hui Por, Stephen B. Broomell, and Michael Smithson. 2014. “The Interpretation of IPCC Probabilistic Statements Around the World.” *Nature Climate Change* 4 (6): 508–12. <https://doi.org/10.1038/nclimate2194>.

Buljan, Ivan, Ružica Tokalić, Marija Roguljić, et al. 2020. “Framing the Numerical Findings of Cochrane Plain Language Summaries: Two Randomized Controlled Trials.” *BMC Medical Research Methodology* 20: 101. <https://doi.org/10.1186/s12874-020-00990-4>.

Carlin, John B., and Margarita Moreno-Betancur. 2025. “On the Uses and Abuses of Regression Models: A Call for Reform of Statistical Practice and Teaching.” *Statistics in Medicine* 44 (13-14): e10244. <https://doi.org/10.1002/sim.10244>.

Chambers, John M., William S. Cleveland, Beat Kleiner, and Paul A. Tukey. 1983. *Graphical Methods for Data Analysis*. Wadsworth & Brooks/Cole.

Dahabreh, Issa J., and Roger J. Lewis. 2026. “Causal Language for Studies Using Difference-in-Differences Analyses.” *JAMA* 336 (6): 462–63. <https://doi.org/10.1001/jama.2026.12553>.

Data Citation Synthesis Group. 2014. *Joint Declaration of Data Citation Principles*. Edited by M. Martone. FORCE11. <https://doi.org/10.25490/a97f-egyk>.

Du, Caifan, Johanna Cohoon, Patrice Lopez, and James Howison. 2022. “Understanding Progress in Software Citation: A Study of Software Citation in the CORD-19 Corpus.” *PeerJ Computer Science* 8: e1022. <https://doi.org/10.7717/peerj-cs.1022>.

Gainey, Karen, Jenna Smith, Kirsten McCaffery, Sharon Clifford, and Danielle Muscat. 2024. “Are Plain Language Summaries Published in Health Journals Written According to Instructions and Health Literacy Principles? A Systematic Environmental Scan.” *BMJ Open* 14 (11): e086464. <https://doi.org/10.1136/bmjopen-2024-086464>.

Gelman, Andrew. 2026. *JAMA Rules of Engagement*. Statistical Modeling, Causal Inference, and Social Science (blog). <https://statmodeling.stat.columbia.edu/2026/10/12/jama-rules-of-engagement/>.

Gigerenzer, Gerd, Ralph Hertwig, Eva van den Broek, Barbara Fasolo, and Konstantinos V. Katsikopoulos. 2005. “‘A 30% Chance of Rain Tomorrow’: How Does the Public Understand Probabilistic Weather Forecasts?” *Risk Analysis* 25 (3): 623–29. <https://doi.org/10.1111/j.1539-6924.2005.00608.x>.

Gorman, Kristen B., Tony D. Williams, and William R. Fraser. 2014. “Ecological Sexual Dimorphism and Environmental Variability Within a Community of Antarctic Penguins (Genus Pygoscelis).” *PLoS ONE* 9 (3): e90081. <https://doi.org/10.1371/journal.pone.0090081>.

Greenland, Sander, Stephen J. Senn, Kenneth J. Rothman, et al. 2016. “Statistical Tests, P Values, Confidence Intervals, and Power: A Guide to Misinterpretations.” *European Journal of Epidemiology* 31 (4): 337–50. <https://doi.org/10.1007/s10654-016-0149-3>.

Haber, Noah A., Sarah E. Wieten, Julia M. Rohrer, et al. 2022. “Causal and Associational Language in Observational Health Research: A Systematic Evaluation.” *American Journal of Epidemiology* 191 (12): 2084–97. <https://doi.org/10.1093/aje/kwac137>.

Hayati Rezvan, Panteha, Katherine J. Lee, and Julie A. Simpson. 2015. “The Rise of Multiple Imputation: A Review of the Reporting and Implementation of the Method in Medical Research.” *BMC Medical Research Methodology* 15: 30. <https://doi.org/10.1186/s12874-015-0022-1>.

Hernán, Miguel A. 2018. “The C-Word: Scientific Euphemisms Do Not Improve Causal Inference from Observational Data.” *American Journal of Public Health* 108 (5): 616–19. <https://doi.org/10.2105/AJPH.2018.304337>.

Hopewell, Sally, An-Wen Chan, Gary S. Collins, et al. 2025. “CONSORT 2025 Statement: Updated Guideline for Reporting Randomised Trials.” *PLOS Medicine* 22 (4): e1004587. <https://doi.org/10.1371/journal.pmed.1004587>.

Horst, Allison Marie, Alison Presmanes Hill, and Kristen B. Gorman. 2020. *palmerpenguins: Palmer Archipelago (Antarctica) Penguin Data*. <https://doi.org/10.5281/zenodo.3960218>.

Jones, Lee, Adrian Barnett, and Dimitrios Vagenas. 2025. “Linear Regression Reporting Practices for Health Researchers, a Cross-Sectional Meta-Research Study.” *PLOS ONE* 20 (3): e0305150. <https://doi.org/10.1371/journal.pone.0305150>.

Kruschke, John K. 2021. “Bayesian Analysis Reporting Guidelines.” *Nature Human Behaviour* 5 (10): 1282–91. <https://doi.org/10.1038/s41562-021-01177-7>.

Lang, Iain A., Angela King, Kate Boddy, et al. 2025. “Jargon and Readability in Plain Language Summaries of Health Research: Cross-Sectional Observational Study.” *Journal of Medical Internet Research* 27: e50862. <https://doi.org/10.2196/50862>.

Lang, Thomas A., and Douglas G. Altman. 2015. “Basic Statistical Reporting for Articles Published in Biomedical Journals: The ‘Statistical Analyses and Methods in the Published Literature’ or the SAMPL Guidelines.” *International Journal of Nursing Studies* 52 (1): 5–9. <https://www.equator-network.org/reporting-guidelines/sampl/>.

Lee, Katherine J., Kate M. Tilling, Rosie P. Cornish, et al. 2021. “Framework for the Treatment and Reporting of Missing Data in Observational Studies: The Treatment And Reporting of Missing data in Observational Studies Framework.” *Journal of Clinical Epidemiology* 134: 79–88. <https://doi.org/10.1016/j.jclinepi.2021.01.008>.

Mastrandrea, Michael D., Christopher B. Field, Thomas F. Stocker, et al. 2010. *Guidance Note for Lead Authors of the IPCC Fifth Assessment Report on Consistent Treatment of Uncertainties*. Intergovernmental Panel on Climate Change. <https://www.ipcc.ch/site/assets/uploads/2017/08/AR5_Uncertainty_Guidance_Note.pdf>.

Mensh, Brett, and Konrad Kording. 2017. “Ten Simple Rules for Structuring Papers.” *PLOS Computational Biology* 13 (9): e1005619. <https://doi.org/10.1371/journal.pcbi.1005619>.

Pinheiro, José C., and Douglas M. Bates. 2000. *Mixed-Effects Models in S and S-PLUS*. Springer. <https://doi.org/10.1007/b98882>.

Pinheiro, José, Douglas Bates, and R Core Team. 2023. *nlme: Linear and Nonlinear Mixed Effects Models*. <https://CRAN.R-project.org/package=nlme>.

R Core Team. 2024. *R: A Language and Environment for Statistical Computing*. R Foundation for Statistical Computing. <https://www.R-project.org/>.

Simera, Iveta, David Moher, John Hoey, Kenneth F. Schulz, and Douglas G. Altman. 2010. “A Catalogue of Reporting Guidelines for Health Research.” *European Journal of Clinical Investigation* 40 (1): 35–53. <https://doi.org/10.1111/j.1365-2362.2009.02234.x>.

Smith, Arfon M., Daniel S. Katz, Kyle E. Niemeyer, and FORCE11 Software Citation Working Group. 2016. “Software Citation Principles.” *PeerJ Computer Science* 2: e86. <https://doi.org/10.7717/peerj-cs.86>.

Steering Committee of the Physicians’ Health Study Research Group. 1989. “Final Report on the Aspirin Component of the Ongoing Physicians’ Health Study.” *New England Journal of Medicine* 321 (3): 129–35. <https://doi.org/10.1056/NEJM198907203210301>.

Sterne, Jonathan A. C., Ian R. White, John B. Carlin, et al. 2009. “Multiple Imputation for Missing Data in Epidemiological and Clinical Research: Potential and Pitfalls.” *BMJ* 338: b2393. <https://doi.org/10.1136/bmj.b2393>.

Stoll, Marlene, Martin Kerwer, Klaus Lieb, and Anita Chasiotis. 2022. “Plain Language Summaries: A Systematic Review of Theory, Guidelines and Empirical Research.” *PLOS ONE* 17 (6): e0268789. <https://doi.org/10.1371/journal.pone.0268789>.

ter Riet, Gerben, Paula Chesley, Alan G. Gross, et al. 2013. “All That Glitters Isn’t Gold: A Survey on Acknowledgment of Limitations in Biomedical Studies.” *PLoS ONE* 8 (11): e73623. <https://doi.org/10.1371/journal.pone.0073623>.

van der Bles, Anne Marthe, Sander van der Linden, Alexandra L. J. Freeman, and David J. Spiegelhalter. 2020. “The Effects of Communicating Uncertainty on Public Trust in Facts and Numbers.” *Proceedings of the National Academy of Sciences* 117 (14): 7672–83. <https://doi.org/10.1073/pnas.1913678117>.

Wasserstein, Ronald L., Allen L. Schirm, and Nicole A. Lazar. 2019. “Moving to a World Beyond ‘p \< 0.05’.” *The American Statistician* 73 (sup1): 1–19. <https://doi.org/10.1080/00031305.2019.1583913>.

Westreich, Daniel, and Sander Greenland. 2013. “The Table 2 Fallacy: Presenting and Interpreting Confounder and Modifier Coefficients.” *American Journal of Epidemiology* 177 (4): 292–98. <https://doi.org/10.1093/aje/kws412>.

Wikipedia contributors. 2026. *Plain Language — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Plain-language>.

Wiktionary contributors. 2026a. *Lay — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/lay>.

Wiktionary contributors. 2026b. *Summary — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/summary>.

Willems, Sanne, Casper Albers, and Ionica Smeets. 2020. “Variability in the Interpretation of Probability Phrases Used in Dutch News Articles: A Risk for Miscommunication.” *JCOM: Journal of Science Communication* 19 (2): A03. <https://doi.org/10.22323/2.19020203>.
