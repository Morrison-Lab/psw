# Writing a literature review

Code

Published

Last modified: 2026-12-31 01:38:58 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

> **NOTE:**
>
> **Definition 1 (Literature review)**  
>
> A **literature review** is an account of what published work says about a question, drawn from many sources ([Wiktionary contributors 2026a](#ref-wiktionary_literature_review)).

You may need to write one as:

- the background of a paper or a proposal;
- a chapter of a thesis;
- an article of its own.

Its readers want one answer from all the studies. A list of summaries, one for each study, does not give them that answer.

The examples in this chapter use one real body of work: trials that gave some people the BCG (bacille Calmette-Guérin) vaccine against tuberculosis and compared them with people who did not get it. A review from 1994 combined them ([Colditz et al. 1994](#ref-colditz1994bcg)). The numbers for 13 of its trials come from the `dat.bcg` data in the R package [`metadat`](https://cran.r-project.org/package=metadat) ([Viechtbauer et al. 2026](#ref-metadat2026)), which names each trial by its authors and year. The quoted sentences are ours.

# 1 Plan the review

## 1.1 Choose the kind of review that your question needs

Decide what the reader will use the review for, then choose the kind of review. Two common kinds are the systematic review and the narrative review.

> **NOTE:**
>
> **Definition 2 (Systematic review)**  
>
> A **systematic review** is a [literature review](#def-literature-review) that answers one clearly stated question and follows explicit methods to find and select the studies and to summarize their findings ([Page et al. 2021](#ref-page2021prisma), box 1; [Wikipedia contributors 2026b](#ref-wikipedia_systematic_review)).

> **NOTE:**
>
> **Definition 3 (Narrative review)**  
>
> A **narrative review** is a [literature review](#def-literature-review) whose authors choose the studies by their own judgment, without a systematic search ([Baethge et al. 2019](#ref-baethge2019sanra), Background; [Wikipedia contributors 2026a](#ref-wikipedia_narrative_review)).

> **NOTE:**
>
> **Example 1 (A question and a topic about depression)**  
>
> Baethge et al. ([2019](#ref-baethge2019sanra), Background) give an example for each kind:
>
> - A [systematic review](#def-systematic-review) suits a specific question, such as whether to change the drug of a patient whose antidepressant has not worked.
> - A [narrative review](#def-narrative-review) suits a wide topic, such as the general principles of diagnosing and treating depression.

For the background of a paper, choose a [narrative review](#def-narrative-review) in most cases. Choose a [systematic review](#def-systematic-review) when someone will act on the answer to one question, and when you have the time to look for every study.

Some systematic reviews also combine the numbers:

> **NOTE:**
>
> **Definition 4 (Meta-analysis)**  
>
> A **meta-analysis** is a statistical analysis that combines the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate)s from two or more studies ([Page et al. 2021](#ref-page2021prisma), box 1; [Wiktionary contributors 2026b](#ref-wiktionary_meta-analysis)).

The 1994 review of the BCG vaccine is a [systematic review](#def-systematic-review) that includes a [meta-analysis](#def-meta-analysis) ([Colditz et al. 1994](#ref-colditz1994bcg)).

Before you start, look for a review that already answers your question. If a good one exists, cite it, and review only the studies that it does not cover. If you write your own anyway, say what yours adds ([Pautasso 2013](#ref-pautasso2013review), rule 2).

Then follow a checklist made for your kind of review:

- **Systematic review:** the PRISMA checklist has 27 items to report ([Page et al. 2021](#ref-page2021prisma)).
- **Narrative review:** the SANRA scale for judging narrative reviews has six items ([Baethge et al. 2019](#ref-baethge2019sanra)). They cover:
  - why the review matters;
  - its aims;
  - the search;
  - the references;
  - the strength of the evidence;
  - the numbers that support each claim.

## 1.2 Say how you looked for studies

A reader who knows a study that you left out will ask whether you rejected it or never found it. Say how you looked, so that the reader can tell.

Start a record on the first day of the search, because you cannot rebuild it later. Write down:

- **where you looked:** each database, each reference list, and each person you asked;
- **what you looked for:** the exact search words, and any limits on date or language;
- **when you looked:** the date of the last search in each place;
- **what you kept:** the rule that decides which studies count;
- **how many you found:** the number of records, and the number left after each step.

How much of the record to publish depends on the kind of review:

- **[Systematic review](#def-systematic-review):** report all of it, as the PRISMA checklist asks ([Page et al. 2021](#ref-page2021prisma), items 5–8, 16). Put the full searches in a supplement if the journal limits the length.
- **[Narrative review](#def-narrative-review)** that is an article or a chapter: give a short paragraph with:
  - the databases;
  - the main search words;
  - the years;
  - how you chose among the studies.
- **Background of a paper:** leave the account out in most cases. Give one when a claim depends on it, such as the claim that [no earlier study](#state-the-gap) asked your question.

Search again just before you submit, and once more when you revise ([Pautasso 2013](#ref-pautasso2013review), rule 10). A study published in between can answer the question that you call open.

> **NOTE:**
>
> **Example 2 (Reading the account of a search)**  
>
> An abstract can answer most of these questions in a few lines. The one for the 1994 review of the BCG vaccine answers four of the five questions ([Colditz et al. 1994](#ref-colditz1994bcg)):
>
> - **Where:** the MEDLINE database, and lists of known studies from experts at organizations such as the World Health Organization.
> - **What for:** the index terms “BCG vaccine”, “tuberculosis”, and “human”.
> - **What it kept:** studies that followed vaccinated and unvaccinated groups over the same period and counted cases of tuberculosis or deaths from it.
> - **How many:** the authors reviewed 1,264 articles or abstracts, read 70 in depth, and included 14 prospective trials and 12 [case-control studies](https://morrison-lab.github.io/sds/categorical-tests.html#def-case-control-study).
>
> The abstract does not give the date of the last search, so a reader of the abstract cannot tell whether the review covers the newest studies of its time.

## 1.3 Enter every study in one table

Before you write any sentences about the studies, make a table with one row for each study. Fill in the same columns for every row, so that you ask every study the same questions. Useful columns are:

- the design, the place, and the years;
- who or what was studied, and how many;
- what was measured, and how;
- the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) that answers your question, with its [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval);
- any feature that might explain why the studies differ;
- the main weakness.

Take each entry from the study itself, not from another paper’s [summary of it](../chapters/supporting-claims.llms.md#check-summaries). Write “not reported” in a cell that the study does not fill. Enter your own earlier studies in the same way, and list their weaknesses too.

Then sort the rows by one column at a time, and look for a pattern. A pattern that you find gives you a paragraph to write. If the readers need the table to follow the review, publish it.

> **NOTE:**
>
> **Example 3 (Tabulating four trials of one vaccine)**  
>
> [Table 1](#tbl-bcg-trials) holds four of the seven trials in the data that assigned people to the vaccine at random. They are the two farthest from the equator and the two nearest to it.
>
> | Trial | Degrees from the equator | Cases, vaccinated | Cases, not vaccinated | Risk ratio (95% CI) |
> |:---|---:|---:|---:|---:|
> | Ferguson & Simes, 1949 | 55 | 6 of 306 | 29 of 303 | 0.20 (0.09 to 0.49) |
> | Hart & Sutherland, 1977 | 52 | 62 of 13,598 | 248 of 12,867 | 0.24 (0.18 to 0.31) |
> | Vandiviere et al., 1973 | 19 | 8 of 2,545 | 10 of 629 | 0.20 (0.08 to 0.50) |
> | Madras trial, 1980 | 13 | 505 of 88,391 | 499 of 88,391 | 1.01 (0.89 to 1.14) |
>
> Table 1: Cases of tuberculosis in four randomized trials of the BCG vaccine, from the farthest from the equator to the nearest. The [risk ratio](https://morrison-lab.github.io/sds/categorical-tests.html#def-risk-ratio) compares the [risk](https://morrison-lab.github.io/rme/chapters/binary-outcome-associations.html#def-risk-epi) among vaccinated people with the risk among the others. CI: [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval).
>
> The counts come from an R package, not from the trial reports, so a real review would check them against the reports.
>
> The first three trials agree closely, and the fourth does not. The table shows where the fourth trial differs: it was the nearest to the equator, and by far the largest. Either fact could start a paragraph of the review.

# 2 Write the review

## 2.1 Organize the review by question, not by study

Give each section of the review one question that the reader has, and use the studies as evidence for the answer. Do not give each study a paragraph of its own, in the order in which you read them. That order does not give the reader one answer from all of them.

To organize a review by question:

1.  List the questions that a reader needs answered.
2.  For each question, use your [table](#study-table) to find every study that bears on it. One study can appear under several questions.
3.  Begin each paragraph with [a sentence that states the answer](../chapters/organizing-a-document.llms.md#begin-a-paragraph-with-its-topic-sentence).
4.  Give the evidence for the answer, and cite the studies there.
5.  End with what is still in doubt.

To test a draft, read only the first sentence of each paragraph. If most of them have an author’s name as the subject, the draft is still a list of summaries.

Two cases call for another order:

- **The history is the question.** Use the order of the dates when the reader needs to know how an idea changed.
- **One study decides the answer.** Give it a paragraph of its own, and say why it counts for more than the others.

> **NOTE:**
>
> **Example 4 (Reviewing four trials in one paragraph)**  
>
> The passages describe the trials in [Table 1](#tbl-bcg-trials).
>
> > ❌ Ferguson and Simes (1949) compared 306 vaccinated people with 303 others and found a [risk ratio](https://morrison-lab.github.io/sds/categorical-tests.html#def-risk-ratio) of 0.20. Hart and Sutherland (1977) found a risk ratio of 0.24. Vandiviere et al. (1973) found a risk ratio of 0.20. The Madras trial (1980) found a risk ratio of 1.01.
> >
> > ✅ The BCG vaccine did not protect people equally well everywhere. In three of the four trials, the [risk](https://morrison-lab.github.io/rme/chapters/binary-outcome-associations.html#def-risk-epi) of tuberculosis was 76% to 80% lower among vaccinated people (Ferguson and Simes, 1949; Hart and Sutherland, 1977; Vandiviere et al., 1973). In the fourth, near Madras in India, it was 1% higher (95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), 11% lower to 14% higher). That trial had 505 cases among 88,391 vaccinated people and 499 among 88,391 others (Madras trial, 1980). The table gives the cases and the interval for the other three.
> >
> > The Madras trial was the nearest of the four to the equator. Distance from the equator cannot be the whole explanation, because the trial of Vandiviere et al. was only 6 degrees farther away and found one of the largest reductions.
>
> The ❌ version leaves the reader to notice that one trial disagrees with the others. The ✅ version opens with what the trials show together, cites them as evidence, and ends with what they do not explain.

## 2.2 Compare the studies’ estimates, not their significance

Do not count the studies with a “significant” effect against the ones without. A small study can estimate a large effect and still have a [*P* value](https://morrison-lab.github.io/sds/inference.html#def-p-value) above .05. The count records that study as evidence of no effect. The *Cochrane Handbook* calls this way of combining studies unacceptable ([McKenzie and Brennan 2024, sec. 12.2.2.1](#ref-mckenzie2024synthesizing)). For a single study, the [same mistake](../chapters/reporting-statistics.llms.md#significance) turns a wide interval into a finding of no effect.

You can say how many estimates point in each direction, because that count does not depend on significance. Give the size of the estimates beside it.

Compare what the studies estimated:

- **Put the estimates on one scale.** Convert them to the same measure and the same units if the studies report enough to do so.
- **Give the lowest and the highest estimate.** Say which estimates have the least uncertainty. A graph with one row for each study shows all of them at once.
- **Combine the estimates only when one number is meaningful.** The studies must have measured the same quantity in similar ways. Use a published [meta-analysis](#def-meta-analysis), or do your own.
- **Look for a reason when the estimates differ** by more than their intervals can explain. Compare the people, the methods, and the measurements in your [table](#study-table).
- **Call that reason a possible one.** Studies that differ in one way usually differ in others, so a comparison between studies seldom shows which difference matters.

When the studies reach opposite conclusions, [show each side](../chapters/citations-evidence.llms.md#weigh-conflicting-sources), and say which one you accept.

> **NOTE:**
>
> **Example 5 (Combining 13 trials in prose)**  
>
> The passages describe the 13 trials in [Figure 1](#fig-bcg-trials).
>
> [![A graph with one row for each of 13 trials, from 55 degrees from the equator at the top to 13 degrees at the bottom. In the top six rows, every point is far to the left of a dashed line at a risk ratio of 1. In the lower seven rows, only the point for Vandiviere et al., at 19 degrees, is as far to the left. The other six are closer to the line, and two of them are on its right.](literature-reviews_files/figure-html/bcg-trials-1.png)](literature-reviews_files/figure-html/bcg-trials-1.png "Figure 1: In 11 of the 13 trials of the BCG vaccine, the point is to the left of the dashed line, where vaccinated people had the lower risk of tuberculosis. Each point is the risk ratio that one trial estimated, and each bar is its 95% confidence interval. The bars are widest for the trials with the fewest cases.")
>
> Figure 1: In 11 of the 13 trials of the BCG vaccine, the point is to the left of the dashed line, where vaccinated people had the lower [risk](https://morrison-lab.github.io/rme/chapters/binary-outcome-associations.html#def-risk-epi) of tuberculosis. Each point is the [risk ratio](https://morrison-lab.github.io/sds/categorical-tests.html#def-risk-ratio) that one trial estimated, and each bar is its 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval). The bars are widest for the trials with the fewest cases.
>
> > ❌ Eight of the 13 trials found that the BCG vaccine prevents tuberculosis, and five found no effect, so the evidence is mixed.
> >
> > ✅ In 11 of the 13 trials, the estimated [risk](https://morrison-lab.github.io/rme/chapters/binary-outcome-associations.html#def-risk-epi) of tuberculosis was lower among vaccinated people. The estimates ran from 80% lower to 56% higher, and the highest one comes from a trial with only eight cases. The figure gives the interval for each trial. A [meta-analysis](#def-meta-analysis) of 14 trials estimated that the vaccine lowered the risk by 51% (95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), 30% to 66%) ([Colditz et al. 1994](#ref-colditz1994bcg)). Among people who did not get the vaccine, the risk ran from 0.1% to 25.6%, so the same relative reduction would prevent many more cases in some places than in others. The trials differed by more than chance would explain. The estimated reduction tended to be larger farther from the equator, but the trials farther from the equator also tended to be earlier, so the trials alone do not show whether distance or date matters.
>
> The ❌ version counts the trial of Aronson (1948) as one that found no effect. That trial had 4 cases among 123 vaccinated people and 11 among 139 others. Its [risk ratio](https://morrison-lab.github.io/sds/categorical-tests.html#def-risk-ratio) is 0.41, with a 95% interval from 0.13 to 1.26. The interval is wide because only 15 people in the trial got tuberculosis. The ❌ version counts the trial of Comstock et al. (1974) as a success, with a risk ratio of 0.71 among about 78,000 people. So the trial that estimated the larger benefit counts against the vaccine.

## 2.3 Say what the studies leave unanswered

A review that leads into new work ends with a gap: what the studies do not tell the reader. Name the gap exactly. “Little is known about this topic” does not say what to study next, and a reader who knows one good study will doubt the sentence.

Say which kind of gap it is:

- **Nobody has asked the question.** Claim only what your [search](#report-the-search) supports. Write “we found no study of …”, with where you searched and when, because a study that you did not find may still exist.
- **The studies covered other people, places, or conditions.** Name the ones that they left out, and say why the answer might differ there.
- **The estimate has too much uncertainty.** Give the interval, and say which decision it leaves open.
- **The studies disagree.** Name the difference between them that you suspect.

Then say why the answer matters. A gap alone is not a reason to fill it. Say who would act differently, or which later question depends on the answer. In a paper, the next sentence is [the aim](../chapters/manuscript-submission.llms.md#introduction), and the aim should fill the gap that you named, not a wider one.

> **NOTE:**
>
> **Example 6 (Naming what 13 trials leave open)**  
>
> Suppose that a team in 1994 wants to test the BCG vaccine in Nairobi, Kenya, which is about 1 degree from the equator.
>
> > ❌ Little is known about the BCG vaccine near the equator, and more research is needed.
> >
> > ✅ None of the 13 trials took place less than 13 degrees from the equator. The two trials at 13 degrees estimated a [risk](https://morrison-lab.github.io/rme/chapters/binary-outcome-associations.html#def-risk-epi) of tuberculosis that was 20% lower (95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), 48% lower to 25% higher) and 1% higher (95% interval, 11% lower to 14% higher) among vaccinated people. Trials at 40 degrees or more estimated reductions of 54% to 80%, but one trial at 19 degrees also estimated a reduction of 80%. So distance from the equator is only a possible reason for the differences, and the trials do not show how well the vaccine would work in Nairobi. The city’s clinics need to know before they choose between vaccinating more children and finding cases sooner.
>
> The ❌ version could introduce any study of the vaccine. The ✅ version says where the trials stop, why the answer might differ beyond that point, and who would use it.

Back to top

## References

Baethge, Christopher, Sandra Goldbeck-Wood, and Stephan Mertens. 2019. “SANRA—a Scale for the Quality Assessment of Narrative Review Articles.” *Research Integrity and Peer Review* 4: 5. <https://doi.org/10.1186/s41073-019-0064-8>.

Colditz, Graham A., Timothy F. Brewer, Catherine S. Berkey, et al. 1994. “Efficacy of BCG Vaccine in the Prevention of Tuberculosis: Meta-Analysis of the Published Literature.” *JAMA* 271 (9): 698–702. <https://doi.org/10.1001/jama.1994.03510330076038>.

McKenzie, Joanne E., and Sue E. Brennan. 2024. “Chapter 12: Synthesizing and Presenting Findings Using Other Methods.” In *Cochrane Handbook for Systematic Reviews of Interventions*, version 6.5, edited by Julian P. T. Higgins, James Thomas, Jacqueline Chandler, et al. Cochrane. <https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-12>.

Page, Matthew J., Joanne E. McKenzie, Patrick M. Bossuyt, et al. 2021. “The PRISMA 2020 Statement: An Updated Guideline for Reporting Systematic Reviews.” *BMJ* 372: n71. <https://doi.org/10.1136/bmj.n71>.

Pautasso, Marco. 2013. “Ten Simple Rules for Writing a Literature Review.” *PLOS Computational Biology* 9 (7): e1003149. <https://doi.org/10.1371/journal.pcbi.1003149>.

Viechtbauer, Wolfgang, Thomas White, Daniel Noble, Alistair Senior, and W. Kyle Hamilton. 2026. *metadat: Meta-Analysis Datasets*. <https://CRAN.R-project.org/package=metadat>.

Wikipedia contributors. 2026a. *Narrative Review (Redirects to “Literature Review”) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Narrative_review>.

Wikipedia contributors. 2026b. *Systematic Review — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Systematic_review>.

Wiktionary contributors. 2026a. *Literature Review — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/literature_review>.

Wiktionary contributors. 2026b. *Meta-Analysis — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/meta-analysis>.
