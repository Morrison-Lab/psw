# Designing assessments

Code

Published

Last modified: 2026-12-31 19:25:54 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

An exam question is technical writing for a reader under time pressure. A student has to understand it on the first reading, and the answer has to show whether the student learned what the course set out to teach. So settle what each question should show before you word it. Most rules in this chapter are about exam questions, and the first three sections apply to projects too, as does the section on [rubrics](#write-grading-rubrics-as-checklists). The [Writing for teaching](../chapters/teaching.llms.md) chapter covers the notes that prepare students for the exam. The [Writing exercises](../chapters/exercises.llms.md) chapter covers the exercises that students practice on.

# 1 State each learning objective as a task

Start an assessment from what the student should be able to do.

> **NOTE:**
>
> **Definition 1 (Learning objective)** A **learning objective** is a description of something that a student should be able to do by the end of a course or lesson ([Wiktionary contributors 2026b](#ref-wiktionary_learning_objective); [Wilson 2019a, chap. 6](#ref-wilson2019teaching)).

> **NOTE:**
>
> **Example 1 (Two objectives for one topic)**  
>
> > ❌ Students will know about [residual plot](https://morrison-lab.github.io/lds/chapters/linear-regression-diagnostics.html#def-residual-plot)s.
> >
> > ✅ Given a [residual plot](https://morrison-lab.github.io/lds/chapters/linear-regression-diagnostics.html#def-residual-plot), students will say without notes whether a straight line fits the data, and name the feature of the plot that shows it.
>
> No one can grade “know about” until a student does something that shows it ([Wilson 2019b](#ref-wilson2019lesson), tip 3), so the ❌ version leaves open what to ask on the exam. The ✅ version names what the student may use, what the student does, and what a correct answer contains.

- Open the objective with a verb for something that you can see and grade, such as “interpret”, “compute”, “sketch”, or “choose”.
- Say what counts as an acceptable performance ([Wilson 2019a, chap. 6](#ref-wilson2019teaching)). In [Example 1](#exm-learning-objective), a “yes” or “no” is not enough, because the answer must also name a feature of the plot.
- Say what the student may use, such as software output, a note sheet, or a calculator.

Wilson ([2019a, chap. 6](#ref-wilson2019teaching)) keeps the name *learning outcome* for what students actually learned. If your course uses that name for its objectives instead, say so once and use the name in one meaning only.

# 2 Draft the final questions before the lesson

Draft the exam or project that ends a unit before you write the unit’s notes. A finished question settles what the objective means, because it shows the exact task that the student has to do. The notes then need only what prepares students for that task ([Wilson 2019b](#ref-wilson2019lesson), tip 3).

1.  State the unit’s [learning objective](#def-learning-objective)s.
2.  Draft at least one exam question or project task for each objective.
3.  Plan short practice exercises that build toward those tasks.
4.  Add only the notes that the practice exercises need.

Wilson ([2019b](#ref-wilson2019lesson), tip 4) suggests a short check of understanding every 10 to 15 minutes of class. Use each check to decide whether to go on or to explain the idea again.

# 3 Match each question to an objective

> **NOTE:**
>
> **Definition 2 (Aligned question)** An assessment question is **aligned** with a course when it asks for a task that a [learning objective](#def-learning-objective) names and that the course let students practice ([Biggs 1996](#ref-biggs1996enhancing)).

> **NOTE:**
>
> **Example 2 (A question on the right topic that tests another skill)**  
>
> One objective asks students to interpret a [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) in the units of the data. The data are the speeds and stopping distances of 50 cars, recorded in the 1920s ([Ezekiel 1930](#ref-ezekiel1930methods)). R includes them as the [`cars` dataset](https://search.r-project.org/R/refmans/datasets/html/cars.html).
>
> > ❌ State the formula for the [least-squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) estimate of the slope.
> >
> > ✅ A line fitted to stopping distance (feet) against speed (miles per hour) has slope 3.93. In one sentence with units, compare the predicted stopping distances of two cars whose speeds differ by 10 miles per hour.
>
> The ❌ version is on the right topic, but it tests whether students memorized a formula. The ✅ version tests the objective: the predicted stopping distance of the faster car is about 39 feet longer.

A question that is not [aligned](#def-aligned-question) grades students on work that the course did not name as an objective or did not let them practice. So compare the kind of work in the question with the kind of work in the objective, not only the topics.

Make a table with one row per [learning objective](#def-learning-objective), and fill it in before you write the exam. [Table 1](#tbl-alignment-plan) shows two rows for a unit on simple [linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression).

| Learning objective | Practice in the course | Exam question |
|----|----|----|
| Interpret a [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) in the units of the data. | Interpret the slope in three examples, each with different units. | Interpret the slope of a line fitted to data not used in class. |
| Say whether a straight line fits the data in a [residual plot](https://morrison-lab.github.io/lds/chapters/linear-regression-diagnostics.html#def-residual-plot), and name the feature that shows it. | Judge four residual plots, one of which shows no problem. | Judge a residual plot not used in class, and name the feature. |

Table 1: Alignment plan for a unit on simple linear regression. Each row follows one learning objective from the practice that students get to the exam question that tests it.

Read the table in both directions.

- **From objective to question**: an objective with no question on any assessment is never tested, so add a question or drop the objective.
- **From question to objective**: a question with no objective tests something the course did not promise, so add the objective and its practice, or cut the question.

# 4 Write each question with its rubric

## 4.1 Ask for one task per question

The [Pair each exercise with its solution](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution) section splits a multipart exercise into separate exercises. An exam question may keep its parts, but give each part one task. A part that asks a student to “fit the model, interpret it, and check its assumptions” earns one score for three skills, so the score does not show which skill the student lacks. Split it into three parts, each with its own points.

- **State the points beside each part**, so students can divide their time.
- **Avoid chains of dependent parts.** When part (b) needs the number from part (a), supply a different number to use in part (b), such as “Suppose instead that the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) is 2.5”. Then one early mistake does not cost the student both parts, and part (b) does not give away the answer to part (a).
- **Say what form the answer takes**, such as one number with its units, one sentence, or a sketch.
- **Write the solution and its rubric with the question.** The [Write grading rubrics as checklists](#write-grading-rubrics-as-checklists) section gives the form.

## 4.2 Write grading rubrics as checklists

Structure the rubric for most STEM questions as a checklist (Ezra, 2026-10-26). A grader then marks each item as earned or not, and the points are the sum of the earned items. A rubric written as a paragraph makes the grader reconstruct the items, and two graders reconstruct different items.

- Write one checklist item per observable criterion, and put its points first.
- Make the points of the items sum to the question’s points, and state that total in the line that introduces the checklist.
- Write each item so that it is either met or not met. Name the answer or the evidence that meets the criterion, as in “cites the gap between training and CV MSE”.
- List an acceptable alternative answer as a sub-bullet without points under the item it also satisfies, so the items still sum to the question’s points. Do not put the alternative in a separate paragraph.
- Keep the rubric in the solution, after the answer, so a course that withholds solutions from students withholds the rubric too.
- Use another structure when a question has no separable criteria, such as a single holistic judgment of a proof’s rigor.
- Turn the rubric of a report or project into a checklist for peer review ([Timbers and Çetinkaya-Rundel 2026](#ref-timbers2026ten), rule 8). Remove the points, and remove any item that gives away an answer. Ask each reviewer to check the items that the draft meets and to write a comment on each item left unchecked. The checklist tells a new reviewer what to look for.

> **NOTE:**
>
> **Example 3 (A rubric as a checklist)**  
>
> > ❌ Grading (6 points): two for $\vec r$, one for $\dprod{\vx}{\vec r} = 0$, three for “orthogonal” with its link to the normal equation.
>
> > ✅
> >
> > ``` markdown
> > Grading (6 points):
> >
> > - [ ] 2 points: gives $\vresid = \tp{[-1, -1, 1]}$.
> > - [ ] 1 point: computes $\dprod{\vx}{\vresid} = 0$.
> > - [ ] 3 points: says $\vresid$ is orthogonal to $\vx$
> >   and links this orthogonality to the normal equation.
> > ```
>
> The checklist shows the grader each item to mark and lets a script check that the points sum to the total.

# 5 Prepare the exam paper

## 5.1 Match the space to the answer

Give each question room for a complete answer.

- Start each question on its own page by default (Ezra, 2026-12-01).
- Use less room only for a short answer. Leave at least 2 inches, and at least 1.5 times the length of the answer in the key, because handwriting takes more room than type.
- Check the room in the rendered student PDF, not in the source. LaTeX drops the space from an ordinary `\vspace` at a page break, so a length in the source does not show what was printed.

## 5.2 Work the exam as a student

Work the whole exam from the student copy, without the key, before you give it. Working it can reveal missing information, ambiguous wording, and wrong numbers while you can still fix them. Compare your answers with the key when you finish.

Then ask a colleague to review the questions, because the author can miss a flaw that another reader sees. Jennings et al. ([2013, 48–50](#ref-jennings2013assessment)) give this advice for multiple-choice questions.

## 5.3 State which calculator the exam allows

Say on the cover which calculator the exam allows, or that it allows none. Tell students before the day of the exam too, so they know what to bring.

An exam may expect students to bring a scientific calculator (Ezra, 2026-12-24). A scientific calculator has keys for [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root)s, [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power)s, the [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function), [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm)s, and trigonometric [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)s. The course’s own instructions decide whether the exam may allow one. If those instructions allow only a simpler calculator or none at all, write questions that students can answer without a scientific calculator.

When the exam allows a scientific calculator:

- **Let a question need any key that a scientific calculator has.** Do not choose an easier number, or print the value of a square root, an exponential, a logarithm, or a trigonometric function, only to spare students the calculator.
- **Cut a printed value that gives away a scored step.** A student can copy the value without knowing how to reach it.
- **Supply each value that needs a table or software**, such as a [quantile](https://morrison-lab.github.io/pds/cumulative-distributions.html#def-quantile-function) of a [t-distribution](https://morrison-lab.github.io/sds/inference.html#def-t-dist). If finding that value is part of the task, supply the table or the software output instead.
- **Say which logarithm you mean.** On a typical scientific calculator, the `log` key gives the logarithm to base 10 and the `ln` key gives the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) ([Wikipedia contributors 2026](#ref-wikipedia_common_logarithm)). The lab’s notes denote the natural logarithm by $\logt$, so a student who reads that notation may press the `log` key.

> **NOTE:**
>
> **Example 4 (A printed value that answers the question)**  
>
> R’s [`UCBAdmissions` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/UCBAdmissions.html) ([Bickel et al. 1975](#ref-bickel1975sex)) count the applicants to the six largest graduate departments at Berkeley in 1973.
>
> > ❌ Department A admitted 89 of the 108 women who applied. One of these women is chosen at random. Compute the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) that she was admitted. Use $\logf{89/19} \approx 1.544$.
> >
> > ✅ Department A admitted 89 of the 108 women who applied. One of these women is chosen at random. Compute the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) that she was admitted, to three decimal places. Use the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), which is the `ln` key on your calculator.
>
> The value printed in the ❌ version is the answer, and the [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) beside it shows how to reach the answer. The ✅ version leaves both to the student, who has to find the [odds](https://morrison-lab.github.io/pds/probability-basics.html#def-odds), $89/19$, and take the natural logarithm of the odds. A student who presses the `log` key gets 0.671 instead of 1.544, so the last sentence of the ✅ version matters.

When you [work the exam as a student](#work-the-exam-as-a-student), use only a calculator that the cover allows.

# 6 Write multiple-choice questions

## 6.1 Give each wrong option a specific error

> **NOTE:**
>
> **Definition 3 (Distractor)**  
>
> A **distractor** is an incorrect option in a multiple-choice question ([Wiktionary contributors 2026a](#ref-wiktionary_distractor)).

> **NOTE:**
>
> **Example 5 (Distractors that each show one mistake)**  
>
> > ✅ What is the median of 9, 3, 8, 1, and 4?
> >
> > - 4
> > - 5
> > - 8
>
> The correct option is 4, the middle value of 1, 3, 4, 8, and 9. The other two options are [distractor](#def-distractor)s. A student who picks 5 computed the mean, 25/5. A student who picks 8 took the middle value without sorting the list first.

A [distractor](#def-distractor) is useful when a student with a particular misunderstanding would choose it, because the choice then tells you what to explain again ([Wilson 2019a, chap. 2](#ref-wilson2019teaching)). Before you keep a distractor, write down the mistake that leads to it. If you cannot name one, replace the distractor.

The same chapter suggests where to look for mistakes:

- questions that students asked in earlier terms,
- wrong answers to open-ended questions that you ask in class,
- mistakes that you made when you learned the topic,
- mistakes that other instructors of the course have seen.

Two good distractors are enough, and questions on one exam can have different numbers of options. A literature review found that questions with three options were of similar quality to questions with four or five, and took less time to write and to answer ([Vyas and Supe 2008](#ref-vyas2008multiple)). A later study of exams written by veterinary faculty found no gain from a fourth distractor: questions with four were neither harder than questions with three nor better at separating strong students from weak ones ([Rush et al. 2016](#ref-rush2016impact)). Do not add a distractor that no student would choose, only to reach four or five options.

Jennings et al. ([2013, 49](#ref-jennings2013assessment)) advise at least five options, because a guess is then less often right, but only if you can write four good distractors for the question. On a single question, a guess is right one time in three with three options, and one time in five with five. Guesses alone seldom pass a whole exam: if passing takes 12 right answers out of 20, a student who guesses every answer has about a 1% chance with three options each. Guesses help more when a student knows some of the answers. A student who knows 8 of the 20 answers and guesses the other 12 has about a 61% chance of passing with three options each, and about a 21% chance with five.

This guide’s own advice follows from those numbers. Add an option when you can name the mistake behind it, and allow for guesses when you set the pass mark.

## 6.2 Remove clues to the answer

A multiple-choice question should be hard only for a student who has not learned the objective. A clue in the wording lets a student find the answer without that knowledge. In the study of veterinary exams, questions with an implausible [distractor](#def-distractor) were easier and separated strong students from weak ones less well ([Rush et al. 2016](#ref-rush2016impact), Results).

Guidelines for writing questions also warn about these flaws ([Rush et al. 2016](#ref-rush2016impact), Background):

- **The correct option is the longest.** Writers add qualifications to make the correct option exactly right. Give every option a similar length and level of detail.
- **An option does not fit the grammar of the question.** Read each option as a completion of the question.
- **The correct option repeats a word from the question.** Use the word in every option or in none.
- **An option is “all of the above”.** A student who recognizes two correct options can choose it without judging the rest. List only specific options.
- **An option contains “always” or “never”.** Students learn that such options are usually false. Reword the option without the absolute word.

Two more clues show only when you read the exam as a whole ([Jennings et al. 2013, 48–49](#ref-jennings2013assessment)):

- **One question helps to answer another.** Write each question so that no other question supplies its context or its answer.
- **The correct option is often in the same position.** Vary its position from question to question.

> **NOTE:**
>
> **Example 6 (Options that give the answer away)**  
>
> > ❌ What is the median of 9, 3, 8, 1, and 4?
> >
> > - $-200$
> > - 1,000
> > - 4, because it is the middle value once the list is sorted from smallest to largest
>
> The two [distractor](#def-distractor)s lie outside the span of the data, from 1 to 9, so no student would compute them. The correct option is also the only one with an explanation. A student who has never heard of a median can still choose it. The options in [Example 5](#exm-distractor) remove both clues.

The same guidelines warn that other flaws can make a question harder without testing the objective:

- **The question is negative.** “Which statement is not true?” is an example. Ask a specific question instead, such as “What does a [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of 3.93 feet per mile per hour say about the predicted stopping distances of two cars whose speeds differ by 1 mile per hour?”.
- **The question is only a fragment.** State the question in full, so a prepared student can answer it before reading the options.
- **The question holds information that no option needs.** Cut it, unless choosing the relevant information is the objective.

# 7 Learn from the wrong answers

Count how many students chose each option or missed each rubric item before you return the exam. The counts show what to teach again and which questions to revise.

- **Many students chose the same wrong option.** Explain that mistake in class. Then add the correction to the notes, as the [Refute common misconceptions](../chapters/teaching.llms.md#refute-common-misconceptions) section describes.
- **Almost no one chose one of the wrong options.** Replace that [distractor](#def-distractor) with a mistake that students do make, or drop it. Rush et al. ([2016](#ref-rush2016impact)) count a distractor as implausible when fewer than 5% of students choose it.
- **Students who did well on the rest of the exam missed the question as often as the others did.** Check the key first, then the wording ([Rush et al. 2016](#ref-rush2016impact), Background).
- **Most students missed every question on one objective.** Compare the row for that objective in your alignment plan with what the course did, since the practice may not have matched the question.

Back to top

## References

Bickel, P. J., E. A. Hammel, and J. W. O’Connell. 1975. “Sex Bias in Graduate Admissions: Data from Berkeley.” *Science* 187 (4175): 398–404. <https://doi.org/10.1126/science.187.4175.398>.

Biggs, John. 1996. “Enhancing Teaching Through Constructive Alignment.” *Higher Education* 32 (3): 347–64. <https://doi.org/10.1007/BF00138871>.

Ezekiel, Mordecai. 1930. *Methods of Correlation Analysis*. Wiley.

Jennings, David, Tim McMahon, and Paul Surgenor. 2013. *Assessment in Practice*. UCD Teaching; Learning, University College Dublin. <https://hub.teachingandlearning.ie/resource/assessment-in-practice/>.

Rush, Bonnie R., David C. Rankin, and Brad J. White. 2016. “The Impact of Item-Writing Flaws and Item Complexity on Examination Item Difficulty and Discrimination Value.” *BMC Medical Education* 16 (1): 250. <https://doi.org/10.1186/s12909-016-0773-3>.

Timbers, Tiffany A., and Mine Çetinkaya-Rundel. 2026. “Ten Simple Rules for Teaching Data Science.” *PLOS Computational Biology* 22 (6): e1014338. <https://doi.org/10.1371/journal.pcbi.1014338>.

Vyas, Rashmi, and Avinash Supe. 2008. “Multiple Choice Questions: A Literature Review on the Optimal Number of Options.” *The National Medical Journal of India* 21 (3): 130–33. <https://pubmed.ncbi.nlm.nih.gov/19004145/>.

Wikipedia contributors. 2026. *Common Logarithm — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Common_logarithm>.

Wiktionary contributors. 2026a. *Distractor — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/distractor>.

Wiktionary contributors. 2026b. *Learning Objective — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/learning_objective>.

Wilson, Greg. 2019a. *Teaching Tech Together: How to Make Your Lessons Work and Build a Teaching Community Around Them*. Chapman; Hall/CRC. <https://teachtogether.tech/>.

Wilson, Greg. 2019b. “Ten Quick Tips for Creating an Effective Lesson.” *PLOS Computational Biology* 15 (4): e1006915. <https://doi.org/10.1371/journal.pcbi.1006915>.
