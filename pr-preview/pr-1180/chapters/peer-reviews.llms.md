# Writing a peer review

Code

Published

Last modified: 2026-12-31 19:20:36 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A peer review has two readers. The editor uses it to decide what to do with the manuscript, and the authors use it to improve the manuscript ([Superchi et al. 2020](#ref-superchi2020arcadia)). So write a review that supports the editor’s decision and that the authors can act on.

Much of the advice in this chapter comes from three sources:

- “Ten simple rules for reviewers” ([Bourne and Korngreen 2006](#ref-bourne2006reviewers));
- the guidelines for reviewers from the Committee on Publication Ethics ([COPE Council 2017](#ref-cope2017reviewers));
- the classes on refereeing from a Stanford course on mathematical writing ([Knuth et al. 1987, 31–35](#ref-knuth1987mathematical)).

Journals differ, so follow the instructions of the journal that asked you wherever they differ from this chapter. The examples are ours. They review a made-up manuscript, but the numbers in them come from real data.

# 1 Prepare to review

## 1.1 Accept only a review that you can do well

Before you accept an invitation to review, check four conditions:

- **You know enough about the topic or the methods.** If you can judge only part of the manuscript, tell the editor which part before you accept.
- **You can meet the deadline.** If you cannot, say so at once, so that the editor can ask someone else ([Bourne and Korngreen 2006](#ref-bourne2006reviewers), rule 1).
- **You have no conflict of interest.** A close collaborator of the authors has one, and so does someone who is about to publish the same finding. If you are not sure, describe the situation to the editor and let the editor decide ([Bourne and Korngreen 2006](#ref-bourne2006reviewers), rule 2).
- **You can keep the manuscript confidential.** Do not share it, discuss it, or use its ideas before it is published.

Two kinds of help can break confidentiality:

- **A colleague or a student:** ask the editor before you show them the manuscript ([Bourne and Korngreen 2006](#ref-bourne2006reviewers), rule 8). If they help, name them in your comments to the editor ([International Committee of Medical Journal Editors 2026, sec. II.C](#ref-icmje2026recommendations)).
- **An AI tool:** do not upload the manuscript to a tool unless you can be sure that the tool keeps it confidential. Follow the journal’s policy on AI tools, or ask for permission if you find no policy. If you use a tool, check whatever the tool writes, and tell the journal that you used it ([International Committee of Medical Journal Editors 2026, sec. V.B](#ref-icmje2026recommendations)).

## 1.2 Read the whole manuscript before you comment

Read the manuscript from start to finish before you write any comments ([Bourne and Korngreen 2006](#ref-bourne2006reviewers), rule 6). A question that you have on page 3 may be answered on page 9.

Then read it again with a list of questions, so that you do not judge only the parts that caught your attention. If the journal gives you a form, use its questions. If it does not, start with the questions below, which are based on a checklist for judging reviews of biomedical papers ([Superchi et al. 2020](#ref-superchi2020arcadia), table 4):

- What does the study add to what is known, and does the manuscript describe the earlier work accurately?
- Can the design and the statistical methods answer the research question?
- Do the conclusions answer that question, and do they match the numbers?
- Does the manuscript state its limitations, and say to whom or to what the findings apply?
- Could another researcher repeat the study from what the manuscript, its data, and its materials give?
- Are the text, the tables, and the figures clear?

The [Check that the document does not contradict itself](../chapters/organizing-a-document.llms.md#check-for-contradictions) section shows how to compare what a manuscript says with its numbers, and the [Check each argument for a fallacy](../chapters/supporting-claims.llms.md#check-for-fallacies) section lists errors in reasoning to look for.

If you could not judge a part, such as a proof or a laboratory method, say so in the review. Otherwise the editor may take your silence as approval.

# 2 Write to the authors

## 2.1 Open with a summary of the manuscript

Start with one paragraph that says, in this order:

1.  what the manuscript asks, what the authors did, and what they found, in your own words;
2.  what the manuscript does well;
3.  your main concern, and whether the authors could fix it.

The summary shows the editor and the authors how you understood the manuscript. If your summary is wrong, the authors learn that their text misled a careful reader, and they can see which of your comments come from that misreading. Name real strengths, not polite ones, because the authors need to know what to keep when they revise.

> **NOTE:**
>
> **Example 1 (Opening a review with a summary)**  
>
> The numbers in the examples of this chapter come from R’s [`ToothGrowth` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ToothGrowth.html). Suppose that a manuscript reports those data. Its Abstract says that guinea pigs given orange juice had longer tooth-growth cells than guinea pigs given ascorbic acid “at every dose”.
>
> > ❌ The paper is interesting and covers an important topic. However, I have several concerns.
> >
> > ✅ The manuscript asks whether the source of vitamin C affects the length of the cells that grow teeth. The authors gave each of 60 guinea pigs one of three doses, from orange juice or from ascorbic acid, with 10 animals in each of the six groups. They report that the cells were longer with orange juice at every dose. Because every dose was given from both sources, the authors can compare the sources at each dose, which is a strength of the design. My main concern is that the data support the claim at two of the three doses, not at every dose. The authors can fix the problem by changing the claim (major comment 1).
>
> The ❌ version would fit any manuscript. The ✅ version shows what the reviewer understood, names one strength that is specific to this study, and tells the editor what the main problem is and that it can be fixed.

## 2.2 Put the most important comments first

An editor who reads twenty comments in page order has to work out which ones bear on the decision to publish. So divide the comments into two groups:

- **Major comments:** problems that could change the manuscript’s main claims, or that keep a reader from judging those claims. Start with the most serious one.
- **Minor comments:** problems that the authors can fix without changing a main claim, such as an unclear sentence, a missing unit, or a wrong label. Give them in page order, so that the authors can go through the manuscript once.

Number the comments, so that the authors and the editor can refer to each one. Make one request in each comment. For each major comment, say how much it matters to your judgment ([Bourne and Korngreen 2006](#ref-bourne2006reviewers), rule 9). For example, say whether the main claim could stand if the problem stayed.

If the main claim cannot be saved, explain why in full, and leave out the comments on wording. Knuth did not spend time on the grammar of a paper with obviously bad content ([Knuth et al. 1987, 33](#ref-knuth1987mathematical)).

When you review a revised manuscript, check the changes against your first comments. Raise any problem that the revision caused. If you find a problem that you missed the first time, raise it only if it is a major one, and say that you missed it.

## 2.3 Give the authors what they need to answer each comment

Authors have to answer every comment, and usually they cannot ask the reviewer what it meant. So put four parts in each major comment:

1.  **The place:** the page, line, table, or figure. Quote the words if the comment is about wording.
2.  **The problem:** what is wrong, missing, or unclear there.
3.  **The reason:** the number, the source, or the argument that shows the problem ([Bourne and Korngreen 2006](#ref-bourne2006reviewers), rule 3). If the reason is your own opinion or preference, say that it is.
4.  **A remedy:** at least one change that would resolve the comment. If several changes would, say so, and let the authors choose.

A minor comment needs the place and the problem, and the other two parts only when they are not obvious.

Sometimes a finding is already known, or the authors missed earlier work. Find the earlier work, and cite it. The comment “This finding is already known” gives the authors nothing to check.

> **NOTE:**
>
> **Example 2 (Commenting on a claim that the data do not support)**  
>
> The reviewer from [Example 1](#exm-review-summary) writes the first major comment.
>
> > ❌ The conclusions are not supported by the data. The authors should consult a statistician.
> >
> > ✅ **Major comment 1.** The Abstract (line 12) says that cells were longer with orange juice “at every dose”. Table 2 does not support this claim at 2 mg per day, where the mean length was 26.1 units with each source. Table 2 also gives the 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) for the difference in means at that dose. The interval runs from 3.8 units shorter with orange juice to 3.6 units longer, so the data do not show which source gives longer cells there. At 0.5 and 1 mg per day, the whole interval lies on the side of longer cells with orange juice, so the data support the claim there. Please limit the claim to those two doses in the Abstract and the Discussion. This comment matters most to my judgment, because this claim is the main finding and cannot stand as written.
>
> The authors cannot tell from the ❌ comment which claim or which data it means, and its second sentence judges the authors. The ✅ comment says where the problem is, what it is, which numbers show it, and what would fix it. It also says which part of the claim is sound, so the authors know what they can keep.

## 2.4 Ask only for work that the manuscript’s claims need

A request for more work can cost the authors months. Before you ask for a new analysis or a new experiment, name the claim in the manuscript that needs it.

- **If a claim needs the work,** say which claim, and say whether a weaker claim would do instead. The authors can then choose between more work and a smaller claim.
- **If no claim needs the work,** call it a suggestion and say that it is optional, or leave it out. It is not a reviewer’s job to extend the study beyond its scope ([COPE Council 2017](#ref-cope2017reviewers)).
- **If you would have asked a different question,** review the study that the authors did. Do not use the review to promote your own hypothesis ([Bourne and Korngreen 2006](#ref-bourne2006reviewers), rule 9).

Treat your own papers with special care. Suggest one only when the manuscript needs it for a scientific reason, and give the reason. Never suggest it to raise your citation count ([COPE Council 2017](#ref-cope2017reviewers)). Thombs et al. ([2015](#ref-thombs2015selfcitation)) studied 616 reviews of manuscripts that were submitted to one biomedical journal in 2012. Of the 428 citations that the reviewers suggested, 122 (29%) were to the reviewer’s own work. The reviewers gave no reason for 21% of the citations to their own work, and for 5% of the citations to other people’s work.

## 2.5 Comment on the manuscript, not on its authors

Make the text, the methods, or the data the subject of each criticism, not the authors.

These sentences differ in their subject:

> ❌ The authors do not understand [confidence intervals](../chapters/defining-terms.llms.md#def-confidence-interval).
>
> ❌ You carelessly left out the group sizes.
>
> ✅ The second paragraph of the Results treats the interval as the spread of the data.
>
> ✅ Table 1 does not give the group sizes.

Each ✅ sentence would still need a reason and a remedy if it opened a [major comment](#answerable-comments).

A comment about the authors gives them nothing to change in the manuscript. Even when an insulting comment is about the manuscript, it makes the authors angry and teaches them nothing ([Knuth et al. 1987, 32](#ref-knuth1987mathematical)). In a 2019 survey, 642 of 1,106 researchers in science, technology, engineering, and mathematics (58%) said that they had received at least one unprofessional review ([Silbiger and Stubler 2019](#ref-silbiger2019unprofessional)). The respondents chose to take part, so the percentage among all researchers may differ. The survey counted a review as unprofessional if any of these descriptions fit it:

- it criticized the authors instead of the work;
- it was cruel;
- it gave no constructive criticism;
- it relied on personal opinion instead of evidence.

To keep your own review on the manuscript, follow four practices:

- **Say what you did not understand.** “I could not tell which animals were excluded” is true even if the answer is in the manuscript, and it shows the authors where a reader got lost.
- **Do not guess at who the authors are, or at their motives, experience, or first language.** If the English is hard to follow, quote a sentence that you could not understand.
- **Keep your criticism as strong as the evidence.** A polite review can still say that the main claim is wrong. Do not hide a serious problem in a mild phrase.
- **Reread the review as if you were the author.** Change any sentence that you would not want to receive, or would not sign. If the journal hides reviewers’ names, check also that nothing in the review reveals yours ([Bourne and Korngreen 2006](#ref-bourne2006reviewers), rule 8), such as a list of your own papers.

# 3 Tell the editor the same judgment that you tell the authors

Most journals let you send the editor comments that the authors do not see. Those comments and your recommendation must agree with your report to the authors ([COPE Council 2017](#ref-cope2017reviewers)). If the report asks only for small changes and the editor’s note says “reject”, the editor cannot defend the decision to the authors, and the authors never learn what was wrong.

Follow two practices when you make a recommendation:

- **Put every reason for your recommendation in the report to the authors,** except a suspicion of misconduct, which goes only to the editor. If the journal asks you to leave the recommendation itself out of the report, leave it out, but keep the reasons in.
- **Give a clear recommendation,** if the journal asks for one, and leave the decision to the editor.

Use the comments to the editor for what the authors do not need in order to revise:

- any conflict of interest or bias that you may have;
- the name of anyone who helped you with the review;
- a suspicion of misconduct, such as copied text or an altered image. Describe what you saw. Do not investigate it yourself unless the journal asks you to ([COPE Council 2017](#ref-cope2017reviewers)), and do not accuse the authors in the report.

Back to top

## References

Bourne, Philip E., and Alon Korngreen. 2006. “Ten Simple Rules for Reviewers.” *PLOS Computational Biology* 2 (9): e110. <https://doi.org/10.1371/journal.pcbi.0020110>.

COPE Council. 2017. *Ethical Guidelines for Peer Reviewers*. Committee on Publication Ethics, version 2. <https://doi.org/10.24318/cope.2019.1.9>.

International Committee of Medical Journal Editors. 2026. *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals*. Updated January 2026. <https://www.icmje.org/recommendations/>.

Knuth, Donald E., Tracy Larrabee, and Paul M. Roberts. 1987. *Mathematical Writing*. <https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf>.

Silbiger, Nyssa J., and Amber D. Stubler. 2019. “Unprofessional Peer Reviews Disproportionately Harm Underrepresented Groups in STEM.” *PeerJ* 7: e8247. <https://doi.org/10.7717/peerj.8247>.

Superchi, Cecilia, Darko Hren, David Blanco, et al. 2020. “Development of ARCADIA: A Tool for Assessing the Quality of Peer-Review Reports in Biomedical Research.” *BMJ Open* 10 (6): e035604. <https://doi.org/10.1136/bmjopen-2019-035604>.

Thombs, Brett D., Alexander W. Levis, Ilya Razykov, et al. 2015. “Potentially Coercive Self-Citation by Peer Reviewers: A Cross-Sectional Study.” *Journal of Psychosomatic Research* 78 (1): 1–6. <https://doi.org/10.1016/j.jpsychores.2014.09.015>.
