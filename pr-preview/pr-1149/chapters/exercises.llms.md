# Writing exercises

Code

Published

Last modified: 2026-12-30 22:40:57 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Lecture notes, labs, and problem sets ask students to work through exercises. This chapter gives the rules for writing those exercises and their solutions, and for placing them in the notes. The [Writing for teaching](../chapters/teaching.llms.md#build-the-lecture-from-exercises-and-solutions) chapter explains why a lecture is built from exercises. The [Designing assessments](../chapters/assessment.llms.md) chapter gives the rules for exam questions.

# 1 Writing one exercise

These rules cover how to word an exercise, how to write its solution, and which definition or theorem follows the pair.

## 1.1 Pair each exercise with its solution

- Pose every data manipulation or analysis as an exercise, and show the code in the solution. Do not show the code first and explain it afterwards. The [first lesson](../chapters/teaching.llms.md#start-the-course-with-a-whole-analysis) is an exception, because students cannot write the code yet.

- Pose every calculation, derivation, or proof as an exercise, and put the worked steps in the solution.

- Ask the question that a definition or theorem answers before stating it. The solution answers informally, in plain words, and the formal `#def-` or `#thm-` div follows the solution div.

- Restate every result that a solution first derives in its own theorem-type div (`#thm-`, `#lem-`, `#cor-` or `#prp-`) after the exercise (Ezra, 2026-10-29). The solution shows the working, and the theorem div states the result by itself, so a reader can find and cite it. The `check-restated-results` workflow in [`gha`](https://github.com/Morrison-Lab/gha) warns about a derivation solution that a pull request edits and that no theorem-type div follows ([gha#1309](https://github.com/Morrison-Lab/gha/issues/1309)). The check never sweeps existing content: restate the result when you edit the passage anyway. `<!-- restated-ok: reason -->` in the solution exempts a result that is stated elsewhere. A restated theorem passes review only when it meets these four conditions:

  - **The proof is complete.** It derives the result step by step, or cites earlier results, or says only `By @sol-x.`, where `@sol-x` derives this result just before the theorem (Ezra, 2026-12-23). The [Cite results, not solutions](../chapters/theorems.llms.md#cite-results-not-solutions) section says when that citation is enough.
  - **The statement uses only defined symbols.** Every symbol in it is defined in the statement itself or in an earlier div.
  - **The first use of each [term](../chapters/defining-terms.llms.md#def-term) is linked** to the div that defines it.
  - **Each source line holds one clause**, as the semantic line break rule requires.

- Give each bottom-level prompt its own `#exr-` div and its own `#sol-` div, in order, rather than one exercise with parts (a) through (e). Any exercise with several parts is split, however the parts are marked: letters, numbers or bullets. Put the shared setup in the first exercise, and begin each later exercise by citing it, as in “Make the assumptions of the first exercise.” Later exercises can use earlier results through cross-references.

- Split the solution the same way as its exercise (Ezra, 2026-10-28). Each `#sol-` of a split exercise answers only its own `#exr-`, takes its slug from that exercise (see the slug rule below), and sits in its own subfile after its exercise. This covers code: a lab solution puts each step’s code, output and figure in the solution of the exercise that asks for it, not all in the first solution. A solution does not label parts such as “(b)” or “Part 2”, and does not draw a figure that a later exercise asks for. Code that a later part needs stays in the earliest solution that needs it, because the page shares one session per language. The `check-split-solutions` workflow in [`gha`](https://github.com/Morrison-Lab/gha) enforces this ([gha#1290](https://github.com/Morrison-Lab/gha/issues/1290)).

- Make each exercise ask for one thing (Ezra, 2026-10-27). A prompt that says “compute the slope, and compare it with the fitted value” asks for two things, so split it into two exercises, each with its own solution. Split a list item or step inside an exercise the same way, into separate exercises. Phrases such as “and then”, “and also”, and “and compare” mark a second ask. So does a yes-or-no question followed by “Explain why or why not.” A review of a question-bank exercise flagged that form on 2026-11-20. Ask for the answer and its reason in one instruction instead, such as “Explain whether the new total could be smaller than the old one.”

- Put the instruction or question of an exercise in its own paragraph, apart from the scenario information (Ezra, 2026-11-02). The scenario paragraphs give the data, the setting and the definitions that the exercise needs, and the last paragraph asks the question or gives the instruction (“Show that …”, “Which model …?”). Every exercise ends with that question or instruction (Ezra, 2026-11-09): a figure, table, or other scenario content goes before it, never after it, and the instruction does not wait in the solution. A reader scanning for the task then finds it without rereading the setup. A paragraph that runs from the scenario into the task hides the task. The [`check-exercise-question-paragraph`](https://github.com/Morrison-Lab/gha/tree/main/check-exercise-question-paragraph) check fails a pull request that adds such a paragraph. Put `<!-- question-paragraph-ok: reason -->` inside an exercise that it misreads.

- Open an exercise’s instruction with the verb for the task, never “Write the …”, “Write a …”, or “Write an …”. “Write” does not say whether the reader should derive a result, express a quantity in other terms, or show a claim holds, so two readers answer different questions. Say “Derive”, “Express … in terms of …”, “Prove …”, or “Compute …”, whichever the solution does. The [`check-write-idiom`](https://github.com/Morrison-Lab/gha/tree/main/check-write-idiom) check flags a line that opens this way.

  > ❌ Write the total of 2, 4, and 6.
  >
  > ✅ Compute the total of 2, 4, and 6.

- On slides, put a slide break between an exercise and its solution, so the prompt is on screen alone while students work.

- Give each solution the slug of its exercise, with `sol-` in place of `exr-`.

- Put a hint in a callout titled “Hint” inside the exercise div, not in italic text.

- Give every exercise a hint that links to the sections of the notes it draws on (Ezra, 2026-11-04), in a lab as in a homework. Where an exercise asks for code, link the section of the programming primer that introduces each command it needs, and link each definition or result the exercise rests on. Use a direct anchor link on the longest phrase that names the thing, as [Link the words, not a trailing citation](../chapters/citations-evidence.llms.md#link-the-words) describes. The hint points the reader to the material and does not give the answer.

- Where the solution has a tab for each language, a hint that names a command of one language names the other language’s counterpart too (Ezra, 2026-11-04). Say which language each command belongs to, as in “`.predict` in Python, `predict()` in R”, and link the primer example whose tabs show both. A reader working in the other language otherwise finds only a name that does not exist in their language.

- Give each exercise the background that its title implies, and say why the reader should care (Ezra, 2026-10-29). Whatever the title tells the reader about the object, the body also says: name the object, link its definition, and say where it arises and what it is used for. For a title such as “Maximizing a gamma-family kernel”, the body says what a gamma distribution and its kernel are, and that maximizing the kernel finds the mode without computing the normalizing constant. A body that only restates the formula leaves a reader who skipped the title with a formula and no reason to care. The first exercise of a split series carries the background, and each later exercise begins by citing it, as the splitting rule above says.

> **NOTE:**
>
> **Example 1 (Asking before defining)**  
>
> > ❌ **Generalization** is the ability of a model to perform well on new data.
>
> > ✅
> >
> > ``` markdown
> > ::: {#exr-generalization}
> > What does it mean for a model to generalize?
> > :::
> >
> > ::: {#sol-generalization}
> > A model generalizes when it predicts well on data it was not fit to.
> > :::
> >
> > ::: {#def-generalization}
> > (the formal definition)
> > :::
> > ```
>
> The revised version lets students attempt the idea before they see the formal definition.

## 1.2 Say what a yes-or-no answer means

Follow a “Yes” or “No” with what the answer means in the words of the question, as in “No: it’s not possible that the advanced network has a test error of 0.25,” not a bare “No.” (Ezra, 2026-10-28). A reader who sees only the first line then still knows what the answer claims, and a bare “No.” leaves open what is being denied. The rule covers solutions, worked examples and any other answer to a question.

> **NOTE:**
>
> **Example 2 (Saying what a “No” means)**  
>
> > ❌ No. The irreducible error is a lower bound on the expected squared prediction error.
> >
> > ✅ No: it’s not possible that the advanced network has a test error of 0.25. The irreducible error is a lower bound on the expected squared prediction error.
>
> The ✅ version states the conclusion in the question’s own words, so the reasons that follow support a claim the reader has already seen.

## 1.3 Give each question’s answer its own paragraph

When a prompt asks several questions, answer each one in its own paragraph, or in several paragraphs if it needs them (Ezra, 2026-10-28). A solution to “Which model underfits, which overfits most, and which would you choose?” has one paragraph for the underfitting model, one for the overfitting model and one for the choice. A reader looking for one answer then finds it without reading the others. No automated check enforces this rule, because a script cannot tell how many questions a prompt asks.

# 2 Placing exercises in the notes

These rules cover when to pose an exercise instead of giving an example or a step, which exercises follow each example, where repeated versions of one question go, and how later problem sets return to earlier units.

## 2.1 Keep each question an exercise, and give examples to definitions and results

A worked example shows what a definition or a result says in one concrete case. A question posed for the reader illustrates no single definition or result, so it stays an exercise with its solution (Ezra, 2026-11-20: “only definitions and results really need examples?”).

- Put an `#exm-` div only after a definition or result (a `#def-`, `#thm-`, `#lem-`, `#cor-`, or `#prp-` div), as the [Show each idea applied and in a figure](../chapters/teaching-illustrations.llms.md#show-each-idea-applied-and-in-a-figure) section requires.
- Give an `#exm-` div one concrete case: named objects, numbers, or data. A statement that holds for every input, every distribution, or every learning algorithm is a result, so put it in a `#prp-` or `#thm-` div with a proof, and follow it with an example (Ezra, 2026-12-02, on lds#3582: “is this an example or a result?”). No check catches a general statement written as an example, because it can be worded as “apply the definition to …”, with no lexical sign that it covers every case, so the reviewer asks of each new `#exm-` div which concrete case it works.
- Keep a small question that the reader can work by hand as an `#exr-` div with its `#sol-` div. Do not turn it into an `#exm-` div because its answer is short.
- Put any real-data version of the same question right after the hand-worked exercise’s solution, as a second exercise with its own solution. The hand-worked version practices the method on numbers small enough to follow, and the real-data version practices applying the method to data with code.
- A hand-worked version and a real-data version of one question practice different skills, so they do not count as repeats of each other. Keep both in the notes, even when other versions with different numbers or data move to an exercise bank, as the [Limit the repeats of one example or exercise](#limit-the-repeats-of-one-example-or-exercise) section describes.

> **NOTE:**
>
> **Example 3 (A hand-worked exercise followed by its real-data version)**  
>
> > ❌
> >
> > ``` markdown
> > ::: {#exm-slope-three-points}
> > (the least-squares slope through three points, worked by hand)
> > :::
> > ```
>
> > ✅
> >
> > ``` markdown
> > ::: {#exr-slope-three-points}
> > Compute the least-squares slope through the points (0, 1), (1, 2), and (2, 4).
> > :::
> >
> > ::: {#sol-slope-three-points}
> > (every step, worked by hand)
> > :::
> >
> > ::: {#exr-slope-real-data}
> > Fit the least-squares slope of the outcome on one predictor in a real dataset.
> > :::
> >
> > ::: {#sol-slope-real-data}
> > (the code chunk and its output)
> > :::
> > ```
>
> The three-point slope is a question, not an illustration of a definition, so it stays an exercise. The real-data exercise follows it and asks for the same quantity with code.

## 2.2 Leave a step to the reader only as an exercise

Write every step in the exposition. When you want readers to work out a step for themselves, pose it as an exercise with a solution. A fully explicit text helps readers with little background on every measure, while readers who already know the topic can learn more from a text that makes them fill in gaps ([McNamara et al. 1996](#ref-mcnamara1996)). Guidance that helps novices can also hinder more experienced learners ([Kalyuga et al. 2003](#ref-kalyuga2003)). An exercise serves both readers: the experienced reader gets a gap to fill, and the novice gets a solution to check. A gap left silently in the exposition serves only the experienced reader.

- **Introductory course:** work each step in the text, then add exercises after it.
- **Advanced course:** a routine step of a derivation may go to the reader, posed as an `#exr-` div with its `#sol-` div. Do not write “the reader can verify” in place of the exercise.

## 2.3 Follow every example with an exercise and solution

Reading a worked example is passive. A reader who has just seen one method applied learns more by applying it to a new case than by reading a second example. So each example gets a practice exercise, with its solution, right after it. Worked-examples research supports this pairing: an example teaches most when a practice problem of the same kind sits next to it ([Atkinson et al. 2000](#ref-atkinson2000); [Pashler et al. 2007](#ref-pashler2007), recommendation 2).

- After every `#exm-` div, add an `#exr-` div that asks the reader to do the same thing for a different case, followed by its `#sol-` div. The exercise changes the data, the function or the question, so the solution is not a copy of the example.
- The full sequence for a new idea is therefore: the exercise that poses the question and its solution, the definition or theorem, an example, and a practice exercise with its solution.
- More generally, give readers an opportunity to think at every stage: a question they can answer before the next paragraph, a calculation to try, a prediction to make before the code runs.
- A counterexample (see the [Provide examples and counterexamples](../chapters/defining-terms.llms.md#provide-examples-and-counterexamples) section) can stand in for the practice exercise when the exercise would be “decide whether this case fits the definition”.
- Give the practice exercise its own slug, and follow the numbering and slide-break rules in the [Pair each exercise with its solution](#pair-each-exercise-with-its-solution) section.

> **NOTE:**
>
> **Example 4 (An example followed by a practice exercise)**  
>
> > ✅
> >
> > ``` markdown
> > ::: {#exm-sample-mean}
> > (the sample mean of one variable in a real dataset, computed by a code chunk)
> > :::
> >
> > ::: {#exr-sample-mean-new-variable}
> > Compute the sample mean of a different variable in the same dataset.
> > :::
> >
> > ::: {#sol-sample-mean-new-variable}
> > (the code chunk and its output)
> > :::
> > ```
>
> The example shows the method once. The exercise asks the reader to repeat it on a new variable before moving on, and the solution’s numbers still come from running code (see [Use real data and compute every number](../chapters/teaching-illustrations.llms.md#use-real-data-and-compute-every-number)).

## 2.4 Fade worked examples into exercises

Within a unit, give the reader less of each successive solution. A novice who solves a problem without guidance spends working memory on searching for a solution and has little left for learning the method ([Sweller 1988](#ref-sweller1988)), so worked examples teach a new method better than unguided practice ([Atkinson et al. 2000](#ref-atkinson2000)). As learners gain skill, the advantage reverses: a fully worked solution adds reading without adding learning, and can make learning worse. The reversal is called the *expertise reversal effect* ([Kalyuga et al. 2003](#ref-kalyuga2003)).

- Give the first example of a method as a fully worked solution.
- Leave one or more steps of the next example to the reader, as a short exercise.
- Give the last case as an exercise only, followed by its solution.
- In a later unit that uses the method again, link to the first worked example instead of working it again.

> **NOTE:**
>
> **Example 5 (Fading three cases of one method)**  
>
> > ✅
> >
> > ``` markdown
> > ::: {#exm-mean-height}
> > (the average height, with every step worked)
> > :::
> >
> > ::: {#exr-mean-weight}
> > Compute the average weight.
> > The sum of the weights is given; divide it by the number of people.
> > :::
> >
> > ::: {#sol-mean-weight}
> > (the division, computed by a code chunk)
> > :::
> >
> > ::: {#exr-mean-age}
> > Compute the average age.
> > :::
> >
> > ::: {#sol-mean-age}
> > (every step, computed by a code chunk)
> > :::
> > ```
>
> The reader sees the method once in full, then supplies one step, then does every step.

## 2.5 Limit the repeats of one example or exercise

Two versions of an example or exercise repeat each other when they teach the same idea in the same way and only their numbers or data differ. A student can finish such copies by repeating the first answer, as the [Vary the practice on one skill](../chapters/teaching.llms.md#vary-the-practice-on-one-skill) section says. Homework and exams need questions that students have not seen solved, so the extra versions are more useful there than in the notes.

Sort the repeated versions into these places, in order (Ezra, 2026-11-19; amended 2026-11-20):

1.  **First version:** a worked example in the notes, in an `#exm-` div, if it illustrates a definition or [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result). Otherwise, pose it as an exercise in the notes, as the [Keep each question an exercise, and give examples to definitions and results](#keep-each-question-an-exercise-and-give-examples-to-definitions-and-results) section requires.
2.  **Second version:** an exercise in the notes, with its solution. This exercise can be the practice exercise that the [Follow every example with an exercise and solution](#follow-every-example-with-an-exercise-and-solution) section asks for.
3.  **Third version:** possibly a lab exercise, if the course has a lab on the topic.
4.  **All other versions:** the exercise bank. The bank holds questions for homework and exams, and students cannot open it.

If no lab uses the third version, it goes to the bank too.

- Do not reuse an example or exercise from the notes in a lab. Give the lab its own numbers or data. A lab that [follows a textbook’s lab](../chapters/teaching-code.llms.md#write-labs-for-both-languages-and-any-computer) keeps the book’s exercises and data. If a version in the notes repeats one of those exercises with the same numbers or data, change the version in the notes.
- When you move a version to the bank, move its solution too, and leave no copy of either in the notes. Do not keep the version as an outtake file either, because the bank keeps it.
- Before you grade a version whose solution the notes once showed, give it new numbers or data. Students may still have the old solution.

Keep in the notes any versions that differ in more than their numbers or data. These versions do not repeat each other:

- a hand-worked exercise and its real-data version;
- an exercise that [asks the question before a definition](#ask-before-defining), compared with the example or the practice exercise after that definition;
- exercises whose cases change what the student must do.

A [faded series](#fade-worked-examples-into-exercises) is an exception to the limit of two versions in the notes. It keeps one worked example, one partly worked exercise, and one exercise with no help, because the reader does more of the work each time. In a faded series, a second exercise with the same amount of help is a repeat. If the course has a lab on the topic, the next version after the series may be a lab exercise.

> **NOTE:**
>
> **Example 6 (Sorting four versions of one question)**  
>
> > ❌ A page of notes defines the [sample median](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-median). A worked example then finds the median height in a survey. Three exercises with solutions ask for the median weight, the median age, and the median income in the same survey.
>
> > ✅ The page keeps the example on height and the exercise on weight. The lab asks for the median age, in a survey that the page does not use. The exercise on income moves to the exercise bank with its solution. The moved exercise gets new data before a homework assignment or an exam uses it, because the page once showed its solution.
>
> The reader of the page still sees the method once and practices it once. The lab and the graded question each ask for a median that the page never computed.

## 2.6 Revisit earlier units in later exercises

Include in each problem set a few exercises that use methods from earlier units. Students remember material longer when they meet it again after a delay, and answering questions on earlier material helps more than rereading it. The practice guide from the Institute of Education Sciences rates the evidence for spacing as moderate and for quizzes that re-expose students to key content as strong ([Pashler et al. 2007](#ref-pashler2007), recommendations 1 and 5b). Of ten study techniques in one review, only practice testing and distributed practice earned the top rating of high utility ([Dunlosky et al. 2013](#ref-dunlosky2013)).

- Give each problem set at least one exercise that needs a method from an earlier unit.
- Link that exercise’s hint to the earlier section, as for any other exercise.
- In a review sheet or a quiz, mix questions from several units instead of grouping them by unit.

Back to top

## References

Atkinson, Robert K., Sharon J. Derry, Alexander Renkl, and Donald Wortham. 2000. “Learning from Examples: Instructional Principles from the Worked Examples Research.” *Review of Educational Research* 70 (2): 181–214. <https://doi.org/10.3102/00346543070002181>.

Dunlosky, John, Katherine A. Rawson, Elizabeth J. Marsh, Mitchell J. Nathan, and Daniel T. Willingham. 2013. “Improving Students’ Learning with Effective Learning Techniques.” *Psychological Science in the Public Interest* 14 (1): 4–58. <https://doi.org/10.1177/1529100612453266>.

Kalyuga, Slava, Paul Ayres, Paul Chandler, and John Sweller. 2003. “The Expertise Reversal Effect.” *Educational Psychologist* 38 (1): 23–31. <https://doi.org/10.1207/S15326985EP3801_4>.

McNamara, Danielle S., Eileen Kintsch, Nancy Butler Songer, and Walter Kintsch. 1996. “Are Good Texts Always Better? Interactions of Text Coherence, Background Knowledge, and Levels of Understanding in Learning from Text.” *Cognition and Instruction* 14 (1): 1–43. <https://doi.org/10.1207/s1532690xci1401_1>.

Pashler, Harold, Patrice M. Bain, Brian A. Bottge, et al. 2007. *Organizing Instruction and Study to Improve Student Learning*. {IES} Practice Guide NCER 2007-2004. National Center for Education Research, Institute of Education Sciences, U.S. Department of Education. <https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/20072004.pdf>.

Sweller, John. 1988. “Cognitive Load During Problem Solving: Effects on Learning.” *Cognitive Science* 12 (2): 257–85. <https://doi.org/10.1207/s15516709cog1202_4>.
