# Writing to clarify your thinking

Code

Published

Last modified: 2027-01-02 00:35:13 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Writing helps you find out what you think, as well as report what you already know. For further reading, see the section [Writing to clarify your thinking](https://ucd-serg.github.io/lab-manual/writing.html#writing-to-clarify-your-thinking) in the UCD-SERG lab manual.

# 1 Write the question down first

When a question or idea comes up, write it down right away, before you search for an answer or ask anyone. Writing it down does three things:

- It organizes your thoughts and shows you what you need to know.
- It forces you to state the problem precisely.
- It often leads you to the answer.

Leslie Lamport, a computer scientist who won the Turing Award, argues that a person who thinks without writing only thinks that they are thinking ([Lamport 2019](#ref-lamport2019think)). If you cannot write an idea down clearly, you probably do not understand it yet.

# 2 Send a written question

Once the question is on the page, you can send it to a collaborator, mentor, or forum. A written question lets the reader answer without a meeting to recover the context.

A good written question has four parts:

- the goal that you are working toward;
- what you did, with the code, data, or equation that you used;
- what you expected and what happened instead;
- what you have already tried.

Writing out these four parts often settles the question before you send it. When the question stays open, the reader has what they need to answer it.

A question about a program that went wrong needs more than these four parts. The [Report a problem with what a reader needs to reproduce it](../chapters/software-text.llms.md#report-a-problem) section lists the other facts to give.

# 3 Write while you read

Highlighting alone is a weak way to learn from a paper: a review of ten study techniques gave highlighting its lowest rating for helping students learn ([Dunlosky et al. 2013](#ref-dunlosky2013)). Writing a summary got the same low rating. Practice testing, which includes writing down what you remember without looking, was one of two techniques with the highest rating. So use marks to find passages again, and write from memory to test what you understood.

While you read, decide what role each passage plays before you mark it. One color system for highlighting gives each role its own color ([LearnChangeDo 2024](#ref-learnchangedo2024highlight)):

- yellow for a fact or a [premise](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-premise) that supports an argument;
- green for a definition or an explanation of a [term](../chapters/defining-terms.llms.md#def-term);
- blue for the main claim, or for advice to do or avoid something;
- pink for an analogy or a framework;
- purple for a quotation from someone else.

The labels matter more than the colors. Naming the role makes you ask what the author is doing. If you reach the end of a paper and have marked nothing as its main claim, you have not found that claim yet.

When you copy a passage into your notes, take two steps while the source is open:

- record the citation and the page number;
- put quotation marks around the copied words.

A copied sentence without quotation marks looks like your own sentence a month later, which is one way that [copied wording](../chapters/quoting-and-crediting.llms.md#trace-every-passage) gets into a draft.

After you read, close the source. Writing from memory is a form of practice testing, while a summary written with the source in view is not. Write down:

- what the source claims;
- what evidence it gives;
- what you would need to know to believe the claim.

Then reopen the source, and correct what you wrote. Each correction shows you something that you had missed or forgotten. The same steps help you [paraphrase a passage](../chapters/quoting-and-crediting.llms.md#paraphrase-in-your-own-structure) in your own sentences.

# 4 Keep writing as the work grows

Apply the same habit to a whole project. Before you run the analysis, draft:

- the aims;
- the methods;
- the expected results.

A draft shows which parts of the plan you cannot yet state clearly, and those parts are where you need to think more.

# 5 Write the analysis plan before you see the outcomes

An analysis plan says how you will analyze the data. It is part of [the draft that you write before the analysis](#keep-writing-as-the-work-grows). Finish it before you see how the outcomes turn out. Once you have seen them, you can no longer tell whether you chose a model for a reason that you had before or because of what it showed.

A guideline for clinical trials lists 55 items for such a plan ([Gamble et al. 2017](#ref-gamble2017guidelines)). For a smaller study, start with these:

- the question, and the quantity that answers it;
- each variable, with its units and how you will code it;
- who is in the analysis, and who you will leave out;
- the model or test;
- what you will do about missing data;
- how you will check the assumptions, and what you will do if one fails;
- which comparisons are the main ones, and which are secondary.

Then give the plan to a colleague. If the colleague could make a choice that you did not expect, the plan is missing a sentence.

> **NOTE:**
>
> **Example 1 (Making an analysis plan specific)**  
>
> Suppose a team will study smoking and birth weight with the variables in the [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html) in the R package MASS.
>
> > ❌ We will use regression to test whether smoking affects birth weight, adjusting for relevant [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate)s.
> >
> > ✅
> >
> > - **Question:** Among mothers of the same age, weight, and race, how does the mean birth weight, in grams, differ between those who smoked during pregnancy and those who did not? We will not claim that smoking causes the difference.
> > - **Births:** We will use every birth in the data. If the birth weight, or the mother’s smoking, age, weight, or race, is missing, we will leave the birth out and report how many we left out.
> > - **Model:** We will fit one [linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) of birth weight on four variables:
> >   - smoking, yes or no;
> >   - age in years, as a straight line;
> >   - weight in pounds at the last menstrual period, as a straight line;
> >   - race, in the three recorded categories.
> > - **Check:** We will plot the [residual](https://morrison-lab.github.io/lds/chapters/first-regression-model.html#def-residual)s against age and against weight. If either plot shows a curve, we will report it, and add the square of that plot’s variable to the model in a secondary analysis.
> > - **Main finding:** the smoking difference from the first model, with its usual 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval). Every other analysis is secondary.
>
> Two people who follow the ❌ plan could choose different covariates, code them differently, and report different answers. Two people who follow the ✅ plan would report the same interval.

Date the plan, and keep it where a reader can check the date. The project’s version history is one such place, and a public registry is another:

> **NOTE:**
>
> **Definition 1 (Preregistration)**  
>
> A **preregistration** is an [analysis plan](#analysis-plan) that its authors file in a public registry, with a date, before they analyze the data ([Wiktionary contributors 2026](#ref-wiktionary_preregistration)).

You will sometimes have to depart from the plan. Do so when you have a good reason, and say in the paper what changed and why. Claesen et al. ([2021](#ref-claesen2021comparing)) compared 27 studies with their [preregistration](#def-preregistration)s. All were published in *Psychological Science* from 2015 to 2017. Two of the studies followed the plan. Of the other 25, one disclosed every departure.

A plan does not make an analysis good, and the evidence that plans change what gets published is mixed. One study compared 193 preregistered psychology studies with 193 similar studies that were not preregistered ([van den Akker et al. 2024](#ref-vandenakker2024preregistration)). The preregistered studies had larger samples (median 216 against 116), but the share of positive findings was about the same, at 69% and 68%. Its introduction describes three earlier comparisons that found fewer positive findings among preregistered studies. The plan still helps you before anyone else reads it, because it makes you decide what you want to know.

# 6 Revise in several passes

Revise a draft more than once, and give each pass one main job. Sommers ([1980](#ref-sommers1980revision)) compared 20 first-year college students with 20 experienced writers. The students mostly changed words. The experienced writers changed the draft at every level, but they looked first for the shape of their argument and worried less about wording until later passes.

This guide suggests working from the largest parts to the smallest, because a sentence that you polish early may be cut later:

1.  **Argument.** Check that the sections lead to your main point in an order that a new reader can follow (see the [Organizing a document](../chapters/organizing-a-document.llms.md) chapter). Move, add, or cut whole sections.
2.  **Paragraphs.** Check that each paragraph makes one point, and cut any point that the argument does not need.
3.  **Sentences.** Check the wording against the chapters on [conciseness](../chapters/conciseness.llms.md), [grammar](../chapters/grammar.llms.md), and [word choice](../chapters/word-choice.llms.md).

If a later pass shows a problem with the argument, go back to the first pass.

The novelist Stephen King leaves the first draft of a book for about six weeks before he rereads it, and aims for a second draft that is 10% shorter ([King 2000](#ref-king2000writing)). A break may help you see your own errors, but the evidence is weak:

- In one study, students missed more errors in their own essays than in unfamiliar essays by others. The authors blamed extreme familiarity with the text ([Daneman and Stainton 1993](#ref-daneman1993generation)).
- Two later experiments found no clear difference between the writer’s own essay and another’s, and a one-week delay did not improve proofreading ([Burgoyne et al. 2023](#ref-burgoyne2023revisiting)).

So take a break if the deadline allows, but do not rely on it. Also ask someone who has not seen the draft to read it, because that reader knows only what the page says.

Back to top

## References

Burgoyne, Alexander P., Sari Saba-Sadiya, Lauren Julius Harris, Mark W. Becker, Jan W. Brascamp, and David Z. Hambrick. 2023. “Revisiting the Self-Generation Effect in Proofreading.” *Psychological Research* 87 (3): 800–815. <https://doi.org/10.1007/s00426-022-01699-3>.

Claesen, Aline, Sara Gomes, Francis Tuerlinckx, and Wolf Vanpaemel. 2021. “Comparing Dream to Reality: An Assessment of Adherence of the First Generation of Preregistered Studies.” *Royal Society Open Science* 8 (10): 211037. <https://doi.org/10.1098/rsos.211037>.

Daneman, Meredyth, and Murray Stainton. 1993. “The Generation Effect in Reading and Proofreading: Is It Easier or Harder to Detect Errors in One’s Own Writing?” *Reading and Writing* 5 (3): 297–313. <https://doi.org/10.1007/BF01027393>.

Dunlosky, John, Katherine A. Rawson, Elizabeth J. Marsh, Mitchell J. Nathan, and Daniel T. Willingham. 2013. “Improving Students’ Learning with Effective Learning Techniques.” *Psychological Science in the Public Interest* 14 (1): 4–58. <https://doi.org/10.1177/1529100612453266>.

Gamble, Carrol, Ashma Krishan, Deborah Stocken, et al. 2017. “Guidelines for the Content of Statistical Analysis Plans in Clinical Trials.” *JAMA* 318 (23): 2337–43. <https://doi.org/10.1001/jama.2017.18556>.

King, Stephen. 2000. *On Writing: A Memoir of the Craft*. Scribner.

Lamport, Leslie. 2019. *Think and Write with Leslie Lamport*. Podcast interview, Mentors.fm. <https://mentors.fm/2019/08/13/think-and-write-with-leslie-lamport/>.

LearnChangeDo. 2024. *The Highlight Color System for Understanding (and Remembering) Everything You Read*. Medium. <https://medium.com/@LearnChangeDo/the-highlight-color-system-for-understanding-and-remembering-everything-you-read-26757dfdaf1c>.

Sommers, Nancy. 1980. “Revision Strategies of Student Writers and Experienced Adult Writers.” *College Composition and Communication* 31 (4): 378–88. <https://doi.org/10.2307/356588>.

van den Akker, Olmo R., Marcel A. L. M. van Assen, Marjan Bakker, Mahmoud Elsherif, Tsz Keung Wong, and Jelte M. Wicherts. 2024. “Preregistration in Practice: A Comparison of Preregistered and Non-Preregistered Studies in Psychology.” *Behavior Research Methods* 56 (6): 5424–33. <https://doi.org/10.3758/s13428-023-02277-0>.

Wiktionary contributors. 2026. *Preregistration — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/preregistration>.
