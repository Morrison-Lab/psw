# Describing study participants

Code

Published

Last modified: 2027-01-01 23:02:41 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A reader needs to know who took part in a study to judge which people its findings may apply to. Four characteristics need special care in a report: race, ethnicity, sex, and gender. Much of the advice about them also fits other characteristics that people describe in words, such as religion or disability.

Journals and professional societies publish guidance on these characteristics. The advice here draws on five of them:

- the recommendations of the International Committee of Medical Journal Editors (ICMJE) ([2026](#ref-icmje2026recommendations));
- the guidance on race and ethnicity from the *AMA Manual of Style* of the American Medical Association (AMA) ([Flanagin et al. 2021](#ref-flanagin2021race));
- the Sex and Gender Equity in Research (SAGER) guidelines ([Heidari et al. 2016](#ref-heidari2016sager));
- the editorial policies of the Nature Portfolio journals ([n.d.](#ref-nature2026ethics));
- two guides from the American Psychological Association (APA): reporting standards for race, ethnicity, and culture ([2023](#ref-apa2023jarsrec)), plus a guide to inclusive language ([2025](#ref-apa2025inclusive)).

The guides mostly agree. Where they disagree, the text says so. Follow the instructions of your journal wherever they differ from this chapter, and read the current version, because these guides change often.

The examples are ours. They use real data that R packages provide.

# 1 Decide what to report

## 1.1 Say why you report each characteristic

Say in the Methods why the paper reports each characteristic. Two reasons are common:

- **Description:** the paper describes the participants, so that readers can judge which people the findings may apply to.
- **Analysis:** the characteristic helps to answer the study’s question, for example in a comparison of groups or in a model that adjusts for it.

Published guides disagree about how much to report when a characteristic is not part of the study’s question:

- **Report it.** The ICMJE says that researchers should “at a minimum provide descriptive data” for variables such as age, sex, and ethnicity, because the people who plan a study do not always know which variables will matter ([International Committee of Medical Journal Editors 2026](#ref-icmje2026recommendations)). The APA asks all authors to describe the racial and ethnic composition of their [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) ([American Psychological Association 2023](#ref-apa2023jarsrec)).
- **Report it only if it is relevant.** The Nature Portfolio journals also recommend a full report of the study’s participants. However, they advise against descriptors such as race, ethnicity, sex, and gender identity “unless they are directly relevant” to the study ([Nature Portfolio, n.d.](#ref-nature2026ethics)).

If your journal leaves the choice to you, describe the participants by the characteristics that you recorded. Without that description, a reader cannot tell whom the study left out. Elsewhere in the paper, name a characteristic only where the sentence depends on it.

If you did not record race or ethnicity, say so, and give the reason. The ICMJE asks for that explanation ([2026](#ref-icmje2026recommendations)). For the other characteristics, give the same explanation if a reader would expect to see them.

Ask participants only for what you have a reason to use, because each question takes their time and adds private data that you must protect.

## 1.2 Report sex or gender, whichever you recorded

Sex and gender are different characteristics. The SAGER guidelines describe sex as a set of biological attributes, such as chromosomes, hormone levels, and anatomy, and gender as the “socially constructed roles, behaviours and identities” of people ([Heidari et al. 2016](#ref-heidari2016sager)). A person’s gender can differ from the sex recorded at that person’s birth, so one of the two does not tell you the other.

Use the word that matches what the study recorded:

- **Quote the question.** Give its exact words and its answer choices in the Methods or the supplement.
- **Match the word to the question.** If the question or the record was about sex, write “sex”. If it was about gender, write “gender”. Do not use one word as a polite form of the other.
- **Match the names of the groups too.** In English, “female” and “male” usually name a sex, and “man”, “nonbinary”, and “woman” usually name a gender. If the question mixed the two, such as “Gender: male or female”, quote it, and say that you cannot tell which one a person answered about.
- **Report every answer that people gave.** Count the people who chose neither “male” nor “female”, and count the people who did not answer. If a count is so small that it could identify someone, follow the [Name every group](#name-every-group) section.

Three more rules apply to many studies:

- If a study includes only one sex or gender, say so in the title and the abstract, and give the reason ([Heidari et al. 2016](#ref-heidari2016sager); [International Committee of Medical Journal Editors 2026](#ref-icmje2026recommendations)).
- If the study planned to compare the sexes or the genders, report each group’s results, whether or not they differ.
- If it did not plan that comparison, give each group’s results anyway, for example in the supplement, so that later reviews can combine them with other studies. The ICMJE says that such reporting “should be routine”, unless the authors have a strong reason against it and explain that reason ([International Committee of Medical Journal Editors 2026](#ref-icmje2026recommendations)). Do not present a difference between the groups as a finding, because the study may have too few people to [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) it well. The SAGER guidelines advise against an unplanned comparison that the study’s design cannot support ([Heidari et al. 2016](#ref-heidari2016sager)).

In each case, leave out a group’s results if they could identify someone, and say that you left them out.

The guides and the rules for official forms disagree about which questions to ask:

- A 2022 report from the US National Academies recommends that a survey collect gender by default. Where a survey needs both, the report recommends two questions: the sex assigned at birth, and then the current gender ([National Academies of Sciences, Engineering, and Medicine 2022](#ref-nasem2022measuring)).
- A US executive order of January 2025 says that federal forms that ask for a person’s sex must offer only “male” and “female”, and must not ask for gender identity ([Executive Office of the President 2025](#ref-eo14168)).
- The SAGER guidelines make no explicit recommendation about gender-diverse people ([Heidari et al. 2016](#ref-heidari2016sager)).

Before you write a question, check which rules apply to your study and whether they are still in force. Then report the question that you asked, so that a reader can tell which of these practices you followed.

> **NOTE:**
>
> **Example 1 (Keeping the word that the data use)**  
>
> The [`survey` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/survey.html) in the R package MASS hold the answers of 237 statistics students at the University of Adelaide. One column is named `Sex`, with the values “Female” and “Male”.
>
> > ❌ Gender was balanced, with 118 women and 118 men.
> >
> > ✅ The data record each student’s sex as “Female” or “Male”. The documentation does not quote the question, so we do not know whether students could give another answer. Of the 237 students, 118 were recorded as female and 118 as male. One student has no recorded sex.
>
> The ❌ version reports a characteristic that the data do not name, and it leaves out one student.

## 1.3 Say how each person’s category was decided

Who answers a question about race or gender, and which choices the form offers, can change the group that a person is counted in. So give these facts in the Methods for each characteristic:

- **Who decided.** Say whether the participant chose the category, or a parent, an interviewer, a clinician, or a computer program did. If the category came from a record, say who filled in the record, if you know.
- **What the choices were.** List them in the words of the form, and say whether a person could choose more than one or write in an answer.
- **The source of the choices.** Name it, such as a census, a funder’s rule, or your own design.
- **What you changed.** If you combined groups, say which ones you combined and why.

The AMA, the ICMJE, and the Nature Portfolio journals ask authors how they determined race and ethnicity ([Flanagin et al. 2021](#ref-flanagin2021race); [International Committee of Medical Journal Editors 2026](#ref-icmje2026recommendations); [Nature Portfolio, n.d.](#ref-nature2026ethics)). The ICMJE asks the same about sex, and so do the SAGER guidelines ([Heidari et al. 2016](#ref-heidari2016sager)).

In a new study, ask the participants themselves. If a participant cannot answer, as with a young child, ask someone who knows that person, and say that you did. Do not work out a category from a name, a photograph, or a voice, and then report it as the person’s own. A study of how employers respond to names, however, needs such a judgment. In that case, call it “perceived race” or “perceived gender”, and say who judged it.

The choices differ between countries and change over time. In March 2024, the US government replaced two separate questions about race and ethnicity with one question that has seven categories and lets a person choose more than one ([Office of Management and Budget 2024](#ref-omb2024spd15)). “Hispanic or Latino” used to be an ethnicity in that standard, and “Middle Eastern or North African” was not a category of its own. So give the country, the year, and the name of any standard that you used.

With data that someone else collected, you may not know all of these facts. Say which ones are unknown, and what you cannot conclude without them.

> **NOTE:**
>
> **Example 2 (Reporting a category of unknown origin)**  
>
> The [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html) in the R package MASS describe 189 births at a hospital in Springfield, Massachusetts, in 1986. Their documentation describes one column as “mother’s race (1 = white, 2 = black, 3 = other)”.
>
> > ❌ Mothers self-reported their race.
> >
> > ✅ We report each mother’s race to describe the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). The data put each mother in one of three groups: “black”, “white”, or “other”. The R documentation does not say who chose the group, which choices the hospital’s form offered, or whether a mother could choose more than one. So we cannot say whether a group is the mother’s own answer. The data have no variable for ethnicity, and the documentation does not say why.
>
> The ❌ version states a fact that the documentation does not give.

# 2 Word the description

## 2.1 Name every group

Readers should be able to tell who is in each group that a paper counts:

- **Say who is in “other”.** List the groups that it combines. If you can, give the count of each one. The AMA says that the word “other” is “uninformative and may be considered pejorative” ([Flanagin et al. 2021](#ref-flanagin2021race)).
- **Keep “unknown” separate.** A person who gave no answer does not belong in “other”.
- **Compare named groups.** “Non-White” puts people with little in common into one group, and it defines them by what they are not. The AMA advises against the word and against comparing White people with everyone else ([Flanagin et al. 2021](#ref-flanagin2021race)). If you have a reason to make that comparison anyway, give the reason, and list the groups that you combined.
- **Count people who chose several categories.** Show them as groups of their own, such as “Black and White”, or say that the groups overlap. The [Defining a group variable from several attributes](../chapters/notation.llms.md#defining-a-group-variable-from-several-attributes) section gives both methods.
- **Be as specific as the data allow.** “Puerto Rican” says more than “Hispanic”. Do not guess a specific group from a broad one.

The AMA asks authors to list racial and ethnic groups in alphabetical order, in tables and in the text ([Flanagin et al. 2021](#ref-flanagin2021race)). Do the same for groups by sex or gender. Put “other” and “unknown” at the end ([JAMA Network, n.d.](#ref-jama2026inclusive)). This order is an exception to this guide’s rule to [order the rows of a table by its numbers](../chapters/figures-and-tables.llms.md#comparable-numbers), because it does not rank people by the size of their group or by their results. Keep ordered categories, such as age bands, in their own order.

A count of one or two people can let a reader identify them. Follow the rules of your ethics board or your data provider for small counts. If you hide a count, say that you hid it and why, so that nobody reads the gap as zero. Check that a reader cannot work out the hidden count by subtracting the other counts from the total. If you combine small groups instead, name each one in a note.

> **NOTE:**
>
> **Example 3 (Rows for race in a table of participants)**  
>
> These rows describe the 189 mothers in the [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html).
>
> > ❌ White, 96 (51%); non-White, 93 (49%)
> >
> > ✅ Black, 26 (14%); White, 96 (51%); other, 67 (35%)
> >
> > *Table note:* Race is the category that the data record. The R documentation does not say which groups “other” contains.
>
> The ❌ rows hide a group that the data name. The ✅ rows keep “other”, because the data give nothing better, and the note says what is unknown about it.

## 2.2 Use words that describe people

Describe participants as people, not as labels:

- **Use a group’s name as an adjective.** Write “Black patients”, not “Blacks”, and “White students”, not “Whites” ([Flanagin et al. 2021](#ref-flanagin2021race)). For the same reason, do not call people “females” or “males”. Write “female participants” if you recorded sex, or “women” if you recorded gender.
- **Write “race and ethnicity”**, not “race/ethnicity”. The AMA stopped recommending the slash because the two words name separate characteristics, and each of them covers many groups ([Flanagin et al. 2021](#ref-flanagin2021race)).
- **Write “White”, not “Caucasian”.** The APA says that “Caucasian” has racist origins ([American Psychological Association 2025](#ref-apa2025inclusive)).
- **Do not call people “minorities” or “a minority”.** Name the groups that you mean ([American Psychological Association 2023](#ref-apa2023jarsrec); [JAMA Network, n.d.](#ref-jama2026inclusive)).
- **Use the words that participants use for themselves**, if you know them ([American Psychological Association 2023](#ref-apa2023jarsrec)). If they chose a category on a form, keep the category’s name, as the [State your choice when guides disagree about a term](#disputed-terms) section says. Do not swap one group’s name for another. The AMA warns that “Black” and “African American” are not interchangeable ([Flanagin et al. 2021](#ref-flanagin2021race)): some Black people are not African American.

These rules can conflict with the words in a dataset or an older paper. If a source uses a word that you would not, quote the source’s word once, in the Methods, and say which word you use in its place. Change only the word, never who is in the group.

> **NOTE:**
>
> **Example 4 (Describing groups with adjectives)**  
>
> Both sentences describe the mothers in the [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html).
>
> > ❌ The [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) included 26 Blacks and 96 Caucasians.
> >
> > ✅ The sample included 26 Black mothers, 96 White mothers, and 67 mothers whose race the data record as “other”.
>
> The ❌ sentence uses the names of groups as nouns, and it leaves out 67 of the 189 mothers.

## 2.3 State your choice when guides disagree about a term

For some words, careful guides give different advice, and the people whom a word describes do not all prefer the same one. Two examples were still in dispute when this section was written, in January 2027.

- **Capital letters:** The AMA and the APA capitalize both “Black” and “White” as names of groups ([Flanagin et al. 2021](#ref-flanagin2021race); [American Psychological Association 2025](#ref-apa2025inclusive)). Both allow exceptions. For example, the APA says that a lowercase “white” can suit a discussion of systemic racism ([American Psychological Association 2023](#ref-apa2023jarsrec)). The Associated Press writes for news readers, not for scientists. It capitalizes “Black” but not “white”. It says that White people generally do not share one history and culture, or the experience of discrimination because of skin color. It adds that white supremacists capitalize “white”, so a news agency that did the same could seem to support their beliefs ([The Associated Press 2020](#ref-ap2020white)).
- **“Latino”, “Latina”, “Latine”, and “Latinx”:** “Latinx” and “Latine” avoid the masculine and feminine endings of Spanish. The AMA accepts both, and tells editors not to change “Latino” or “Latina” to either one automatically ([Flanagin et al. 2021](#ref-flanagin2021race)). The APA says that “Latine” suits Spanish better than “Latinx” ([American Psychological Association 2023](#ref-apa2023jarsrec)). Few of the people described use “Latinx”: in a 2023 survey of 5,078 Hispanic adults in the United States, 4% said that they used it for themselves ([Pew Research Center 2024](#ref-pew2024latinx)).

To choose a word:

1.  Keep the name of a recorded category, unless it is a word that the guides agree to avoid, such as “Caucasian”. If the form offered “Hispanic or Latino”, do not report the answers as “Latinx”.
2.  For spelling, capital letters, and words that are not recorded categories, follow your journal.
3.  If the journal says nothing, use the word that the participants use for themselves.
4.  If you do not know their word, follow one published guide throughout the paper.

Say in the Methods which choice you made and why. The reader can then tell a choice of words from a fact about the participants.

> **NOTE:**
>
> **Example 5 (Stating a choice about capital letters)**  
>
> The documentation of the [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html) writes “white” and “black” in lowercase.
>
> > ❌ We use the correct words, “Black” and “White”.
> >
> > ✅ The data name the groups “black”, “white”, and “other”. We capitalize “Black” and “White”, as the *AMA Manual of Style* does.
>
> The ❌ sentence hides that guides disagree, and it does not say what the data call the groups.

# 3 Explain differences between groups without assuming a biological cause

Race and ethnicity are social categories, not biological ones, and the ICMJE asks authors to interpret results about them in that context ([2026](#ref-icmje2026recommendations)). A difference between racial groups shows that the groups differ. It does not show why.

When you report such a difference:

- **Name the causes that you could not study.** Income, access to health care, and discrimination can all differ between groups. Say which of them the data record and which they do not.
- **Do not use race or ethnicity in place of another variable.** For a question about income, measure income. For a question about genetic ancestry, measure ancestry. The Nature Portfolio journals ask authors to keep race and ethnicity separate from both ([Nature Portfolio, n.d.](#ref-nature2026ethics)). If the data hold only race or ethnicity, say so as a limitation.
- **Say why you chose the [reference group](https://morrison-lab.github.io/sds/categorical-tests.html#def-reference-group).** In a comparison of groups, the reference group is the one that you compare the others with. Give the reason for the choice, such as the size of the group. Do not call the reference group “normal” or “the standard”.
- **Keep causal words out of the sentence**, as the [State a causal aim as causal](../chapters/manuscript-submission.llms.md#causal-claims) section explains.

For sex and gender, a difference can have biological causes, social causes, or both. Say whether your data can separate the biological causes from the social ones.

> **NOTE:**
>
> **Example 6 (Reporting a difference in birth weight)**  
>
> These sentences report one comparison in the [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html).
>
> > ❌ Black race reduced birth weight by 383 g.
> >
> > ✅ Babies of mothers recorded as Black weighed 383 g less on average (95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), 90 to 676) than babies of mothers recorded as White, the largest group in the data. The data do not record the mothers’ income, insurance, or experience of discrimination, so we cannot say whether any of these factors explains the difference.
>
> The ❌ sentence makes race itself the cause. The ✅ version gives the size of the difference and its uncertainty, says why White mothers are the [reference group](https://morrison-lab.github.io/sds/categorical-tests.html#def-reference-group), and names possible causes that the data do not record.

Back to top

## References

American Psychological Association. 2023. *Race, Ethnicity, and Culture Reporting Standards (JARS–REC): Executive Summary*. <https://apastyle.apa.org/jars/race-ethnicity-culture-executive-summary.pdf>.

American Psychological Association. 2025. *Brief Guide to Bias-Free and Inclusive Language*. APA Style handout, updated June 25, 2025. <https://apastyle.apa.org/instructional-aids/inclusive-language.pdf>.

Executive Office of the President. 2025. *Executive Order 14168: Defending Women from Gender Ideology Extremism and Restoring Biological Truth to the Federal Government*. 90 Federal Register 8615, Section 3(e). <https://www.federalregister.gov/documents/2025/01/30/2025-02090/defending-women-from-gender-ideology-extremism-and-restoring-biological-truth-to-the-federal>.

Flanagin, Annette, Tracy Frey, Stacy L. Christiansen, and AMA Manual of Style Committee. 2021. “Updated Guidance on the Reporting of Race and Ethnicity in Medical and Science Journals.” *JAMA* 326 (7): 621–27. <https://doi.org/10.1001/jama.2021.13304>.

Heidari, Shirin, Thomas F. Babor, Paola De Castro, Sera Tort, and Mirjam Curno. 2016. “Sex and Gender Equity in Research: Rationale for the SAGER Guidelines and Recommended Use.” *Research Integrity and Peer Review* 1: 2. <https://doi.org/10.1186/s41073-016-0007-6>.

International Committee of Medical Journal Editors. 2026. *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals*. Updated January 2026. <https://www.icmje.org/recommendations/>.

JAMA Network. n.d. *Inclusive Language*. Web page. <https://jamanetwork.com/pages/inclusive-language>.

National Academies of Sciences, Engineering, and Medicine. 2022. *Measuring Sex, Gender Identity, and Sexual Orientation*. The National Academies Press. <https://doi.org/10.17226/26424>.

Nature Portfolio. n.d. *Ethics and Biosecurity*. Editorial policies, web page. <https://www.nature.com/nature-portfolio/editorial-policies/ethics-and-biosecurity>.

Office of Management and Budget. 2024. *Revisions to OMB’s Statistical Policy Directive No. 15: Standards for Maintaining, Collecting, and Presenting Federal Data on Race and Ethnicity*. 89 Federal Register 22182. <https://www.federalregister.gov/documents/2024/03/29/2024-06469/revisions-to-ombs-statistical-policy-directive-no-15-standards-for-maintaining-collecting-and>.

Pew Research Center. 2024. *Latinx Awareness Has Doubled Among U.S. Hispanics Since 2019, but Only 4% Use It*. <https://www.pewresearch.org/race-and-ethnicity/2024/09/12/latinx-awareness-has-doubled-among-u-s-hispanics-since-2019-but-only-4-percent-use-it/>.

The Associated Press. 2020. *Why We Will Lowercase White*. AP Stylebook blog post. <https://www.apstylebook.com/blog_posts/16>.
