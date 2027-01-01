# Writing for the public

Code

Published

Last modified: 2027-01-01 09:56:46 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Research reaches the public through many kinds of text, such as a page on a lab’s website, a post, or a leaflet. Research also reaches the public through journalists, who often start from one kind of text:

> **NOTE:**
>
> **Definition 1 (Press release, news release)**  
>
> A **press release**, or **news release**, is a message that an organization sends to journalists so that they can report the news in it ([Wiktionary contributors 2026](#ref-wiktionary_press_release); [Wikipedia contributors 2026](#ref-wikipedia_press_release)).

A page that a lab writes for visitors to its own website is not a [press release](#def-press-release), because the lab does not send it to journalists.

Two facts make any text for the public different from a paper:

- Most of its readers will never open the paper, so it has to state the limits of the study itself.
- Other people shorten and reword it, so an overstatement can spread.

The [Plain-language summary](../chapters/manuscript-submission.llms.md#plain-language-summary) section says how to retell one paper in everyday words, and the [Writing for every reader](../chapters/inclusive-writing.llms.md) chapter covers words and sentences. Follow both here too, except that a text other than a plain-language summary [opens with the finding](#open-with-the-finding), not with the question. The rules below come on top of those two sets.

Most of the examples use the Physicians’ Health Study, which randomly assigned 22,071 male doctors in the United States to aspirin or a placebo, a pill with no drug in it, and followed them for about five years ([Steering Committee of the Physicians’ Health Study Research Group 1989](#ref-steering1989final)). The quoted sentences are ours. Those about aspirin say what the authors could have said in 1989, the year of the final report, except that their links point to pages of today. They are not medical advice. In 2022, a task force on prevention in the United States recommended that people aged 60 or older not start taking aspirin to prevent a first heart attack or stroke ([US Preventive Services Task Force 2022](#ref-uspstf2022aspirin)).

# 1 Say what the study found

## 1.1 Open with the finding

A reader of a paper expects the background first. A reader of a web page or a news story may stop after any sentence. So give the facts in this order:

1.  what you found;
2.  who or what you studied, and how;
3.  what the finding does not show;
4.  why you asked the question.

[Press release](#def-press-release)s and news stories already follow this pattern: nearly all of them state their main claim first ([Sumner et al. 2014](#ref-sumner2014exaggeration)).

A [plain-language summary](../chapters/manuscript-submission.llms.md#def-plain-language-summary) is an exception. Its readers have already chosen the paper, so open it with the question.

Make the first sentence state the finding itself. “We have published a study of aspirin” tells the reader only that a study exists.

> **NOTE:**
>
> **Example 1 (Opening a news item about a trial)**  
>
> > ❌ Heart disease is a serious problem in the United States. Scientists have been interested in aspirin for many years. Now the final report of a large study of aspirin has been published.
> >
> > ✅ Taking an aspirin every other day lowered the number of heart attacks among male doctors. Of every 1,000 men who took aspirin, about 13 had a heart attack within five years, compared with about 22 of every 1,000 who took a placebo, a pill with no drug in it. These counts are estimates: the data fit well with anything from about 7 to about 12 fewer heart attacks in every 1,000 men given aspirin. About 15 of every 1,000 men given aspirin had an ulcer within five years, compared with about 13 of every 1,000 given a placebo. The study followed 22,071 doctors in the United States, and chance decided which of them got aspirin. The study did not show whether aspirin prevents deaths from heart disease and stroke. The researchers tested aspirin because it slows blood clotting, and a clot in an artery of the heart can cause a heart attack.
>
> A reader who stops after the first sentence of the ❌ version learns nothing about the study. A reader who stops after the first sentence of the ✅ version knows the finding and whom it is about. The ✅ version is only the opening of the news item: the rest gives the other limits, who checked the study, who paid for it, how it compares with earlier ones, and a link to the paper.

## 1.2 Keep the headline within what the study shows

A reader may see only the headline, so it has to be true when it stands alone.

Sumner et al. ([2014](#ref-sumner2014exaggeration)) compared 462 [press release](#def-press-release)s from British universities with the papers that they described. Three kinds of overstatement were common. Check your headline and your first two sentences for each one:

- **A cause, when the study found an association:** 33% of the press releases about observational studies made a stronger causal claim than the paper did. Put a verb such as “lowers” or “prevents” in the headline only if the study randomized and the paper makes the same causal claim. Without randomization, a causal verb needs a sentence that names the assumptions, as the [State a causal aim as causal](../chapters/manuscript-submission.llms.md#causal-claims) section says, and a headline has no room for one. Do not rely on a softer verb to warn the reader. In four experiments, readers did not consistently tell “might cause” from “linked” or “associated with” ([Adams et al. 2017](#ref-adams2017headlines)). If the study cannot show a cause, say so in a sentence of its own.
- **Advice that the paper does not give:** where the paper, the press release, or the news gave any advice, 40% of the press releases gave more direct advice than the paper did. Give only the advice that the paper gives, and address it to the same people.
- **People, when the study used none:** 36% of the press releases about studies of animals, cells, or computer simulations made a stronger claim about people than the paper did. Name the animal, the cells, or the simulation in the headline.

Overstatements were much more common in the news when the press release already held them. For causal claims, 81% of news stories overstated the claim when the press release did, and 18% did when the press release did not. The study compared texts that already existed, so it does not prove that the press releases caused the difference. A later study by the same group found the same pattern for causal claims and for animal studies, but not for advice ([Bratton et al. 2019](#ref-bratton2019replication)). Neither study found clear evidence that an overstated press release gets more news coverage.

> **NOTE:**
>
> **Example 2 (Writing a headline about an animal study)**  
>
> R’s [`ToothGrowth` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ToothGrowth.html) give the length of the cells that grow teeth in 60 guinea pigs. Each animal got one of three doses of vitamin C, either as orange juice or as pure vitamin C.
>
> > ❌ Drink orange juice for stronger teeth
> >
> > ✅ Guinea pigs given orange juice had longer tooth-growing cells than those given pure vitamin C, at two of three doses
>
> The ❌ headline gives advice to people, although the study tested guinea pigs. It also says “stronger”, although the study measured length. The first paragraph under the ✅ headline should add that the study did not test people.

## 1.3 Give a risk as a count of people

A reader who sees “44% fewer heart attacks” cannot tell how many heart attacks there were. The [Give absolute effects beside relative ones](../chapters/reporting-statistics.llms.md#absolute-and-relative) section asks a paper for both kinds of number. In a text for the public, put the counts first:

- **Say how many people out of a round number, over what time.** Use the same round number for every group and every outcome, and choose one large enough that the rarest outcome is at least 1.
- **Give the count without the treatment or the exposure too.** It shows the reader how common the outcome is.
- **Describe benefits and harms in the same form.** “44% fewer heart attacks, and 3 more ulcers in 1,000 men” makes the benefit look larger beside the harm.
- **Put any relative change after the counts.** In a review of 35 studies, people judged the same benefit to be larger when they read it as a relative reduction, such as “44% fewer”, than when they read it as an absolute one, such as “9 fewer in every 1,000” ([Akl et al. 2011](#ref-akl2011formats)). They also found the relative reduction more persuasive, but they did not understand it better.

The [Plain-language summary](../chapters/manuscript-submission.llms.md#plain-language-summary) section covers the evidence on counts and percentages.

> **NOTE:**
>
> **Example 3 (Describing a benefit and a harm)**  
>
> > ❌ Aspirin cut the [risk](https://morrison-lab.github.io/rme/chapters/binary-outcome-associations.html#def-risk-epi) of heart attack almost in half, with only a slight increase in ulcers.
> >
> > ✅ Of every 1,000 men given a placebo, about 22 had a heart attack within five years. Of every 1,000 men given aspirin, about 13 did. Ulcers were a little more common with aspirin: about 15 of every 1,000 men had one within five years, compared with about 13 of every 1,000 given a placebo.
>
> The ❌ version gives the benefit as a relative change and the harm as an opinion. The ✅ version lets the reader compare 9 fewer heart attacks with 2 or 3 more ulcers in every 1,000 men. Ulcers were not the only harm: more men given aspirin also needed a blood transfusion. The paper’s abstract gives no counts of the transfusions, so the example leaves them out. The authors, who have those counts, should add them for both groups. The heart attack counts are the published yearly rates multiplied by the average follow-up of five years.

# 2 Say how far to trust it

## 2.1 Say what you do not know in the main text

Put the uncertainty next to the finding that it affects, not in a last paragraph that the reader may never reach. State three limits:

- **How far off the number could be.** Give the two ends of the [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) as a low value and a high value that fit the data well. Do not say that a value outside them is impossible. Leave out the words “confidence interval” and “statistically significant”, because both have [a technical meaning that differs from the everyday one](../chapters/inclusive-writing.llms.md#say-when-a-common-word-has-a-technical-meaning).
- **Which question the study could not answer,** and why.
- **Which people or places the study did not cover.**

“More research is needed” fits every study, so it tells the reader nothing about this one.

Researchers may fear that a caution will lose them readers or trust. The evidence is mixed:

- In three experiments, news reports with a caution interested readers as much as reports without one. In a fourth, a caution did not change which [press release](#def-press-release)s journalism students chose to publish ([Bott et al. 2019](#ref-bott2019caveats)).
- In five experiments with 5,780 people, stating the uncertainty of a number lowered trust in it only a little, and less when the uncertainty was given as a number than in words ([van der Bles et al. 2020](#ref-vanderbles2020effects)).
- In one experiment from 2021, cautious wording in a news article about a COVID-19 vaccine study lowered readers’ trust in the scientists and their intention to be vaccinated ([Ratcliff et al. 2024](#ref-ratcliff2024preprint)).

This guide asks for the caution even if it lowers trust, because a reader who learns of the uncertainty later has been misled.

> **NOTE:**
>
> **Example 4 (Stating the uncertainty of a trial)**  
>
> These texts follow the ✅ version of [Example 3](#exm-risk-as-a-count).
>
> > ❌ These promising findings are statistically significant, but more research is needed.
> >
> > ✅ These counts are estimates. For heart attacks, the data fit well with anything from about 7 to about 12 fewer in every 1,000 men given aspirin. For ulcers, the data fit well with anything from no increase to about 7 more. Slightly more men had a stroke with aspirin than with the placebo, but there were too few strokes, and too few deaths from heart disease and stroke, to say whether aspirin changes those [risk](https://morrison-lab.github.io/rme/chapters/binary-outcome-associations.html#def-risk-epi)s. The drop in heart attacks was clear only among men aged 50 or older. All the participants were male doctors aged 40 to 84 who had never had a heart attack or a stroke, so the study cannot say what aspirin does for women, for men under 40, or for people who have already had either. Men with a stomach ulcer could not join, so ulcers may be more common in other groups.

## 2.2 Say who checked the study, who paid for it, and how it compares with earlier ones

A reader outside research may not know whether a study is finished and checked or only a first report. State these facts in plain sentences:

- **Whether other scientists have checked the study.** Do not rely on the word “preprint”, which means a paper posted before other scientists have reviewed it. In one experiment, calling a study a preprint did not change how readers judged it, and readers’ answers showed that they did not know the word well ([Ratcliff et al. 2024](#ref-ratcliff2024preprint)). Write “Other scientists have not yet reviewed this study” instead.
- **What kind of study it is, and on whom or what.** Press offices in the United Kingdom can use a set of labels for the top of a [press release](#def-press-release) ([Academy of Medical Sciences 2018](#ref-acmedsci2018labels)): one for peer review, one for the kind of evidence, and one for people, animals, or cells.
- **How the finding compares with those of earlier studies.** Include the ones that disagree with yours. If yours is the first study of the question, say that one study does not settle it.
- **Who paid for the study, and who else had an interest in the finding.** Of 68 press releases from medical journals, only 2 named the source of the money ([Schwartz et al. 2012](#ref-schwartz2012influence)).
- **Where to read the paper.** Link it, and warn the reader about any charge.

A [plain-language summary](../chapters/manuscript-submission.llms.md#def-plain-language-summary) printed beside its paper can leave these facts out, because the paper gives them.

> **NOTE:**
>
> **Example 5 (Placing a trial among earlier studies)**  
>
> > ❌ This landmark study proves that aspirin prevents heart attacks.
> >
> > ✅ The study appeared in *The New England Journal of Medicine*, which asks other scientists to review a study before it publishes one. It is a randomized trial in people: chance decided who got aspirin. A smaller trial of 5,139 male doctors in Britain, published in 1988, did not find a clear drop in heart attacks and strokes, but it could not rule out a drop of one quarter ([Peto et al. 1988](#ref-peto1988randomised)). The National Institutes of Health paid for the new study, and the company Bristol-Myers [supplied the aspirin](https://phs.bwh.harvard.edu/phs1.htm). The journal may charge you to read the paper ([Steering Committee of the Physicians’ Health Study Research Group 1989](#ref-steering1989final)).
>
> The ❌ version hides the earlier trial and says “proves” about one study. On a web page, each citation in the ✅ version would be a link to the paper.

# 3 Work with journalists

## 3.1 Put the facts that a journalist needs in the press release

A journalist with a deadline may work from the [press release](#def-press-release) alone. Schwartz et al. ([2012](#ref-schwartz2012influence)) compared press releases from medical journals with the newspaper stories about the same papers. The stories held a fact more often when the press release gave it:

| Fact in the story | Press release gave it | Press release left it out |
|----|----|----|
| Absolute [risk](https://morrison-lab.github.io/rme/chapters/binary-outcome-associations.html#def-risk-epi)s (all stories) | 53% | 9% |
| Harms, or a sentence that there were none (stories about a helpful treatment) | 68% | 24% |
| Any limitation (stories about a study with an important one) | 48% | 16% |

Table 1: Percentage of newspaper stories that reported each fact, by whether the press release gave it

The study did not assign the press releases at random, so other differences between the papers may explain part of the gap.

Include at least:

- a [headline that stays within the study](#headline-within-the-study);
- the finding, with its main number;
- for a finding about a risk, the [counts](#risk-as-a-count);
- who or what was studied, how many, and for how long;
- for a treatment, the harms, or a sentence that says that the study found none or did not measure them;
- [what you do not know](#say-what-you-do-not-know), beside the finding;
- [who checked the study, who paid for it, and how it compares with earlier ones](#where-the-study-stands);
- a link to the paper, or a copy before the paper is out;
- the name of an author who will answer questions on the day, with a phone number and an email address;
- the first day and hour when journalists may publish, or a sentence that says that they may publish now.

Two more rules apply:

- **Hold a quotation to the same standard as the text.** “Our finding will change medicine” is still an overstatement when an author says it. Use the quotation to explain or to judge the finding, not to repeat it.
- **Ask the journal before you send anything.** Many medical journals set an embargo, a time before which nobody may report the paper, and expect authors not to publicize it until then ([International Committee of Medical Journal Editors 2026](#ref-icmje2026recommendations)).

## 3.2 Compare every edited version with the paper

A press officer, an editor, or a coauthor may change your text to make it shorter or livelier. Each change can drop a limit. The authors know the study best, so checking the final version is their job.

Compare each version with the paper, one claim at a time, as the [Check each summary against the text it summarizes](../chapters/supporting-claims.llms.md#check-summaries) section shows. Look at these parts first:

- the headline, the picture, and its caption;
- every verb that relates a treatment or an exposure to an outcome, such as “prevents”, “causes”, or “is linked to”;
- every number, with its group and its period;
- the words for who was studied;
- each limit that the first version stated.

Fix each difference that changes a claim or drops a limit, and only then approve the text.

A journalist’s story is different, because the journalist decides what it says:

- **Before the interview:** write down your main finding and its most important limit in two or three short sentences. Ask whether you may check your quotations and the facts, because the rules differ between news organizations.
- **In a written answer:** make each sentence true on its own, because the story may use only one. Repeat the limit in the sentence that gives the finding.
- **After an error appears:** write to the journalist, not only to your followers. Quote the wrong sentence, give the correct one, and link the page of the paper that supports it. If the error was in your own text, correct it there, and say on the page what you changed and when.

> **NOTE:**
>
> **Example 6 (Answering a journalist in writing)**  
>
> A journalist asks, “Should everyone take aspirin?”
>
> > ❌ Aspirin clearly prevents heart attacks. Of course, we studied only male doctors, and there were some side effects.
> >
> > ✅ Our study cannot say whether everyone should take aspirin, because we studied only male doctors. Of every 1,000 male doctors who took aspirin in our study, about 13 had a heart attack within five years, compared with about 22 of every 1,000 who took a placebo. Of every 1,000 male doctors who took aspirin in our study, about 15 had an ulcer within five years, compared with about 13 of every 1,000 who took a placebo. Too few of the male doctors in our study died of heart disease or stroke to show whether aspirin prevents those deaths.
>
> A story could quote the first sentence of the ❌ answer alone, and the limits would be lost. Each sentence of the ✅ answer says who was studied, so it stays true when it is quoted alone.

Back to top

## References

Academy of Medical Sciences. 2018. *Communicating Medical Science: New Press Release Labelling System Launched*. <https://acmedsci.ac.uk/more/news/communicating-medical-science-new-press-release-labelling-system-launched>.

Adams, Rachel C., Petroc Sumner, Solveiga Vivian-Griffiths, et al. 2017. “How Readers Understand Causal and Correlational Expressions Used in News Headlines.” *Journal of Experimental Psychology: Applied* 23 (1): 1–14. <https://doi.org/10.1037/xap0000100>.

Akl, Elie A., Andrew D. Oxman, Jeph Herrin, et al. 2011. “Using Alternative Statistical Formats for Presenting Risks and Risk Reductions.” *Cochrane Database of Systematic Reviews* 2011 (3): CD006776. <https://doi.org/10.1002/14651858.CD006776.pub2>.

Bott, Lewis, Luke Bratton, Bianca Diaconu, et al. 2019. “Caveats in Science-Based News Stories Communicate Caution Without Lowering Interest.” *Journal of Experimental Psychology: Applied* 25 (4): 517–42. <https://doi.org/10.1037/xap0000232>.

Bratton, Luke, Rachel C. Adams, Aimée Challenger, et al. 2019. “The Association Between Exaggeration in Health-Related Science News and Academic Press Releases: A Replication Study.” *Wellcome Open Research* 4: 148. <https://doi.org/10.12688/wellcomeopenres.15486.2>.

International Committee of Medical Journal Editors. 2026. *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals*. Updated January 2026. <https://www.icmje.org/recommendations/>.

Peto, R., R. Gray, R. Collins, et al. 1988. “Randomised Trial of Prophylactic Daily Aspirin in British Male Doctors.” *British Medical Journal (Clinical Research Edition)* 296 (6618): 313–16. <https://doi.org/10.1136/bmj.296.6618.313>.

Ratcliff, Chelsea L., Alice Fleerackers, Rebekah Wicke, Blue Harvill, Andy J. King, and Jakob D. Jensen. 2024. “Framing COVID-19 Preprint Research as Uncertain: A Mixed-Method Study of Public Reactions.” *Health Communication* 39 (2): 283–96. <https://doi.org/10.1080/10410236.2023.2164954>.

Schwartz, Lisa M., Steven Woloshin, Alice Andrews, and Therese A. Stukel. 2012. “Influence of Medical Journal Press Releases on the Quality of Associated Newspaper Coverage: Retrospective Cohort Study.” *BMJ* 344: d8164. <https://doi.org/10.1136/bmj.d8164>.

Steering Committee of the Physicians’ Health Study Research Group. 1989. “Final Report on the Aspirin Component of the Ongoing Physicians’ Health Study.” *New England Journal of Medicine* 321 (3): 129–35. <https://doi.org/10.1056/NEJM198907203210301>.

Sumner, Petroc, Solveiga Vivian-Griffiths, Jacky Boivin, et al. 2014. “The Association Between Exaggeration in Health Related Science News and Academic Press Releases: Retrospective Observational Study.” *BMJ* 349: g7015. <https://doi.org/10.1136/bmj.g7015>.

US Preventive Services Task Force. 2022. “Aspirin Use to Prevent Cardiovascular Disease: US Preventive Services Task Force Recommendation Statement.” *JAMA* 327 (16): 1577–84. <https://doi.org/10.1001/jama.2022.4983>.

van der Bles, Anne Marthe, Sander van der Linden, Alexandra L. J. Freeman, and David J. Spiegelhalter. 2020. “The Effects of Communicating Uncertainty on Public Trust in Facts and Numbers.” *Proceedings of the National Academy of Sciences* 117 (14): 7672–83. <https://doi.org/10.1073/pnas.1913678117>.

Wikipedia contributors. 2026. *Press Release — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Press_release>.

Wiktionary contributors. 2026. *Press Release — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/press_release>.
