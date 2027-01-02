# Writing survey questions

Code

Published

Last modified: 2027-01-02 03:28:26 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A survey question asks for one fact or one opinion from people whom its writer will mostly never meet. The people who answer a survey are its respondents. Most respondents read or hear each question once, and they often have nobody to ask what it means. If they understand a question differently from its writer, their answers measure the wrong quantity, and no later analysis can show what they would have said to a clearer question.

The rules below hold for questions on paper, on a screen, and from an interviewer. They do not say how to choose the respondents, or how to build a score from several questions. Questions about race, ethnicity, sex, and gender have rules of their own, which depend on the country and the purpose of the survey. Ask your ethics board and your funder which rules apply before you write such a question. Guides and the rules for official forms disagree about [which questions to ask about sex and gender](../chapters/study-participants.llms.md#sex-and-gender). When you report answers about race, ethnicity, sex, or gender, follow the advice on [describing study participants](../chapters/study-participants.llms.md).

Much of the advice comes from three reviews or guides and from two reports on testing draft questions with respondents:

- a catalog of 48 ways in which a questionnaire can go wrong ([Choi and Pak 2005](#ref-choi2005catalog));
- a guide to developing questionnaires for research on medical education ([Artino et al. 2014](#ref-artino2014questionnaires));
- a review of 20 experiments on questions that ask for agreement ([Dykema et al. 2022](#ref-dykema2022agree));
- a report on testing questions about menstrual cycles ([Mahalingaiah et al. 2020](#ref-mahalingaiah2020cognitive));
- a report on testing questions about child development in six countries ([Cappa et al. 2021](#ref-cappa2021ecdi)).

The quoted questions come from real surveys and from these publications. Each one has its source beside it. Where a question is ours, the text says so.

# 1 Decide what to ask

## 1.1 Ask only what respondents can answer

To answer a question, a respondent takes four steps ([Artino et al. 2014](#ref-artino2014questionnaires), Step 6; [Cappa et al. 2021](#ref-cappa2021ecdi)):

1.  Understand the question.
2.  Remember the facts.
3.  Decide what counts, or form an opinion.
4.  Match the answer to one of the choices.

A question can go wrong at each step.

Before you word a question, settle four matters:

- **Its use.** Name the table, the figure, or the analysis that will use the answers. If you cannot name one, leave the question out.
- **Its subject.** Ask about what people do if you study what they do, and about what they think if you study what they think. In one survey, 96% of respondents answered “yes” to “Do you think that it is a good idea to have everyone’s chest regularly checked by X-ray?”, but 54% answered “yes” to “Have you ever had yours checked?” (as reported by Choi and Pak ([2005](#ref-choi2005catalog))).
- **What respondents know.** Ask for facts that they have already seen or learned, in the units that they use. In a test of questions about young children, some parents answered that their child could pick up a small object with a finger and a thumb, although they had never seen the child do so ([Cappa et al. 2021](#ref-cappa2021ecdi)).
- **How far back they remember.** The US National Health Interview Survey asked about injuries in the last three months. For each week, people reported 8% fewer injuries from 6 to 13 weeks before the interview than from the 5 weeks before it. For bruises and other surface injuries, the count was 24% lower. For fractures, the two counts were similar ([Warner et al. 2005](#ref-warner2005recall), Abstract). So ask about a shorter time for small injuries than for serious ones.

> **NOTE:**
>
> **Example 1 (Asking for a size that respondents do not know)**  
>
> Researchers tested this question on six women ([Mahalingaiah et al. 2020](#ref-mahalingaiah2020cognitive), example 10):
>
> > ❌ What is your waist size? Please select if you are responding in inches or centimeters. If you are unsure please take your best guess.
>
> One woman answered it. The others said that they did not know their waist size, and offered the size of their pants instead. The researchers deleted the question.
>
> If a study needs this number, have the staff measure each person, or send a tape measure with instructions. No wording can obtain a number that the respondent does not have.

## 1.2 Ask one question at a time

Two questions joined into one have two answers, but the respondent can give only one.

> **NOTE:**
>
> **Definition 1 (Double-barreled question)**  
>
> A **double-barreled question** is a question that asks about two or more matters but allows only one answer ([Choi and Pak 2005](#ref-choi2005catalog); [Wikipedia contributors 2027b](#ref-wikipedia_double_barreled_question); [Wiktionary contributors 2027a](#ref-wiktionary_double_barreled_question)).

> **NOTE:**
>
> **Example 2 (Asking about two groups of staff)**  
>
> Artino et al. ([2014](#ref-artino2014questionnaires), table 2) compare these questions:
>
> > ❌ How often do you talk to your nurses and administrative staff when you have a problem?
> >
> > ✅ How often do you talk to your nurses when you have a problem?
> >
> > ✅ How often do you talk to your administrative staff when you have a problem?
>
> A person who often talks to the nurses but rarely to the administrative staff has no true answer to the ❌ question. Ask the ✅ questions only of people who have had a problem.

To test a question, try to answer one part of it “yes” and another part “no”, or one part “often” and another part “never”. If a real person could do that, split the question.

The word “and” is the easiest sign to find. Look for three others too:

- **A reason inside an opinion.** The US General Social Survey asked people how far they agreed that “Because of past discrimination, employers should make special efforts to hire and promote qualified women” ([Dykema et al. 2022](#ref-dykema2022agree)). Someone may favor the efforts for another reason.
- **A condition inside a yes-or-no question.** A “no” to “Is your work made more difficult because you are expecting a baby?” can mean that the person is not expecting a baby, or that the work is no harder ([Choi and Pak 2005](#ref-choi2005catalog)). Ask about the condition first. Then ask the second question only of the people whom it fits.
- **Two time frames.** One draft asked, “In the past couple of years, has there ever been a time when your menstrual period was NOT regular or predictable for more than a 3-month window of time?” Each respondent seemed to answer about one time frame or the other, so the researchers removed the first one ([Mahalingaiah et al. 2020](#ref-mahalingaiah2020cognitive), example 2).

A question may still list several items when one answer about the whole list is all that you need. Say so with “any of these”. Our example is “In the last 7 days, have you had any of these: a fever, a cough, or a sore throat?”

# 2 Word the question

## 2.1 Use words that every respondent knows

Write for the respondent who finds reading hardest, not for your colleagues. Check five features of each question:

- **Technical words.** Replace each one with the words that respondents use:

  > ❌ What was your age at menarche?
  >
  > ✅ What was your age when your menstrual periods started?

  Both questions are from Choi and Pak ([2005](#ref-choi2005catalog)).

- **Vague words.** In one test, some people took “often” to mean several times a week, and others took it to mean every time ([Cappa et al. 2021](#ref-cappa2021ecdi)). Ask for a number, or give choices that state one.

- **Abbreviations and symbols.** Write “pounds”, not “lbs.”, and “more than”, not “\>”. In a test on six women, one did not know “lbs.”, and several had to stop to work out which symbol meant “more” ([Mahalingaiah et al. 2020](#ref-mahalingaiah2020cognitive), example 7).

- **Negative wording.** If a person has to say “yes” to mean “no”, reword the question ([Artino et al. 2014](#ref-artino2014questionnaires), table 2). Our example is “Did you not take your medicine yesterday?”, where “yes” can mean that the person did not take it. Ask “Did you take your medicine yesterday?” instead.

- **Length.** Almost all the mothers in one test, including those with a college education, had trouble with this question ([Cappa et al. 2021](#ref-cappa2021ecdi)): “Can (name) easily switch back and forth between activities such as going back to a game or playing with a toy after being interrupted?”

Put each instruction and each definition before the question, because many people stop reading at the question mark.

> **NOTE:**
>
> **Example 3 (Moving an instruction to the front)**  
>
> Spotting is bleeding that is much lighter than a period. The first draft of a question explained what to do about spotting after the question mark ([Mahalingaiah et al. 2020](#ref-mahalingaiah2020cognitive), example 3):
>
> > ❌ In the last year, when you had your period, about how many days did it usually last? Please only count the days when you were bleeding, not when you were spotting.
> >
> > ✅ Now we want to know about how long your period usually lasts. Counting only the days when you were bleeding and not when you were spotting, in the last year about how many days did your period usually last?
>
> Several women did not notice the last sentence of the ❌ version, and were unsure whether to count the days of spotting. The researchers wrote the ✅ version in response.

## 2.2 Do not suggest an answer

Word each question so that a respondent cannot tell which answer you hope for.

> **NOTE:**
>
> **Definition 2 (Leading question)**  
>
> A **leading question** is a question whose wording suggests a particular answer ([Choi and Pak 2005](#ref-choi2005catalog); [Wikipedia contributors 2027c](#ref-wikipedia_leading_question); [Wiktionary contributors 2027b](#ref-wiktionary_leading_question)).

> **NOTE:**
>
> **Example 4 (Asking about exercise without steering the answer)**  
>
> Choi and Pak ([2005](#ref-choi2005catalog)) quote the ❌ question, and note that it will probably make people think only of cycling. The ✅ version is ours:
>
> > ❌ Do you do physical exercise, such as cycling?
> >
> > ✅ The next question is about physical exercise. Count any activity that makes you breathe harder than usual, whether you do it at work, at home, or for sport. In the last 7 days, on how many days did you do physical exercise?

Check for four ways to suggest an answer:

- **Opening with “Don’t you”.** Choi and Pak ([2005](#ref-choi2005catalog)) say that “Don’t you agree that” leads people to answer “no”.
- **Naming one side.** If people can be for or against a plan, name both sides, as in our example “Do you support or oppose the new clinic hours?” A question about an amount needs no second side when its choices start at “not at all”, “none”, or “never”, or when it asks for a number.
- **Using a word that carries approval or blame.** In one US survey, 23% of the public said that the country spent too little on “welfare”, but 64% said that it spent too little on “assistance to the poor”. The two names were meant to describe the same policy. (We read about this survey in Magelssen et al. ([2016](#ref-magelssen2016wording)), not in its own report.) If no name is neutral, describe what the policy does.
- **Giving one example.** One example narrows the question to that example. If respondents need examples to understand a question, give several that differ, and say that others count. Then [test them](#try-the-questions), because examples that help some people can mislead others ([Cappa et al. 2021](#ref-cappa2021ecdi)).

# 3 Write the answer choices

## 3.1 Ask for an amount, not for agreement

Many surveys print a sentence and ask how strongly people agree with it. Ask instead for the amount that the sentence is about: how much, how often, how important, or how satisfied.

> **NOTE:**
>
> **Example 5 (Asking how much people trust administrators)**  
>
> Dykema et al. ([2022](#ref-dykema2022agree), table 3) quote the ❌ question from the US General Social Survey, and rewrite it as the ✅ question:
>
> > ❌ Most government administrators can be trusted to do what is best for the country. Do you strongly agree, agree, neither agree nor disagree, disagree, or strongly disagree?
> >
> > ✅ How much can we trust government administrators to do what is best for the country: not at all, a little, some, quite a bit, or a great deal?
>
> Someone who trusts no administrators would disagree with the ❌ sentence, and so would someone who trusts half of them. The ✅ question gives those two people different answers.

Questions that ask for agreement have two more faults:

- Some people tend to agree with a sentence, whatever it says ([Artino et al. 2014](#ref-artino2014questionnaires), table 2).
- Many people who choose “neither agree nor disagree” have no opinion, so that choice mixes them with people whose opinion lies in the middle ([Dykema et al. 2022](#ref-dykema2022agree)).

The [evidence](../chapters/citations-evidence.llms.md#def-evidence) favors asking for the amount, but it is not all on one side. Dykema et al. ([2022](#ref-dykema2022agree)) found 20 experiments that compared the two forms. In three of them, answers about the amount were closer to what the question was meant to measure. Six found no consistent difference, and none found that answers about agreement were closer. Nine experiments measured how consistent the answers were: five favored the amount, two favored agreement, and two found no difference. The authors recommend asking for the amount for most purposes.

Build the choices in three steps:

1.  Name the amount in the question. Match the choices to it, as in “How important is it?” with choices from “not at all important” to “extremely important”.
2.  Order the choices from the least to the most, or from the most negative to the most positive.
3.  Use about five choices, and label each one in words. Fewer than five can make the answers less consistent, and more than seven to nine seldom helps ([Artino et al. 2014](#ref-artino2014questionnaires), table 2).

Agreement may be the better choice in two cases:

- You need to compare your answers with earlier answers to the same sentence. The section on [keeping the wording the same](#same-wording-and-order) says how to weigh that need.
- The sentence says what people should do. People may find agreement easier to apply to such a sentence, although Dykema et al. ([2022](#ref-dykema2022agree)) leave that question to future research.

## 3.2 Give every answer exactly one place

For each true answer that a respondent could have, there should be one choice that fits it, and only one.

> **NOTE:**
>
> **Example 6 (Defining how often a person exercises)**  
>
> Choi and Pak ([2005](#ref-choi2005catalog)) give the ❌ choices. We adapted the ✅ choices from theirs:
>
> > ❌ How often do you exercise?
> >
> > - Regularly
> > - Occasionally
> >
> > ✅ How often do you exercise?
> >
> > - Never
> > - Less than once a week
> > - Once a week
> > - Twice a week or more often
>
> A person who exercises every Sunday could choose either of the ❌ answers. Only one of the ✅ answers fits that person.

Before you accept a list of choices, make six checks:

- **Every answer has a place.** Include “none” or “never” where it can be true. Parents in one test could answer only “yes” or “no” when asked whether their child was ever too sick to play. Some parents whose child had been ill now and then answered “no”, because “yes” seemed to say that the child was sickly ([Cappa et al. 2021](#ref-cappa2021ecdi)). A choice such as “on a few days in the last month” would have given them a place.
- **No gaps.** The choices “once per month” and “once per week” leave no place for twice a month ([Choi and Pak 2005](#ref-choi2005catalog)).
- **No overlaps.** The choices “5 or less” and “5-25” both fit a person who smokes 5 cigarettes a day ([Choi and Pak 2005](#ref-choi2005catalog)).
- **Amounts are defined.** Write “twice a week or more often”, not “regularly”. Words such as “sometimes” will do only when people cannot count, as with a child’s moods.
- **People who cannot answer have a place.** Offer “I don’t know” for a fact that some people may not know, “does not apply” for a question that may not fit everyone, and “no opinion” for a topic that some people may not have thought about. Keep these choices apart from the middle of a scale.
- **Several true answers are allowed for.** If more than one choice can be true, say “Choose all that apply” before the question.

If respondents know the number, such as how many children they have, ask for it, and leave out the choices. You can group the numbers later, but you cannot recover a number from a group such as “3 or more” ([Choi and Pak 2005](#ref-choi2005catalog)). Offer groups if people might refuse to give the number, as with income.

# 4 Test, compare, and report the questions

## 4.1 Try the questions on people like your respondents

You know what your question means, so you can miss the places where others misread it. Ask other people to answer it aloud.

> **NOTE:**
>
> **Definition 3 (Cognitive interview)**  
>
> A **cognitive interview** is an interview in which a person answers a draft survey question and tells the interviewer how they understood it and how they arrived at the answer ([Cappa et al. 2021](#ref-cappa2021ecdi); [Wikipedia contributors 2027a](#ref-wikipedia_cognitive_pretesting)).

> **NOTE:**
>
> **Example 7 (Finding a second meaning of a word)**  
>
> Researchers tested this question about children aged two to four in [cognitive interview](#def-cognitive-interview)s in several languages ([Cappa et al. 2021](#ref-cappa2021ecdi)):
>
> > Does (name) get distracted easily?
>
> The Spanish word for “distracted” has a second meaning. Some mothers took the question to ask whether many different activities interested the child. The researchers found no wording that solved the problem, and dropped the question.

Test the questions in this order:

1.  Write down what you mean each question to ask.
2.  Find people from the [population](../chapters/defining-terms.llms.md#def-population) that you will survey, including people who differ in education and in language. Ten to thirty is usual, and five or six may be enough for a small project ([Artino et al. 2014](#ref-artino2014questionnaires), Step 6).
3.  Ask each person to answer the question. Then ask “Can you restate the question in your own words?” and “How did you arrive at that answer?” ([Artino et al. 2014](#ref-artino2014questionnaires), table 4).
4.  Compare what they say with what you wrote down in step 1. Change the question if the two differ, or delete it.
5.  Test each changed question on new people.
6.  Give the whole survey to a small group, in the form that you will use. Look for questions that people skip, questions that nearly everyone answers the same way, and instructions that send people to the wrong question.

Test a question that you borrow or translate, too. A published question may have worked for the people who answered it then, and still fail for yours.

## 4.2 Keep the wording and the order the same when you compare answers

When you compare the answers of two groups, or of two years, a difference in the questions can look like a difference in the people. So give both groups the same words, the same choices, and the same order.

The order matters because an earlier question can change the answer to a later one. In an experiment in Norway, 3,050 people rated proposals about assisted dying from 1 (strongly disagree) to 5 (strongly agree). The questionnaires were assigned at random. The mean rating of one proposal was 3.03 when the less controversial proposals came first, and 3.47 when the most controversial ones came first ([Magelssen et al. 2016](#ref-magelssen2016wording), table 4). Only 13.5% of the people who were invited responded, so the ratings may not describe all Norwegians, but the random assignment makes the comparison of the two orders fair.

> **NOTE:**
>
> **Example 8 (Comparing health in two years)**  
>
> Choi and Pak ([2005](#ref-choi2005catalog)) quote a question that the US National Health Interview Survey asked in two forms:
>
> > **1985:** Compared to other persons your age, would you say your health is excellent, good, fair, or poor?
> >
> > **1995:** Would you say your health in general is excellent, very good, good, fair, or poor?
>
> The plans below are ours:
>
> > ❌ Compare the [percentage](https://morrison-lab.github.io/mds/algebra-basics.html#def-percent) who answered “good” in 1985 with the percentage in 1995.
> >
> > ✅ In 1995, assign each person at random to one of the two questions. Compare 1985 with the people who got the 1985 question.
>
> Under the ❌ plan, the percentage could fall even if nobody’s health changed, because “very good” became a choice.

Three cases need a decision:

- **You want to improve a question that others have used.** Decide whether the comparison or the better question matters more to your study. If you need both, assign each version to part of the respondents at random. Say in the Methods what you chose, and why.
- **You want to balance the effects of order.** Assign the order at random in every group that you compare, and record which order each person got.
- **A question may embarrass or upset people.** Put it near the end, so that it does not affect the answers to the others ([Choi and Pak 2005](#ref-choi2005catalog)). If you must match an earlier survey, keep the place that the question had there.

## 4.3 Report the exact questions

A reader cannot judge an answer without the question. Give these facts in the Methods or the supplement:

- the exact words of each question, with its introduction and its choices;
- the order of the questions;
- the language, the dates, and whether people answered on paper, on a screen, or to an interviewer;
- the source of each question that you borrowed, and every change that you made to it;
- how you tested the questions, and what you changed;
- how many people you invited, and how many answered each question.

Beside each finding, quote the question. Report what people said, not what you conclude about them.

> **NOTE:**
>
> **Example 9 (Reporting an answer about smoking)**  
>
> The [`survey` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/survey.html) in the R package MASS hold the answers of 237 statistics students at the University of Adelaide.
>
> > ❌ Of the students, 80% do not smoke.
> >
> > ✅ Of the 236 students with a recorded answer about smoking, 189 (80%) are recorded as “Never”. The other categories are “Occas” (occasionally), “Regul” (regularly), and “Heavy”. The documentation does not quote the question, and it does not say how much smoking each category covers. One student has no recorded answer.
>
> The ❌ version turns an answer into a fact about the students. The ✅ version tells the reader what was recorded and what is unknown.

Back to top

## References

Artino, Anthony R., Jeffrey S. La Rochelle, Kent J. Dezee, and Hunter Gehlbach. 2014. “Developing Questionnaires for Educational Research: AMEE Guide No. 87.” *Medical Teacher* 36 (6): 463–74. <https://doi.org/10.3109/0142159X.2014.889814>.

Cappa, Claudia, Nicole Petrowski, Elga Filipa De Castro, et al. 2021. “Identifying and Minimizing Errors in the Measurement of Early Childhood Development: Lessons Learned from the Cognitive Testing of the ECDI2030.” *International Journal of Environmental Research and Public Health* 18 (22): 12181. <https://doi.org/10.3390/ijerph182212181>.

Choi, Bernard C. K., and Anita W. P. Pak. 2005. “A Catalog of Biases in Questionnaires.” *Preventing Chronic Disease* 2 (1): A13. <https://pmc.ncbi.nlm.nih.gov/articles/PMC1323316/>.

Dykema, Jennifer, Nora Cate Schaeffer, Dana Garbarski, Nadia Assad, and Steven Blixt. 2022. “Towards a Reconsideration of the Use of Agree-Disagree Questions in Measuring Subjective Evaluations.” *Research in Social and Administrative Pharmacy* 18 (2): 2335–44. <https://doi.org/10.1016/j.sapharm.2021.06.014>.

Magelssen, Morten, Magne Supphellen, Per Nortvedt, and Lars Johan Materstvedt. 2016. “Attitudes Towards Assisted Dying Are Influenced by Question Wording and Order: A Survey Experiment.” *BMC Medical Ethics* 17: 24. <https://doi.org/10.1186/s12910-016-0107-3>.

Mahalingaiah, Shruthi, Carol Cosenza, J. Jojo Cheng, Erika Rodriguez, and Ann Aschengrau. 2020. “Cognitive Testing of a Survey Instrument for Self-Assessed Menstrual Cycle Characteristics and Androgen Excess.” *Fertility Research and Practice* 6: 19. <https://doi.org/10.1186/s40738-020-00088-x>.

Warner, M., N. Schenker, M. A. Heinen, and L. A. Fingerhut. 2005. “The Effects of Recall on Reporting Injury and Poisoning Episodes in the National Health Interview Survey.” *Injury Prevention* 11 (5): 282–87. <https://doi.org/10.1136/ip.2004.006965>.

Wikipedia contributors. 2027a. *Cognitive Pretesting — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Cognitive_pretesting>.

Wikipedia contributors. 2027b. *Double-Barreled Question — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Double-barreled_question>.

Wikipedia contributors. 2027c. *Leading Question — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Leading_question>.

Wiktionary contributors. 2027a. *Double-Barreled Question — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/double-barreled_question>.

Wiktionary contributors. 2027b. *Leading Question — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/leading_question>.
