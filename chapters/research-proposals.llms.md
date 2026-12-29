# Writing a research proposal

Code

Published

Last modified: 2026-12-29 05:24:38 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A research proposal asks someone to approve or pay for work that you have not done yet. Its reader may sit on a funder’s review panel, a fellowship committee, or your thesis committee. That reader decides whether the question is worth answering and whether your plan would answer it.

Much of the advice in this chapter comes from four guides to grant writing ([Bourne and Chalupa 2006](#ref-bourne2006grants); [Yuan et al. 2016](#ref-yuan2016fellowship); [Botham et al. 2017](#ref-botham2017career); [Monte and Libby 2018](#ref-monte2018aims)). Their authors work mostly in biomedical research in the United States, so check their advice about format against the rules of your own funder or department. The examples are ours. They describe a made-up proposal to a hospital, but every number about the 1986 births in them comes from real data.

# 1 Write for the reviewer

## 1.1 Answer the call’s questions where a reviewer looks for them

A funder’s call says what the funder will pay for and how it will judge the applications. Read all of it before you write.

- **Check that your work fits the call.** If it does not, apply to a program that it fits ([Bourne and Chalupa 2006](#ref-bourne2006grants), rule 3).
- **List every requirement:** the sections, the page limits, the fonts, and the deadlines, including the earlier deadline that your own institution may set ([Yuan et al. 2016](#ref-yuan2016fellowship), rule 1). Some funders reject an application that breaks the format rules before anyone reviews the science ([Bourne and Chalupa 2006](#ref-bourne2006grants), rule 4).
- **Copy out the review criteria.** Answer each one in a direct sentence that uses the criterion’s own words, so that the reviewer does not have to search for the answer or infer it ([Botham et al. 2017](#ref-botham2017career), rule 2).
- **Ask for any criteria that are not published.** For a thesis proposal, ask your advisor for the department’s rules and for a recent proposal that the committee approved.

One study covered more than 123,700 applications to the National Institutes of Health (NIH) in the United States. All were for its R01 research project grants, from the fiscal years 2010 to 2013. The study compared the reviewers’ scores on five criteria with their overall score ([Eblen et al. 2016](#ref-eblen2016criterion)). The score for the research plan predicted the overall score best, and the score for the importance of the problem came second. The same order held for which applications were funded. The criteria change. For most research project grants due since 25 January 2025, reviewers score the importance of the research, and its rigor and feasibility ([National Institutes of Health 2023](#ref-nih2023framework)). NIH fellowships due since that date have their own three criteria, which are about the candidate, the training plan, and the support that the candidate will get ([National Institutes of Health 2024](#ref-nih2024fellowship)). So use the criteria in the current call, not the ones in an old application.

## 1.2 Write the one-page summary first

Many funders ask for a one-page summary of the proposal. NIH calls it the Specific Aims page. Write it before the rest of the proposal, even when nobody asks for it: a colleague can read one page quickly, and you find out whether the idea makes sense before you spend weeks on the details ([Yuan et al. 2016](#ref-yuan2016fellowship), rule 4).

Give the page four parts, in this order ([Monte and Libby 2018](#ref-monte2018aims)):

1.  **The problem:** what is known, and the gap in that knowledge that you will fill.
2.  **Your solution:** what you will do about the gap, why that is the right approach, and why you can carry it out.
3.  **The aims:** the two to four pieces of work that make up the solution.
4.  **What will change:** what people will know or be able to do when the work is finished, and what study would come next.

Open with the specific problem, not with the size of the whole field ([Monte and Libby 2018](#ref-monte2018aims)). A reader of the first sentence should be able to guess what you will study.

Some of the reviewers will work in other fields ([Bourne and Chalupa 2006](#ref-bourne2006grants), rule 6). So give the page to a scientist who does not know your topic, and ask them to tell you the problem, the solution, and what will change. If they cannot, revise the page before you write anything else.

> **NOTE:**
>
> **Example 1 (Opening a proposal about birth weight)**  
>
> Suppose a team asks a hospital to pay for a study of smoking and birth weight. The hospital’s earlier data are the [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html) in the R package MASS.
>
> > ❌ Low birth weight is a serious problem that affects many families. Many factors contribute to it, and more research is needed.
> >
> > ✅ In data on 189 births at this hospital in 1986, babies whose mothers smoked during pregnancy weighed 284 g less on average than other babies. With so few births, the difference is uncertain: its 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) runs from 79 g to 489 g. We will estimate the difference about twice as precisely, from recent births.
>
> After the ❌ version, the team could propose almost any study. The ✅ version says what is known, what is missing, and what the team will do.

# 2 State the aims

## 2.1 Name what each aim will produce

Write each aim so that a reader can tell when it is finished.

- **Start with a verb that has an end point,** such as “estimate”, “measure”, “compare”, “build”, or “prove”. Monte and Libby ([2018](#ref-monte2018aims)) list “explore” and “investigate” among the verbs to avoid. You can explore for a year and still have nothing to show.
- **Name what the aim will produce:** an estimate, a dataset, a program, or a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem).
- **Name what you will work with:** the people, the records, the material, or the class of problems.

For an aim that estimates something, name the [estimand](https://morrison-lab.github.io/sds/estimation.html#def-estimand), the quantity that you want to know, and then give the details in the [analysis plan](../chapters/writing-to-think.llms.md#analysis-plan). If the aim is causal, [say so](../chapters/manuscript-submission.llms.md#causal-claims).

Propose only what the time and the money allow. Inexperienced applicants often propose too much, and reviewers usually give such applications poor scores ([Bourne and Chalupa 2006](#ref-bourne2006grants), rule 5).

## 2.2 Let each aim succeed without the others

If one aim needs another aim to succeed, the two can fail together. Avoid such pairs ([Monte and Libby 2018](#ref-monte2018aims)). To find them, suppose that each aim fails in turn, and ask what the other aims could still produce. When an aim would be left with nothing to do, change the plan:

- **Give the dependent aim a second route,** such as an existing method that it can use if your new method does not work.
- **Turn the first aim into a comparison.** “Compare three methods” gives the next aim a method to use, whichever one is best. “Develop a new method” may not.
- **Leave the dependent aim for the next study,** and say at the end of the proposal that it comes next.

> **NOTE:**
>
> **Example 2 (Rewriting aims that depend on each other)**  
>
> The team from [Example 1](#exm-proposal-opening) drafts its aims.
>
> > ❌
> >
> > 1.  Explore the link between smoking and birth weight.
> > 2.  Develop a score that predicts low birth weight.
> > 3.  Test whether doctors who use the score give better care.
> >
> > ✅
> >
> > 1.  Estimate the difference in mean birth weight between babies whose mothers smoked during pregnancy and babies whose mothers did not, to within about 100 g, from the records of 772 recent births, 386 in each group.
> > 2.  Measure the percentage of patients who still smoke at their last prenatal visit, among those who smoke at their first one, from a questionnaire that we will give at both visits.
>
> The first ❌ aim has no end point. If the score in the second ❌ aim predicts poorly, the third ❌ aim has nothing to test. Each ✅ aim names a number that it will produce and the source of the data. The two ✅ aims use different data, so either one can succeed if the other fails. The first ✅ aim describes a difference. It does not claim that smoking causes the difference.

# 3 Show that the plan can work

## 3.1 Say what your earlier data imply for the plan

Show the reviewer the earlier data that bear on your plan, including any that count against it. Funders often call such data preliminary data. For each piece that you show, say what it implies for an aim ([Bourne and Chalupa 2006](#ref-bourne2006grants), rule 2). A graph with no such sentence leaves the reviewer to guess why it is there. Earlier data can show that:

- you can recruit the people, or get the records or the material;
- your method works when you use it;
- the outcome varies by a certain amount, which tells you how large the study has to be.

Say how precise your answer will be. Decide how narrow the [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) has to be to answer the question, and say why. Then compute the study size that would give that interval ([Rothman and Greenland 2018](#ref-rothman2018planning)). Give every number that goes into the computation, so that a reviewer can repeat it. If the call asks for a [power](https://morrison-lab.github.io/sds/mle-data-examples.html#def-power) calculation, give that too, and say why the difference that you chose to detect would matter.

Do not plan the study as if your earlier [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) were the truth. A small study gives a wide interval, and the true value may be far from the estimate.

> **NOTE:**
>
> **Example 3 (Planning a study size from earlier data)**  
>
> The team from [Example 1](#exm-proposal-opening) explains the number of births in its first aim.
>
> > ❌ Our preliminary data show a significant effect of smoking on birth weight (*P* = 0.007), which demonstrates the feasibility of our approach.
> >
> > ✅ In the 1986 data, the [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) of birth weight was 660 g for the 74 babies whose mothers smoked and 753 g for the 115 other babies. If birth weights vary as much now, 386 births in each group will give a 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) that reaches about 100 g on each side of the estimated difference. The interval from 1986 reaches 205 g on each side. The hospital has told us that it will offer extra prenatal visits to patients who smoke if their babies weigh at least 150 g less on average than other babies. The new interval is narrow enough to support either decision. If the new estimate is above 250 g, the whole interval will lie above 150 g. If the new estimate is below 50 g, the whole interval will lie below 150 g. An estimate between 50 g and 250 g would not settle the question.
>
> The [*P* value](https://morrison-lab.github.io/sds/inference.html#def-p-value) in the ❌ version does not tell the reviewer how many births the study needs or how precise its answer will be. The ✅ version uses the same data to answer both questions, says why the new interval is narrow enough, states its assumption, and gives the numbers that a reviewer needs to check it. A real proposal would also say how the 1986 births were chosen. If heavy or light babies were chosen on purpose, the 1986 standard deviations would not describe the new births.

## 3.2 Say what you would conclude from each possible answer

You do not know yet what the study will find. For each aim, write down the possible answers and what you would conclude from each one. If the aim estimates a difference or a percentage, the main cases are:

- the [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) holds only values that would lead to one decision, such as differences large enough to matter;
- the interval holds only values that would lead to another decision, such as differences too small to matter;
- the interval holds both kinds of value, so you cannot tell.

If a difference in either direction would matter, write down the cases for each direction. Say which estimates would lead to the third case, which does not settle the question. A [larger study](#preliminary-data) makes that case less likely, unless the true value is close to the limit between the two decisions.

If the aim builds something, such as a program, say what the reader would learn if your program is no better than the ones that people use now. If the aim proves something, say what the reader would learn if the [conjecture](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-conjecture) turns out to be false.

Choose aims for which every clear answer would teach the reader something ([Monte and Libby 2018](#ref-monte2018aims)).

Then name the problem that is most likely to stop each aim. Say how you would notice the problem, and what you would do instead. A reviewer may think of the same problem, and a funder’s reviewers usually cannot ask you about it.

# 4 Describe the same plan in every document

An application can have many parts: a summary, a research plan, a budget, a timeline, and letters of support. You will revise them at different times, so one part can end up contradicting another. Leave at least a week or two after the last draft to compare them ([Yuan et al. 2016](#ref-yuan2016fellowship), rule 8).

- **Compare the aims.** Each part that lists the aims gives them in the same order and the same words.
- **Compare the numbers.** The study size, the dates, and the staff are the same in the plan, the timeline, and the budget.
- **Trace each promise to the budget.** If the plan says that you will visit a collaborator’s laboratory, the budget pays for the trip ([Botham et al. 2017](#ref-botham2017career), rule 10).

The [Check that the document does not contradict itself](../chapters/organizing-a-document.llms.md#check-for-contradictions) section shows how to compare the parts.

Good proposals are often rejected. When you apply again, say at the start what you changed. Answer each criticism with facts, and do not argue that the earlier review was wrong ([Bourne and Chalupa 2006](#ref-bourne2006grants), rule 10). The [Answering reviewers](../chapters/answering-reviewers.llms.md) chapter shows how to lay out such answers.

Back to top

## References

Botham, Crystal M., Joshua A. Arribere, Sky W. Brubaker, and Kevin T. Beier. 2017. “Ten Simple Rules for Writing a Career Development Award Proposal.” *PLOS Computational Biology* 13 (12): e1005863. <https://doi.org/10.1371/journal.pcbi.1005863>.

Bourne, Philip E., and Leo M. Chalupa. 2006. “Ten Simple Rules for Getting Grants.” *PLOS Computational Biology* 2 (2): e12. <https://doi.org/10.1371/journal.pcbi.0020012>.

Eblen, Matthew K., Robin M. Wagner, Deepshikha RoyChowdhury, Katherine C. Patel, and Katrina Pearson. 2016. “How Criterion Scores Predict the Overall Impact Score and Funding Outcomes for National Institutes of Health Peer-Reviewed Applications.” *PLOS ONE* 11 (6): e0155060. <https://doi.org/10.1371/journal.pone.0155060>.

Monte, Andrew A., and Anne M. Libby. 2018. “Introduction to the Specific Aims Page of a Grant Proposal.” *Academic Emergency Medicine* 25 (9): 1042–47. <https://doi.org/10.1111/acem.13419>.

National Institutes of Health. 2023. *Simplified Review Framework for NIH Research Project Grant Applications*. Notice NOT-OD-24-010. <https://grants.nih.gov/grants/guide/notice-files/NOT-OD-24-010.html>.

National Institutes of Health. 2024. *Implementation of Revisions to the NIH and AHRQ Fellowship Application and Review Process*. Notice NOT-OD-24-107. <https://grants.nih.gov/grants/guide/notice-files/NOT-OD-24-107.html>.

Rothman, Kenneth J., and Sander Greenland. 2018. “Planning Study Size Based on Precision Rather Than Power.” *Epidemiology* 29 (5): 599–603. <https://doi.org/10.1097/EDE.0000000000000876>.

Yuan, Ke, Lei Cai, Siu Ping Ngok, Li Ma, and Crystal M. Botham. 2016. “Ten Simple Rules for Writing a Postdoctoral Fellowship.” *PLOS Computational Biology* 12 (7): e1004934. <https://doi.org/10.1371/journal.pcbi.1004934>.
