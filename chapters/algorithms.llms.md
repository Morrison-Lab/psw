# Describing an algorithm

Code

Published

Last modified: 2027-01-02 00:53:34 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A methods paper, a [simulation study](https://morrison-lab.github.io/sds/simulation-studies.html#def-simulation-study), and a set of lecture notes all describe [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm)s. The reader wants to carry out the steps, to judge whether the steps work, or to write a program that follows them. A description that leaves out one detail, such as when to stop, can lead two careful readers to two different answers.

Some procedures make random choices, and some may never stop. The linked definition of an algorithm excludes both kinds, but every rule here applies to them too, so “algorithm” includes them here.

The main example is the bisection method ([Wikipedia contributors 2026a](#ref-wikipedia_bisection_method)), which looks for a number at which a function equals 0.

# 1 Say what the algorithm computes before you say how

A reader who knows what an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) is for can check each step against that purpose. A reader who meets the steps first has to guess the purpose. So give these items before the first step, in this order. For an algorithm of one or two steps, one sentence can hold them all.

1.  **Name and purpose.** Say in one sentence what the algorithm computes. If someone else published the algorithm, cite the source.
2.  **Input.** List every object that the algorithm starts from, and say what kind of object each one is. State each condition that the input must satisfy, and say what happens when the input breaks one.
3.  **Output.** Say what the algorithm returns, and how the output is related to the input. If the output is an approximation, say how close it is.
4.  **Main idea.** Say in one or two sentences why the steps lead to the output.

The main idea is not a shorter list of the steps. Notes from Donald Knuth’s course on mathematical writing ask the author of a program for more than “a play-by-play account”, because the reader needs “an intuition of what is going on” ([Knuth et al. 1987, 22](#ref-knuth1987mathematical)).

> ❌ The bisection method computes the midpoint, checks the sign of the function there, and then replaces one of the two ends.
>
> ✅ The bisection method ([Wikipedia contributors 2026a](#ref-wikipedia_bisection_method)) approximates a zero of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), which is a number at which the function equals 0.
>
> - **Input:** a function $\genfn$, two numbers `low` and `high` with `low < high`, and a positive number `tol`, which is the largest error that you accept. The function is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) from `low` to `high`, and its values at `low` and at `high` have opposite signs. The method checks none of these conditions. If `tol` is not positive, the method may never stop. If another condition fails, the output may be far from every zero.
> - **Output:** a number that is at most `tol` away from a zero of $\genfn$.
> - **Main idea:** a continuous function whose sign changes between two numbers has a zero between them. The method halves the distance between the two numbers again and again, and always keeps a half in which the sign changes.

The ❌ version describes three actions. It does not say what the actions are for, or when they work.

The same order helps in a proof, which also [opens with its main idea](../chapters/theorems.llms.md#state-a-proofs-main-idea-first).

# 2 Choose the form that the steps need

Use the plainest form that shows the order of the steps:

- Use a sentence for one or two steps.
- Use a numbered list for several steps in a fixed order, with at most one group of steps that repeats. A numbered list asks the reader to learn no new symbols.
- Use [pseudocode](#def-pseudocode) for an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) in which steps repeat inside other repeated steps, or in which a condition decides which of several steps comes next.

> **NOTE:**
>
> **Definition 1 (Pseudocode)**  
>
> **Pseudocode** is a description of an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) that shows the order, the repetition, and the choice of steps in the way that a programming language does, but that is written for people to read and not for a computer to run ([Wikipedia contributors 2026d](#ref-wikipedia_pseudocode); [Wiktionary contributors 2026](#ref-wiktionary_pseudocode)).

> **NOTE:**
>
> **Example 1 (The bisection method in pseudocode)**  
>
> This [pseudocode](#def-pseudocode) has the input and the output that the section on [what the algorithm computes](#what-before-how) lists. The name `g` stands for the function, and `mid` for the midpoint between `low` and `high`. The symbol `:=` gives the name on its left a new value, `=` tests whether two values are equal, and `return` ends the method and returns the value after it as the output. When a line ends with a colon, the indented lines after it belong to it, and line 1 tests its condition before each repeat.
>
> ``` text
> 1  while (high - low) / 2 > tol:
> 2      mid := (low + high) / 2
> 3      if g(mid) = 0:
> 4          return mid
> 5      if g(mid) and g(low) have the same sign:
> 6          low := mid
> 7      else:
> 8          high := mid
> 9  return (low + high) / 2
> ```

> **NOTE:**
>
> **Example 2 (R code is not pseudocode)**  
>
> The line `while ((high - low) / 2 > tol) {` is not [pseudocode](#def-pseudocode). It is R code: the outer parentheses and the brace are there for R, not for the reader.

Write [pseudocode](#def-pseudocode) for a reader who does not know your programming language:

- Use ordinary words and [mathematical notation](../chapters/notation.llms.md#def-mathematical-notation) where they are shorter than code. “Have the same sign” is easier to read than a test on the product of two values.
- Leave out details that only a computer needs, such as the type of each variable.
- Explain any symbol that differs between languages, such as `:=`.
- Number the lines, so that the text can refer to one.

Do not print code in place of the description. Knuth wrote the algorithms in his books in English because he feared that any programming language would put off the readers who disliked it or could not use it ([Knuth et al. 1987, 20](#ref-knuth1987mathematical)). Print code when the code is the subject, as in the [Writing code for teaching](../chapters/teaching-code.llms.md) chapter.

[Introduce a numbered list or pseudocode](../chapters/mathematical-writing.llms.md#introduce-a-theorem-with-a-sentence) with a complete sentence or with a phrase that ends with a colon, as you would introduce a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem). If you refer to the steps anywhere else, give them a number or a title too.

# 3 Write steps that a reader can follow in only one way

Two readers who start from the same input should do the same actions in the same order, apart from the random draws themselves. Check the steps for each of these details:

- **Names.** Say what each name stands for. Give it its first value before a step uses it.
- **Actions.** Put one action in each step. In a sentence or a numbered list, start the step with a verb.
- **Repetition.** Say which steps repeat. Say also whether the reader checks the stopping rule before those steps or after them.
- **Stopping.** Give a rule that a reader can check, with every number that it uses. If the rule might never be met, give a largest number of repeats, and say what to return when the steps reach it.
- **Cases.** Say what to do in every case, including a tie, an empty list, and two equal values.
- **Random draws.** Say what is drawn, from what, how many times, and whether an item can be drawn again.

The words “until convergence” break the rule on stopping, because they give no test:

> ❌ Update the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) until convergence.
>
> ✅ Update the estimate until an update changes it by less than 0.000001, or until you have made 1,000 updates. Return the last estimate. If none of the updates made a change that small, also return a warning that the stopping rule was not met.

A description with random draws often leaves out how to draw:

> ❌ Resample the patients many times, and use the middle 95% of the [median](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-median)s.
>
> ✅ To compute a 95% [percentile bootstrap confidence interval](https://morrison-lab.github.io/sds/bootstrap.html#def-bootstrap-ci-percentile) for the median from the ages of 50 patients:
>
> 1.  Draw 50 ages at random, with replacement: each draw is from all 50 patients, with the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) for each patient, so the same patient can be drawn more than once.
> 2.  Compute the median of the 50 ages that you drew.
> 3.  Repeat steps 1 and 2 until you have 10,000 medians.
> 4.  Return the 2.5th and the 97.5th percentiles of the 10,000 medians, computed with the default method of R’s [`quantile()`](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/quantile.html) function.

The ❌ version does not say how many patients to draw, whether a patient can be drawn twice, or how many medians to compute.

Then test the steps on a person. Give the description to someone who does not know the [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm), and ask that person to carry it out on a small input. Add each detail that the person has to ask about.

# 4 Work a small case by hand

Show the [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) at work on an input that is small enough to check by hand. A reader can compare each step with the description, and you may find a mistake in the description yourself.

Choose an input that uses every step at least once. If one input cannot do that, add a second input for the steps that the first one misses. Show the value of each name in each repeat, not only the output. For an algorithm with random draws, show also what was drawn.

> **NOTE:**
>
> **Example 3 (Four passes of the bisection method)**  
>
> We run the [pseudocode](#def-pseudocode) in [Example 1](#exm-bisection-pseudocode) on the function $\genfnf{\realvar} = \realvar^2 - 2$, with `low` = 1, `high` = 2, and `tol` = 0.05. [Table 1](#tbl-bisection-trace) shows each pass through lines 2 to 8.
>
> | Pass |   low | high |    mid |  g(mid) | Replaced by mid |
> |-----:|------:|-----:|-------:|--------:|:----------------|
> |    1 | 1.000 |  2.0 | 1.5000 |  0.2500 | high            |
> |    2 | 1.000 |  1.5 | 1.2500 | -0.4375 | low             |
> |    3 | 1.250 |  1.5 | 1.3750 | -0.1094 | low             |
> |    4 | 1.375 |  1.5 | 1.4375 |  0.0664 | high            |
>
> Table 1: Each pass of the bisection method for a zero of $\realvar^2 - 2$. The columns `low` and `high` give the two ends at the start of the pass.
>
> After the fourth pass, `low` is 1.375 and `high` is 1.4375. Half the distance between them is 0.03125, which is not greater than `tol`. So line 9 returns 1.40625. The zero is $\sqrt{2}$, which is about 1.41421, so the output is about 0.008 away from it.
>
> This run uses every line except line 4, which returns a midpoint that is exactly a zero. The function $\genfnf{\realvar} = \realvar - 1.5$ with the same `low`, `high`, and `tol` uses that line: its first midpoint is 1.5, and its value there is 0.

# 5 Say when the algorithm works, and how long it takes

Knuth once asked several people to referee the same paper about an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm). One of them wrote that the paper should contain the complete algorithm, “a proof or at least a convincing explanation of correctness”, and the conditions under which the algorithm does not apply ([Knuth et al. 1987, 31–32](#ref-knuth1987mathematical)). After the steps, answer four questions:

- **Does it stop?** Say why the stopping rule is always met, or name the largest number of repeats. If the algorithm may never stop, say so, and name the inputs for which that can happen.
- **Is the output [correct](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-correct-algorithm)?** Prove that the output is correct, or cite a proof. If you have only tested the algorithm, say so, and describe the tests.
- **How long does it take?** Give the [running time](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-running-time) or the number of repeats, and show how it grows with the size of the input. If you timed a program, give the size of each input. Name the computer too.
- **When does it fail?** Name the inputs for which the algorithm returns a wrong output, returns no output, or takes too long.

Keep what you proved apart from what you saw in tests. “It stopped on all 500 datasets” is a fact about those datasets, and it does not show that the program always stops.

> **NOTE:**
>
> **Example 4 (Known properties of the bisection method)**  
>
> > ❌ The bisection method is fast and reliable.
> >
> > ✅ The bisection method in [Example 1](#exm-bisection-pseudocode) always stops, because each pass halves the distance between `low` and `high`. It makes at most $\ceil{\log_2 \frac{\mathtt{high} - \mathtt{low}}{2 \, \mathtt{tol}}}$ passes when that number is positive, and no pass otherwise.
> >
> > The output is at most `tol` away from a zero. Line 4 returns an exact zero. Otherwise, $\genfn$ still has opposite signs at `low` and at `high` when the repeats end, so $\genfn$ has a zero between them by the intermediate value [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) ([Wikipedia contributors 2026c](#ref-wikipedia_intermediate_value_theorem)). Line 9 returns their midpoint, and half the distance between them is then at most `tol`.
> >
> > The method finds only one zero, even when $\genfn$ has several between `low` and `high`. These claims assume exact arithmetic. A computer rounds each number that it stores, so a program can repeat the loop forever when `tol` is smaller than half the gap between the neighboring numbers that it can store near the zero.
>
> The ❌ sentence gives the reader nothing to check. For the input in [Example 3](#exm-bisection-trace), the formula in the ✅ version gives at most 4 passes, and [Table 1](#tbl-bisection-trace) shows 4.

# 6 Match the description to the code that you ran

When a program produced the numbers in your document, the description should say what that program did. Share the code, and keep the description too. Code can contain mistakes ([Pineau et al. 2021](#ref-pineau2021improving)), and a reader who writes a new program from the description can find them. If you cannot share the code, say why.

- **Run the small case.** Run the code on the input that you [worked by hand](#work-a-small-case), and compare the two outputs. For an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) with random draws, make the program use the draws that you used by hand.
- **Use the same names.** Give each quantity the same name in the description and in the code, or list the pairs of names.
- **Report every setting.** Give the starting values, the stopping rule, the largest number of repeats, and the number of random draws, even for a setting that you left at its default. Put the [seed](https://morrison-lab.github.io/sds/simulation-studies.html#def-seed) in the code, or in the description if you cannot share the code.
- **Report each difference.** For example, a program may add [logarithm](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#def-logarithm)s where the description multiplies [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Say so, and say why.
- **Name the software.** If you called a function that someone else wrote, give the function, its package, and the version. Name the algorithm that its documentation names, not the one that you expect it to use.
- **Change both together.** When you change the code, change the description too, in the same commit if one repository holds both.

The following sentences describe the use of R’s [`uniroot()`](https://rdrr.io/r/stats/uniroot.html) function:

> ❌ We found the zero by bisection.
>
> ✅ We found the zero of $\realvar^2 - 2$ between 1 and 2 with the [`uniroot()`](https://rdrr.io/r/stats/uniroot.html) function in the `stats` package of R, version 4.6.2. We set `tol`, the error that we accept, to 0.00000001, and kept the default of at most 1,000 repeats. The function uses a method by Richard Brent, which combines bisection with interpolation ([Wikipedia contributors 2026b](#ref-wikipedia_brents_method)).

The ❌ sentence is wrong about the method. The [help page of `uniroot()`](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/uniroot.html) says that the function follows Brent’s book, and it gives the default of every setting.

Back to top

## References

Knuth, Donald E., Tracy Larrabee, and Paul M. Roberts. 1987. *Mathematical Writing*. <https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf>.

Pineau, Joelle, Philippe Vincent-Lamarre, Koustuv Sinha, et al. 2021. “Improving Reproducibility in Machine Learning Research (a Report from the NeurIPS 2019 Reproducibility Program).” *Journal of Machine Learning Research* 22 (164): 1–20. <https://jmlr.org/papers/v22/20-303.html>.

Wikipedia contributors. 2026a. *Bisection Method — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Bisection_method>.

Wikipedia contributors. 2026b. *Brent’s Method — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Brent%27s_method>.

Wikipedia contributors. 2026c. *Intermediate Value Theorem — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Intermediate_value_theorem>.

Wikipedia contributors. 2026d. *Pseudocode — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Pseudocode>.

Wiktionary contributors. 2026. *Pseudocode — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/pseudocode>.
