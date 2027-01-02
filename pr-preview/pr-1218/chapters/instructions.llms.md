# Writing instructions

Code

Published

Last modified: 2027-01-01 23:02:41 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A laboratory protocol, a field manual, and a guide to setting up software all tell a reader how to carry out a task. This chapter calls all of them *instructions*. Good instructions let the reader finish the task correctly without asking you a question.

Research papers can leave a reader with many questions. One project planned to repeat 193 experiments from 53 papers on cancer biology. The project could not plan a single one of them from the paper alone: it had to ask the original authors for details every time ([Errington et al. 2021](#ref-errington2021challenges)).

The [Describing an algorithm](../chapters/algorithms.llms.md) chapter gives rules for steps that a person or a computer carries out on data. Its rule to [write steps that a reader can follow in only one way](../chapters/algorithms.llms.md#steps-one-way) also holds for work done by hand: number the steps, put one action in each, and start each with a verb. This chapter adds what a task with people, equipment, or materials needs. It does not cover the plan of a whole clinical trial, which is also called a protocol.

The examples are parts of instructions for taking one blood pressure reading in a study. We wrote them for this chapter, and took the details of the method from a statement of the American Heart Association ([Muntner et al. 2019](#ref-muntner2019measurement)). Each example leaves out the steps that its rule is not about. To measure blood pressure, follow the full statement instead.

# 1 List what the reader needs before the first step

A reader who finds out at step 6 that the task needs a second person may have to start again on another day. So put these items above the first step:

- **Purpose and scope.** Say what the task produces. Say also when not to use the instructions.
- **Equipment and materials.** List every item, with its size or its amount. Give the maker and the model or catalog number too, unless you know that another brand or model would work as well.
- **People.** Say how many people the task needs, and what each of them must already know how to do.
- **Time.** Say how long the whole task takes, and name each long wait.
- **Preparation.** Say what must be done earlier, and how much earlier.

Then compare the list with the steps. Every item that a step uses belongs on the list, and every item on the list should appear in a step.

The ❌ version lets the reader discover a condition too late:

> ❌ Steps:
>
> 1.  Wrap the cuff around the participant’s upper arm.
> 2.  Press Start.
>
> The participant should have had no caffeine in the last 30 minutes.

> ✅ **Purpose:** to take one blood pressure reading from a seated adult. Do not use these instructions for a child, or for an upper arm that none of the monitor’s cuffs fits: less than \[22 cm\] or more than \[52 cm\] around.
>
> **You need:**
>
> - an automatic blood pressure monitor for the upper arm: \[maker and model\];
> - every size of cuff for that monitor: \[small adult, adult, large adult, and extra-large adult\];
> - a tape measure marked in centimeters;
> - a chair with a back, beside a table that is no higher than the seated participant’s elbow;
> - a folded towel;
> - a timer;
> - the study’s blood pressure form, and a pen.
>
> **People:** one person who has practiced with this monitor.
>
> **Time:** about 15 minutes, which includes 5 minutes of rest.
>
> **Before the visit:** ask the participant to avoid caffeine, exercise, and smoking for at least 30 minutes before the reading.

Each study replaces the words and numbers in brackets to match its own monitor, because cuff sizes can differ between makers ([Muntner et al. 2019](#ref-muntner2019measurement), Table 3).

Some conditions can only be checked during the visit, such as whether the participant did avoid caffeine. Turn such a condition into a step, and say what to do if it fails. In a list of steps, the condition goes [above the steps that depend on it](../chapters/conciseness.llms.md#put-lists-in-bullet-points).

# 2 Give every detail that could change the outcome

Some words hide a choice that the reader has to make: “briefly”, “gently”, “as usual”, “a suitable size”, or “at room temperature”. The authors of a guideline for laboratory protocols studied 530 of them. They quote the instruction “Store the samples at room temperature until sample digestion”. They then ask how many degrees that is, and how long the digestion takes ([Giraldo et al. 2018](#ref-giraldo2018guideline)).

Replace each such word with one of these:

- a number with its unit, such as “5 minutes”;
- the smallest and the largest value that you accept, such as “2 to 3 cm above the crease of the elbow”;
- a sign that the reader can see, hear, or feel, such as “until the timer rings”.

> ❌ Seat the participant comfortably, with the arm supported.
>
> ✅ Steps:
>
> 1.  Ask the participant to sit with their back against the chair, both feet flat on the floor, and their legs uncrossed.
> 2.  Rest the participant’s arm on the table, so that the middle of the upper arm is level with the middle of the breastbone. If the arm is too low, put the folded towel under it.

Two careful people could follow the ❌ version and get different readings. Crossed legs can raise the first number of a reading by 5 to 8 millimeters of mercury, and an arm that hangs down gives a reading that is too high ([Muntner et al. 2019](#ref-muntner2019measurement), Table 4).

To decide whether a detail matters, ask what would happen if the reader chose differently:

- **The outcome could change.** Give the detail. If a reader may be tempted to skip it, give the reason too.
- **The outcome would stay the same.** Leave the detail out. A reader who is told to use “blue-cap tubes” will wonder whether tubes with another cap would work ([Hollmann et al. 2020](#ref-hollmann2020sop), rule 4).
- **You do not know.** Give what you did, and say that you have not tried anything else.

If the reader may choose between two ways, say what decides the choice: “If the arm is 27 to 34 cm around, use the adult cuff”, for a monitor whose adult cuff fits those arms. The [Phrase optional steps as conditions](../chapters/teaching-code.llms.md#phrase-optional-steps-as-conditions) section shows how to word such a step.

# 3 Put a warning before the step that it is about

A reader may carry out each step as soon as they have read it. A warning that comes after the step then reaches them too late. So put the warning first, and include three parts:

- what can go wrong;
- what the reader must do, or must not do, to prevent it;
- which steps the warning covers, if it covers more than the next one.

> ❌ Steps:
>
> 6.  Set the timer for 5 minutes.
> 7.  Wait until the timer rings.
> 8.  Press Start.
>
> Note: talking can make the reading wrong.
>
> ✅ **Critical for steps 7 to 9:** talking can make the reading wrong. Neither you nor the participant may talk from the start of step 7 until the monitor shows the reading.
>
> 6.  Tell the participant that you will both stay silent until the monitor shows the reading.
> 7.  Set the timer for 5 minutes.
> 8.  Wait until the timer rings.
> 9.  Press Start.

Give warnings of the same kind the same label. One guideline for laboratory protocols uses the word “CAUTION” for a danger to people, and “CRITICAL STEP” for a step on which the success of the procedure depends ([Giraldo et al. 2018](#ref-giraldo2018guideline)). Use a label only where ignoring the warning could hurt someone or spoil the work. If every step has one, the reader cannot tell which steps need the most care.

If a danger lasts for the whole task, or if the reader needs protective equipment, say so above the first step, and repeat the warning at the step where ignoring it would do the most harm.

# 4 Say how the reader can tell that a step worked

A step can fail without the reader noticing. After each step that can fail in that way, tell the reader:

- what they should see, hear, or feel if the step worked;
- what to do if it did not.

> ❌ Steps:
>
> 4.  Wrap the cuff around the arm. Make sure that it is not too tight or too loose.
>
> ✅ Steps:
>
> 4.  Wrap the cuff around the bare upper arm, with its lower edge 2 to 3 cm above the crease of the elbow.
> 5.  Check the fit with your fingers at the top edge and at the bottom edge of the cuff. At each edge, one finger should slide in without a push, and two fingers should fit only tightly. If an edge does not let one finger in without a push, wrap the cuff again with that edge looser. If an edge lets two fingers in without a push, wrap the cuff again with that edge tighter. If either edge still fails the check after three tries, write “no reading” on the form and stop.

The ❌ version names the two mistakes, but it gives the reader no way to find them. In the ✅ version, step 5 holds one check and each action that can follow from it, so that the reader finds the remedy beside the problem.

Three more kinds of information help a reader whose work is not going as planned:

- **Problems that you have seen.** List each problem, its possible causes, and what to do about each cause. A table with those three columns works well for a long list ([Giraldo et al. 2018](#ref-giraldo2018guideline)).
- **Places to stop.** If the reader can stop after a step and continue later, say so at that step, and say how long the work can wait and how to store it.
- **The end.** Say how the reader knows that the task is finished, and what to write down. For example, “Copy both numbers from the monitor to the form, with the time of the reading.”

# 5 Watch someone follow the instructions

You know the task, and you may fill in a missing step without noticing the gap. To find such gaps, [test the steps on a person](../chapters/algorithms.llms.md#steps-one-way). For a task done by hand, do not only ask that person for comments. Watch them work.

1.  Choose someone who has the training that your readers have, but who has never done this task.
2.  Give that person the instructions and nothing else.
3.  Watch without helping or explaining ([Hollmann et al. 2020](#ref-hollmann2020sop), rule 7). Speak only to prevent harm.
4.  Write down each place where the person stops, asks, goes back, guesses, or does something that you did not intend.
5.  Change the instructions at each of those places.
6.  Test the new version on someone else, because the first person now knows the task.

If a mistake could hurt someone or waste something that you cannot replace, do not start with a real run. Ask the person to say what they would do at each step, or to practice with harmless materials.

For example, suppose that the person wraps the cuff over a sleeve. Do not tell the person that they made a mistake. Add “bare” to the step that says where the cuff goes.

For software that a reader installs with typed commands, you can run the first test yourself on a computer that has never run the project, as the advice on [READMEs](../chapters/software-text.llms.md#readme) explains.

# 6 Give each version a number and a date

Instructions change while a study runs. If nobody knows which version was in use on which day, nobody can tell whether a change in the readings came from the participants or from the instructions.

- **Label the version.** Put the version number, the date, and the author’s name on the first page.
- **Say what changed.** For each new version, list the changes and the reason for each one.
- **Retire the old version.** Mark it as out of date wherever people can still find it ([Hollmann et al. 2020](#ref-hollmann2020sop), rule 8).
- **Record what was done.** Put the version number on each data form. If someone does a step differently, write down what they did and why.
- **Credit the source.** If you adapted someone else’s instructions, cite them and say what you changed.

In the paper, name the exact version, and say where a reader can find it. When the cancer biology project asked one group of authors for the details of a protocol, the answer was “a standard procedure was used” ([Errington et al. 2021](#ref-errington2021challenges)). That answer does not say which procedure.

> ❌ We measured blood pressure with a standard procedure.
>
> ✅ We measured blood pressure with version 3 of our instructions (September 14, 2026), which is in the supplement. These instructions follow the American Heart Association’s statement ([Muntner et al. 2019](#ref-muntner2019measurement)), except that we took one reading at each visit and not two or more.

Naming a version does not replace the description in the paper. The [methods section](../chapters/manuscript-submission.llms.md#methods) still gives the details that a reader needs to judge the findings.

Back to top

## References

Errington, Timothy M., Alexandria Denis, Nicole Perfito, Elizabeth Iorns, and Brian A. Nosek. 2021. “Challenges for Assessing Replicability in Preclinical Cancer Biology.” *eLife* 10: e67995. <https://doi.org/10.7554/eLife.67995>.

Giraldo, Olga, Alexander Garcia, and Oscar Corcho. 2018. “A Guideline for Reporting Experimental Protocols in Life Sciences.” *PeerJ* 6: e4795. <https://doi.org/10.7717/peerj.4795>.

Hollmann, Susanne, Marcus Frohme, Christoph Endrullat, et al. 2020. “Ten Simple Rules on How to Write a Standard Operating Procedure.” *PLOS Computational Biology* 16 (9): e1008095. <https://doi.org/10.1371/journal.pcbi.1008095>.

Muntner, Paul, Daichi Shimbo, Robert M. Carey, et al. 2019. “Measurement of Blood Pressure in Humans: A Scientific Statement from the American Heart Association.” *Hypertension* 73 (5): e35–66. <https://doi.org/10.1161/HYP.0000000000000087>.
