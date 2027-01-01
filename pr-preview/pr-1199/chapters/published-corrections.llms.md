# Correcting a published paper

Code

Published

Last modified: 2027-01-01 01:37:04 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

You may find an error in your own paper after a journal publishes it, or a reader may find one and write to you. Most readers cannot tell that a [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) in the paper is wrong unless the journal says so. So tell the journal, and write a text that lets a reader replace the wrong statement with the right one.

These rules are for honest errors in a paper that you wrote. They also cover an error that the publisher made. Follow the journal’s own policy on corrections wherever it differs from them.

# 1 Tell the editor as soon as you confirm the error

When you suspect an error, tell your coauthors, and confirm that the [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is wrong. When a reader reports the error, thank the reader, and check the report against your data and code. If the paper is right, send the reader the evidence. If you cannot check the report because the data or the code is gone, tell the editor what is missing. The editor then has to decide how far readers can trust the paper.

When you have confirmed the error, write to the editor. Do not wait until you have found everything that the error changes. Someone may be using the wrong finding now, for example to choose a treatment. A coding error once swapped the two groups of a randomized trial, and the authors told the journal before they repeated the whole analysis ([Aboumatar and Wise 2019](#ref-aboumatar2019notice)).

In the message to the editor, give:

- **The paper:** its title and its DOI.
- **The error:** what is wrong, where it is, and how you found it.
- **The effect so far:** which findings change, and which ones you have not checked yet.
- **The remedy:** what you ask the journal to publish, if you know enough to choose.
- **The authors:** whether all of them agree. If one of them disagrees or has not answered, say so, and send the message anyway.

The editor decides on the remedy, but your message can ask for one. Journals have two main remedies:

> **NOTE:**
>
> **Definition 1 (Correction notice)**  
>
> A **correction notice** is a text in which a journal says what was wrong in an article that it published and what the article should have said ([Wikipedia contributors 2026a](#ref-wikipedia_erratum); [International Committee of Medical Journal Editors 2026, sec. III.A](#ref-icmje2026recommendations)).

> **NOTE:**
>
> **Example 1 (A silent change is not a correction notice)**  
>
> A journal publishes this text on a page of its own: “Table 1 gave the median age as 45 years. The median age was 54 years.” The text is a [correction notice](#def-correction-notice).
>
> Another journal finds the same error and replaces the article’s file on its website. Nothing on the page says that the file changed. The article is now right, but the journal has not published a correction notice. A reader who used the old number cannot learn that it was wrong.

> **NOTE:**
>
> Some journals call a [correction notice](#def-correction-notice) an “erratum” for an error that the publisher made, and a “corrigendum” for an error that the authors made ([Wiktionary contributors 2026a](#ref-wiktionary_corrigendum)). Use the word that your journal uses.

> **NOTE:**
>
> **Definition 2 (Retraction)**  
>
> A **retraction** is a notice in which a journal says that readers should no longer rely on the [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition)s of an article that it published ([Wiktionary contributors 2026b](#ref-wiktionary_retraction); [Wikipedia contributors 2026b](#ref-wikipedia_retraction_publishing); [COPE Council 2025](#ref-cope2025retraction)).

> **NOTE:**
>
> **Example 2 (Retracting a trial after its groups were swapped)**  
>
> In 2018, *JAMA* published a trial of a care program for patients with a chronic lung disease. The article said that patients in the program had fewer hospital and emergency visits than other patients. The groups had been swapped in the analysis, and the corrected analysis found that patients in the program had more visits. In 2019, *JAMA* published a [retraction](#def-retraction) of the first article and, in the same issue, a new article with the corrected findings ([Aboumatar et al. 2019](#ref-aboumatar2019effect)).
>
> *JAMA* also corrected a letter about the trial ([Bauchner and Golub 2019](#ref-bauchner2019ensuring)). That correction was not a retraction, because *JAMA* did not withdraw the letter.

A journal usually keeps a retracted article available, with a mark that says it was retracted.

Choose the remedy by what the error changes. These cases follow the recommendations of the International Committee of Medical Journal Editors ([International Committee of Medical Journal Editors 2026, sec. III.A](#ref-icmje2026recommendations)), so check whether your journal uses others:

- **The main findings keep their direction, and what they imply stands:** ask for a [correction notice](#def-correction-notice), even when many numbers change. The notice can still change a smaller finding.
- **An honest error makes a major change to a main finding or a conclusion, but the study’s methods are still sound:** ask the journal to retract the paper and publish a corrected version in its place. The editor may send the corrected version to reviewers first. Journals call this remedy “[retraction](#def-retraction) with republication” or “retraction with replacement”. *JAMA* used it for the [trial with the swapped groups](#exm-retraction).
- **The study can no longer support its findings:** ask for a retraction.
- **Nothing was wrong when you published, but new data or a better method changed your answer:** do not ask for a correction. Report the new answer in a letter or in a new paper.

If you cannot tell which case fits, describe the change to the editor, and ask which remedy fits.

A retraction does not by itself mean that the authors behaved badly. The Committee on Publication Ethics says that the purpose of a retraction is to correct the literature and not to punish anyone ([COPE Council 2025](#ref-cope2025retraction)).

Fear for your reputation is not a reason to delay the message. Two studies looked at authors whose papers were retracted:

- Fourteen authors whose papers were retracted for an honest error agreed to be interviewed. All of them had worried about their careers, and all of them said that the retraction did their reputation no harm ([Hosseini et al. 2018](#ref-hosseini2018doing), Abstract).
- After a retraction that the authors had not reported themselves, their earlier papers lost citations, compared with similar papers by other authors. After a retraction that the authors had reported, the study did not detect a loss ([Lu et al. 2013](#ref-lu2013retraction)).

Neither study shows that reporting an error protects a reputation. Authors with a bad experience may have declined the interview, and the errors that authors report may be easier to forgive.

# 2 Find everything that the error changes

One error can change many parts of a paper. To find them all:

1.  Keep a copy of the data, the code, and the output as they were when the paper was published.
2.  If the error is in the data or the code, correct it in a new copy, and run the whole analysis again, not only the step that was wrong.
3.  Compare every number, table, and figure in the paper with the correct output. The correct output is the new one, or the output that you kept if you did not run the analysis again. Include the abstract and the supplement.
4.  Reread each sentence that rests on a number that changed, and [decide whether the sentence is still true](../chapters/supporting-claims.llms.md#check-summaries).
5.  Look for other errors, in this paper and in any other work that used the same data or code. Ask someone who did not write the code to repeat the main analysis.

The [trial with the swapped groups](#exm-retraction) shows why the last step matters. Two biostatisticians repeated the analysis, and the authors then reported three more errors: one in how they had filled in missing scores, one in a table, and two hospital stays that they had not counted ([Aboumatar and Wise 2019](#ref-aboumatar2019notice)). One notice covered all four errors.

If part of the data or the code is missing, do the steps that you still can. Tell the editor which numbers you could not check.

# 3 Word the notice so that a reader can replace the error

Many readers of the [correction notice](#def-correction-notice) will not have the paper open, and some will read the paper only in an old copy. So write a notice that makes sense by itself. If the publisher made the error, the journal writes the notice. Ask to check the notice before it appears. If the journal has a form for notices, use it, and add whatever this list has that the form leaves out:

1.  **The paper:** cite it in full.
2.  **The error and its cause:** say in a sentence or two what went wrong.
3.  **Each change:** say where it is, what the paper said, and what it should have said. If the paper gave an estimate with an interval, correct the estimate and the interval.
4.  **The conclusions:** say which ones change and which ones stand, and give the reason.
5.  **The check:** say what else you checked, and where a reader can find the corrected data and code.
6.  **The person who found the error:** if it was not one of the authors, thank that person by name, with permission. Without permission, thank “a reader” or “a colleague”.

When the error is a [copied passage](../chapters/quoting-and-crediting.llms.md#check-bulk-drafted-text), the third item names the passage and its source and gives the new wording.

If the journal asks you to write or check a [retraction](#def-retraction), say that readers should no longer rely on the paper, and give the same items as far as they apply. If the study has no right value to give, say which findings it cannot support, and why. If the journal publishes a corrected version of the paper, cite that version.

Authors often leave out the fourth item. A study read 214 [correction notice](#def-correction-notice)s from the three psychology journals with the most corrections in 2010 to 2018. In 65 of them, some of the paper’s numbers or tests changed, and 29 of those 65 did not say explicitly what happened to the conclusions ([Heyman and Maerten 2020](#ref-heyman2020correction)).

Before you write that a conclusion stands, read it again beside the corrected numbers. If the corrected estimate for a main finding is much smaller, or if its interval now includes zero, [choose the remedy](#tell-the-editor) again. If a correction notice is still the right remedy, say in the notice that the evidence for the conclusion is weaker.

Leave out three kinds of text:

- **Words that shrink the error:** do not call it “minor” or “technical”. Give the old and new values, and let the reader judge.
- **Blame:** do not write that an assistant or a former colleague made the error. Name the step that failed, not the person.
- **A long apology:** one sentence is enough.

Then check the notice itself. The same study found notices that contained new errors ([Heyman and Maerten 2020](#ref-heyman2020correction)). Compare every corrected number with the correct output, and compare every quotation from the paper with the published page.

> **NOTE:**
>
> **Example 3 (Two notices for one typing error)**  
>
> The [Two cover letters for one manuscript](../chapters/manuscript-submission.llms.md#exm-cover-letter) example submits an article about R’s [`ToothGrowth` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ToothGrowth.html) to a made-up journal. Suppose instead that the authors had typed one length wrong before they analyzed the data. The letter and the published article would then give a wrong estimate at 0.5 mg per day. The typing error, the article’s layout, the people, the DOI, and the web address are made up. The numbers come from the data, with and without the error.
>
> > ❌ *Correction*
> >
> > Table 2 of our recent article contained a minor typographical error, which has now been corrected. The conclusions are not affected. We apologize for any inconvenience.
>
> > ✅ *Correction to:* Ruiz A, Moreno L, Haddad S. At 0.5 and 1 mg of vitamin C per day, guinea pigs given orange juice had longer tooth-growth cells than those given ascorbic acid. *Nutrient Assays* 2026;12(3):45–52. DOI: 10.0000/example.
> >
> > When we copied the lengths from the laboratory notebook, we typed one of them as 12.5 units instead of 21.5. The animal received orange juice at 0.5 mg per day. The error changed these parts of the article:
> >
> > - **Abstract, and Results, paragraph 2:** the article estimated that the mean length at 0.5 mg per day was greater with orange juice than with ascorbic acid by 4.35 units (95% CI, 1.45 to 7.25). The correct estimate is 5.25 units (95% CI, 1.72 to 8.78).
> > - **Table 2, row 1:** the mean length with orange juice was given as 12.33 units (SD, 3.38). It is 13.23 units (SD, 4.46).
> > - **Figure 1:** the point for this animal was too low. The new figure shows it at 21.5 units.
> >
> > The article’s conclusion stands: at 0.5 mg per day, the interval for the difference is still above zero, and the difference is larger than we reported. The estimates at 1 and 2 mg per day do not use this animal, so they do not change.
> >
> > We compared all 60 lengths with the notebook and found no other error. The corrected data and code are at example.org/tooth-growth, version 1.1. We thank Priya Nair, our laboratory manager, who found the error. We apologize to readers.
>
> A reader of the ❌ notice cannot tell which number was wrong, what the right number is, or why the authors think that nothing else changes. The error is also in the abstract, which the ❌ notice does not mention. The ✅ notice gives the old and new value in each place, the cause, and a reason for each statement about the conclusion. Priya Nair agreed to be named. The authors also gave the estimate at 0.5 mg per day in a conference abstract, so they must report the error to the conference too.

# 4 Correct every copy that you control

A notice in the journal does not reach everyone who uses the paper. In a sample of more than 3,000 retracted papers, a paper received on average about five citations per year before the [retraction](#def-retraction) and still received about two per year after it. Similar papers that were not retracted went from about four per year to about five ([Kühberger et al. 2022, Results and discussion](#ref-kuhberger2022self)).

The journal corrects or marks its own copy. Correct the other copies yourself. Mark each one as wrong at once, and add a link to the notice when the journal publishes it:

- **A preprint:** post a new version, and say at the top what changed. If no journal has published the paper, this new version is the correction.
- **Shared data and code:** publish a corrected version with a new version number. Leave the old version in place, with a warning, so that a reader can still see how the published numbers arose. Remove an old version only if it must not be public, for example because it identifies a participant.
- **Your own web pages, slides, and handouts:** replace the wrong [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition), and [date the change](../chapters/citations-evidence.llms.md#date-volatile-claims).
- **Your other papers and abstracts:** if one of them repeats the wrong number or rests on it, report that error to its publisher too.

Then write to the people who you know have used the finding, such as the authors of a review that includes the paper or the press office that announced it. Send them the notice, and say which of their statements it affects. After *JAMA* retracted the [trial with the swapped groups](#exm-retraction), it also retracted an editorial about the trial ([Bauchner and Golub 2019](#ref-bauchner2019ensuring)).

When you cite the work later, cite the corrected paper. If the journal retracted the paper and published a corrected version, cite that version. Cite a retracted paper only to discuss its retraction, and say in the sentence that it was retracted.

Back to top

## References

Aboumatar, Hanan, Mohammad Naqibuddin, Suna Chung, et al. 2019. “Effect of a Hospital-Initiated Program Combining Transitional Care and Long-Term Self-Management Support on Outcomes of Patients Hospitalized with Chronic Obstructive Pulmonary Disease: A Randomized Clinical Trial.” *JAMA* 322 (14): 1371–80. <https://doi.org/10.1001/jama.2019.11982>.

Aboumatar, Hanan, and Robert A. Wise. 2019. “Notice of Retraction. Aboumatar Et Al. Effect of a Program Combining Transitional Care and Long-Term Self-Management Support on Outcomes of Hospitalized Patients with Chronic Obstructive Pulmonary Disease: A Randomized Clinical Trial. JAMA. 2018;320(22):2335–2343.” *JAMA* 322 (14): 1417–18. <https://doi.org/10.1001/jama.2019.11954>.

Bauchner, Howard, and Robert M. Golub. 2019. “Ensuring an Accurate Scientific Record—Retraction and Republication.” *JAMA* 322 (14): 1380. <https://doi.org/10.1001/jama.2019.14503>.

COPE Council. 2025. *Retraction Guidelines*. Committee on Publication Ethics, version 3. <https://doi.org/10.24318/cope.2019.1.4>.

Heyman, Tom, and Anne-Sofie Maerten. 2020. “Correction Notices in Psychology: Impactful or Inconsequential?” *Royal Society Open Science* 7 (10): 200834. <https://doi.org/10.1098/rsos.200834>.

Hosseini, Mohammad, Medard Hilhorst, Inez de Beaufort, and Daniele Fanelli. 2018. “Doing the Right Thing: A Qualitative Investigation of Retractions Due to Unintentional Error.” *Science and Engineering Ethics* 24 (1): 189–206. <https://doi.org/10.1007/s11948-017-9894-2>.

International Committee of Medical Journal Editors. 2026. *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals*. Updated January 2026. <https://www.icmje.org/recommendations/>.

Kühberger, Anton, Daniel Streit, and Thomas Scherndl. 2022. “Self-Correction in Science: The Effect of Retraction on the Frequency of Citations.” *PLOS ONE* 17 (12): e0277814. <https://doi.org/10.1371/journal.pone.0277814>.

Lu, Susan Feng, Ginger Zhe Jin, Brian Uzzi, and Benjamin Jones. 2013. “The Retraction Penalty: Evidence from the Web of Science.” *Scientific Reports* 3: 3146. <https://doi.org/10.1038/srep03146>.

Wikipedia contributors. 2026a. *Erratum — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Erratum>.

Wikipedia contributors. 2026b. *Retraction (Publishing) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Retraction_in_academic_publishing>.

Wiktionary contributors. 2026a. *Corrigendum — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/corrigendum>.

Wiktionary contributors. 2026b. *Retraction — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/retraction>.
