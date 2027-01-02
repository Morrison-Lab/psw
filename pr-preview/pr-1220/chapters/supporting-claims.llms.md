# Supporting claims

Code

Published

Last modified: 2027-01-02 00:52:18 (PST)

> **NOTE:**
>
> Two AI tools drafted this chapter. GitHub Copilot drafted the introduction to “Why claims need support” and the kinds of claim in “What constitutes adequate support”. Claude, an AI model made by Anthropic, drafted the rest. The author reviews each change to the chapter before it is published.

Support every claim in scientific writing with a citation to a relevant source, with data, or with an argument that the reader can check. The [Citations and evidence](../chapters/citations-evidence.llms.md) chapter defines [citation](../chapters/citations-evidence.llms.md#def-citation)s and [evidence](../chapters/citations-evidence.llms.md#def-evidence), and says how to choose, cite, and link the sources.

# 1 Why claims need support

Scientific writing aims to convey truthful, verifiable information. Unsupported claims undermine this goal in several ways:

- **Credibility**: Readers cannot assess the reliability of assertions without knowing their basis
- **Verification**: Claims without support cannot be independently verified or challenged
- **Reproducibility**: Other researchers need sources to understand the foundation of your work
- **Intellectual honesty**: Proper attribution gives credit where it is due and distinguishes your original contributions from existing knowledge
- **Learning pathway**: Citations provide readers a roadmap to learn more about a topic

When you make a claim, you are asking readers to accept it as true. They deserve to know why they should trust that claim.

**Claim only what the argument needs.** Each step of a [logical argument](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-logical-argument) uses earlier claims to support a new one. A claim that says more than the step uses causes one of two problems:

- If the extra part is false, a reader who notices the error has a reason to reject the whole argument, even when a weaker claim would have supported the same step.
- If the extra part is true, the reader still has to check that part, and then has to look for a step that uses it.

Words that often add an unused claim include “only”, “always”, “all”, “no”, and “exactly”. To test such a word:

1.  Find the step that uses the claim.
2.  Delete the word, or replace it with a weaker one.
3.  Read the step again. If the step still follows, keep the weaker claim.

Keep the stronger claim if a later step uses it. If the stronger claim is a finding that you want to report, state the finding separately, with its own support.

This rule is about the claims that a step uses, not about the statement that you set out to prove. For that statement, the [Avoid vague and metaphorical language](../chapters/word-choice.llms.md#avoid-vague-and-metaphorical-language) section gives the opposite advice: state a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) at the generality it holds, no narrower than its argument needs.

> **NOTE:**
>
> **Example 1 (Removing a true claim that the proof does not use)**  
>
> An author wants to show that a [stationary point](https://morrison-lab.github.io/vcods/optimization-optimality.html#def-stationary-point) need not be a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer). The author’s example is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f(x) = x^3$ at $x = 0$:
>
> > ❌ The derivative $3x^2$ equals zero only at $x = 0$, so $0$ is a stationary point. The value $f(-1) = -1$ is less than $f(0) = 0$, so $0$ is not a global minimizer.
> >
> > ✅ The derivative $3x^2$ equals zero at $x = 0$, so $0$ is a stationary point. The value $f(-1) = -1$ is less than $f(0) = 0$, so $0$ is not a global minimizer.
>
> The claim with “only” is true. The word adds that the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is not zero at any other point, and neither sentence of the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) uses that fact. The word would belong in a proof that the function has no other stationary point.

> **NOTE:**
>
> **Example 2 (Removing a false claim that the explanation does not need)**  
>
> Suppose that a clinic surveys all of its patients. Its records show that 40% of the patients with diabetes answered, and 60% of the other patients answered. The author explains why the survey gives too low a [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of patients with diabetes:
>
> > ❌ No patient with diabetes answered the survey, so the proportion with diabetes is lower among the respondents than among all the patients.
> >
> > ✅ A smaller share of the patients with diabetes than of the other patients answered the survey, so the proportion with diabetes is lower among the respondents than among all the patients.
>
> Both versions reach the same true [conclusion](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-conclusion). The ❌ version supports that conclusion with a false claim, because 40% of the patients with diabetes did answer. The conclusion needs only one fact: the share who answered was smaller among the patients with diabetes than among the other patients. The ✅ version claims only that fact.

In the next chapter, the [What makes a citation relevant](../chapters/citations-evidence.llms.md#what-makes-a-citation-relevant) section limits a claim by its source instead of by its use: claim no more than the cited source shows.

# 2 What constitutes adequate support

Different types of claims require different types of support:

## 2.1 Empirical claims

Claims about observable phenomena or data should be supported by:

- Direct presentation of the data (tables, figures, statistical analyses)
- Citations to published studies that collected the relevant data
- Description of experimental methods that generated the evidence
- Links to publicly accessible datasets

## 2.2 Theoretical claims

Claims about concepts, models, or interpretations should be supported by:

- Citations to papers that developed or validated the theory
- Logical arguments with clearly stated premises
- Mathematical derivations or proofs
- References to review articles that synthesize relevant theoretical work

## 2.3 Methodological claims

Claims about appropriate methods or best practices should be supported by:

- Citations to methodological papers or textbooks
- Empirical evidence of method performance
- Expert consensus statements
- Validation studies

## 2.4 Common knowledge

Not every statement requires citation. Well-established facts that are common knowledge within your field (for example, “DNA is a double helix” in molecular biology) can be stated without citation. However, when in doubt, provide a citation—over-citing is preferable to under-citing.

## 2.5 Back each claim with an example or a linked result

In teaching notes, a claim about what a method does is an empirical or a theoretical claim like any other. Back it on the page: add an example that shows the behavior on real data, or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) whose proof establishes it, and link the claim’s words to that example or result, as the [Link the words, not a trailing citation](../chapters/citations-evidence.llms.md#link-the-words) section asks. A claim with nothing behind it asks the reader to take the method’s behavior on trust, and a reader who has never seen the behavior cannot check it or recognize it in their own data.

The same holds for every mathematical or statistical claim that the page does not prove right after stating it (Ezra, 2026-12-03). Link the claim’s words to the [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) that proves it, wherever that result is: on the same page, on another page of the same site, or on a prerequisite site ([mcs](https://morrison-lab.github.io/mcs/), [mds](https://morrison-lab.github.io/mds/), [pds](https://morrison-lab.github.io/pds/), or [sds](https://morrison-lab.github.io/sds/)). When no result anywhere proves the claim, cite a source that does, with a locator such as a section or theorem number, and file an issue to add the result to the site that owns its topic. A claim whose proof follows at once needs no link. No automated check enforces this rule, because deciding whether a sentence states a result takes meaning, not pattern matching, so a reviewer reads for it.

> **NOTE:**
>
> **Example 3 (Backing the offsetting-weights claim with an example)**  
>
> > ❌ Source: `Correlated features, for example, can take large but offsetting weights.`
> >
> > ✅ Source: `Correlated features, for example, can [take large but offsetting weights](#exm-correlated-offsetting-weights).`
>
> The machine learning notes’ [regularization page](https://morrison-lab.github.io/lds/chapters/regularization.html) made the ❌ claim with nothing on the page to back it. The ✅ version links the claim to an example on the same page. That example fits players’ salaries in the [`Hitters` data](https://morrison-lab.github.io/lds/chapters/subset-selection.html#dat-hitters) ([James et al. 2021](#ref-james2021islr2)) on two standardized features, career at-bats and career hits, which are almost perfectly correlated. On both features, least squares gives slopes several times larger than the slope on hits alone, with opposite signs, and their sum is close to that single slope. A figure of the slope pairs from bootstrap samples shows them spread along the line where the two slopes sum to that single slope.

> **NOTE:**
>
> **Example 4 (Linking a stated result to its proof on a prerequisite site)**  
>
> > ❌ Source: `Newton's method needs no step size, and it reaches the minimizer of a quadratic cost in one step.`
> >
> > ✅ Source: `Newton's method needs no step size, and it [reaches the minimizer of a quadratic cost in one step](https://morrison-lab.github.io/vcods/optimization-newton.html#thm-newton-quadratic).`
>
> The machine learning notes’ [gradient descent page](https://morrison-lab.github.io/lds/chapters/gradient-descent.html) stated the ❌ claim in a remark and proved it nowhere on the page. The math notes prove it as a theorem, so the ✅ version links the claim’s words to that theorem. The first half of the sentence needs no link: the update rule of Newton’s method has no step size in it.

## 2.6 Check each argument for a fallacy

A [logical argument](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-logical-argument) gives a reader a reason to accept its [conclusion](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-conclusion) only if its [premises](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-premise) are true and the conclusion follows from them. Before you publish an argument, check it for a [fallacy](#def-fallacy).

> **NOTE:**
>
> **Definition 1 (Fallacy)** A **fallacy** is a flaw in reasoning that leaves a [logical argument](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-logical-argument) without the support it claims for its [conclusion](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-conclusion) ([Wiktionary contributors 2026c](#ref-wiktionary_fallacy)).

Four [fallacies](#def-fallacy) turn up often enough in technical prose to check for by name. A reviewer who finds one should quote the sentence where the reasoning breaks, and name the word, option, premise, or missing step at fault.

### 2.6.1 Keep each word in one sense

> **NOTE:**
>
> **Definition 2 (Equivocation)** **Equivocation** is the [fallacy](#def-fallacy) of using one word in two senses within one [logical argument](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-logical-argument), as if both senses were the same ([Wiktionary contributors 2026b](#ref-wiktionary_equivocation)).

> **NOTE:**
>
> **Example 5 (Two senses of “precision”)**  
>
> A [classifier](https://morrison-lab.github.io/lds/chapters/anatomy.html#def-classification) flags the men who are likely to have heart disease.
>
> > ❌ The classifier’s predicted probabilities vary little from one [training set](https://morrison-lab.github.io/lds/chapters/first-model.html#def-training-set) to the next, so it has high precision. Because it has high precision, most of the men it flags have heart disease.
> >
> > ✅ The classifier’s predicted probabilities vary little from one training set to the next. Of the 856 men it flags, 126 have heart disease, so its estimated [precision](https://morrison-lab.github.io/lds/chapters/metrics.html#def-precision) is about 0.15.
>
> In the first ❌ sentence, “precision” means [the reciprocal of a variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-precision). In the second, it means [the fraction of flagged cases that are truly positive](https://morrison-lab.github.io/lds/chapters/metrics.html#def-precision). A classifier’s probabilities can vary little between training sets while it flags mostly men without heart disease, so the first sentence does not support the second. The counts come from [a figure](https://morrison-lab.github.io/lds/chapters/metrics.html#fig-gl-precision) in the machine learning notes, and the claim that the probabilities vary little is made up for this example. The same notes warn about [the two senses](https://morrison-lab.github.io/lds/chapters/bias-variance.html#rem-accuracy-classification).

To test an argument for [equivocation](#def-equivocation), replace each use of a repeated technical word with the word’s definition. If no single definition fits every use, the argument switched senses partway through. The [Give a technical word one meaning](../chapters/word-choice.llms.md#give-a-technical-word-one-meaning) section prevents the problem at its root, by giving each concept its own name.

### 2.6.2 Do not force a choice between two options

> **NOTE:**
>
> **Definition 3 (False dichotomy)** A **false dichotomy** is the [fallacy](#def-fallacy) of treating two options as the only ones, or as unable to hold together, when a third option exists or both could hold ([Wiktionary contributors 2026d](#ref-wiktionary_false_dichotomy)).

> **NOTE:**
>
> **Example 6 (Explaining a large prediction error)**  
>
> A line predicts a car’s fuel economy from its number of cylinders.
>
> > ❌ At four cylinders, the line’s estimated [expected squared error](https://morrison-lab.github.io/lds/chapters/anatomy.html#rem-prediction-error-expected) is 34.18, so either its squared [bias](https://morrison-lab.github.io/lds/chapters/bias-variance.html#def-bias) or its [variance](https://morrison-lab.github.io/lds/chapters/bias-variance.html#def-variance) makes up most of the error. Its estimated squared bias is only 0.32, so its variance makes up most of the error.
> >
> > ✅ At four cylinders, the line’s estimated expected squared error is 34.18. Its estimated squared bias is 0.32, and its estimated variance is 1.86. The rest, about 32, is the variance of the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise).
>
> These estimates come from [an example](https://morrison-lab.github.io/lds/chapters/bias-variance.html#exm-bias-variance-decomposition) in the machine learning notes. The expected squared error is [the sum of three terms](https://morrison-lab.github.io/lds/chapters/bias-variance.html#thm-bias-variance-decomposition), so the squared bias and the variance can both be small parts of that sum. The ❌ version leaves out the noise, which is most of the error, and reaches a false [conclusion](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-conclusion).

Before you write “either … or”, ask whether both options could hold at once, and whether some third option could hold instead. If the answer to either question is yes, name each plausible option, and give evidence about each one separately.

### 2.6.3 Support a conclusion with something other than itself

> **NOTE:**
>
> **Definition 4 (Begging the question)** **Begging the question** is the [fallacy](#def-fallacy) of assuming a [logical argument](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-logical-argument)’s [conclusion](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-conclusion) in one of its [premises](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-premise) ([Wiktionary contributors 2026a](#ref-wiktionary_begging_the_question)).

> **NOTE:**
>
> **Example 7 (Assuming the claim in a proof by induction)**  
>
> > ❌ To prove that $2 + 5 + \dots + (3n - 1) = n(3n + 1)/2$ for every positive integer $n$, assume that the formula holds for every positive integer. Then it holds for the next integer too, so it holds for every positive integer.
> >
> > ✅ The formula holds for 1, because both sides equal 2. Let $k$ be an arbitrary positive integer, and assume that the formula holds for $k$. Adding the next term, $3k + 2$, to both sides gives $(k + 1)(3k + 4)/2$ on the right, so the formula holds for $k + 1$ too. By [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), it holds for every positive integer.
>
> The ❌ version assumes the whole claim in its first sentence. The ✅ version assumes the claim for one arbitrary integer, and then shows that it holds for the next one. The mathematics notes list [this mistake](https://morrison-lab.github.io/mcs/chapters/induction.html#rem-induction-mistakes) among the common ones in proofs by induction.

To test an argument for [begging the question](#def-begging-the-question), ask what reason a reader has to accept each [premise](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-premise). If the only reason for a premise is the [conclusion](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-conclusion) itself, the argument begs the question. A [circular definition](../chapters/defining-terms.llms.md#common-pitfalls-to-avoid) makes a similar mistake, by using a word to explain itself.

### 2.6.4 Draw only conclusions that follow

> **NOTE:**
>
> **Definition 5 (Non sequitur)** A ***non sequitur*** is a [conclusion](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-conclusion) that does not follow from its [premises](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-premise) ([Wiktionary contributors 2026e](#ref-wiktionary_non_sequitur)).

Write “so” or “therefore” only when the [premises](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-premise) [logically entail](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-logical-entailment) the [conclusion](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-conclusion). The [binary outcome example](../chapters/referring-to-terms.llms.md#exm-deductive-connective) shows a “so” that fails this test. The name [*non sequitur*](#def-non-sequitur) also has a second sense, a sentence that changes the topic with no link. [Another rule](../chapters/conciseness.llms.md#connect-each-sentence-to-the-one-before) shows how to link such a sentence to the text before it.

## 2.7 Check each summary against the text it summarizes

A summary restates a document, or part of one, in fewer words. Common summaries are:

- an abstract;
- a list of key points;
- a heading or a slide title that states a finding;
- the first sentence of a figure caption;
- a concluding paragraph.

Treat each summary as a new claim, even when you wrote it from text that you have already checked. To save words, a summary leaves out details, and those details often limit the claim. Without them, the short version can say more than the text does.

The abstract is the section of a research article that readers are most likely to read, but it does not always match the rest of the article ([Pitkin et al. 1999](#ref-pitkin1999accuracy), Abstract). The study that reported this problem sampled abstracts that six medical journals published in 1996 and 1997. Some abstracts gave data that disagreed with the article or did not appear in it. The percentage of such abstracts differed among the journals, from 18% at one journal to 68% at another.

To check a summary, read it beside the passage that it summarizes, and compare:

- **What was studied:** the summary describes the same group, place, and period as the text. A finding about a group need not hold in a larger group, or in one part of the group.
- **Strength:** “may” has not become “does”, and an association has not become an effect.
- **Numbers:** each number matches the text, and each percentage or count still refers to the same total.
- **Limitations:** the summary does not claim anything that a stated limitation leaves in doubt. If the text says that an unmeasured cause could explain the association between a treatment and an improvement, the summary does not say that the treatment caused the improvement.
- **New words:** the text supports each “all”, “only”, “first”, and “most” that the summary adds.

When the full claim does not fit, make a weaker claim that is true without the missing detail. Do not keep the strong claim and drop its limits.

When you correct the text, reread every summary of it. A summary does not change when its source does.

The same comparison applies when you summarize someone else’s work: [claim no more than the cited source shows](../chapters/citations-evidence.llms.md#what-makes-a-citation-relevant).

> **NOTE:**
>
> **Example 8 (Summarizing a finding about trial reports)**  
>
> A review article contains this passage:
>
> > One study appraised 72 reports, published in December 2006, of randomized trials whose primary result was not statistically significant. In 42 of the reports (58%), the Conclusions section of the abstract stressed a benefit of the treatment or drew attention away from the nonsignificant result ([Boutron et al. 2010](#ref-boutron2010reporting), Abstract).
>
> The author then writes a key point for the first page of the review:
>
> > ❌ Most abstracts of randomized trials exaggerate the benefit of the treatment.
> >
> > ✅ Of 72 reports from December 2006 of randomized trials with a nonsignificant primary result, 42 had abstract Conclusions that stressed a benefit of the treatment or drew attention away from that result.
>
> The ❌ key point claims more than the passage does:
>
> - It covers every kind of randomized trial. The passage describes trials with a nonsignificant primary result.
> - It reads as a statement about trials today. The reports are from December 2006.
> - It mentions only abstracts that exaggerate a benefit. The passage also counts abstracts that drew attention away from the nonsignificant result.
>
> The ✅ key point keeps the kind of trial, the date, and both kinds of wording. It leaves out the percentage and the citation, and it is still true without them.

# 3 Compare the whole group before you write a superlative

A superlative puts one member of a group ahead of every other member, as in “the most common cause” or “the largest study”. Facts about that one member are rarely enough to support the superlative: a cause can be common without being the most common.

Before you write a superlative:

1.  **Name the group and the measure.** “The largest hospital” could mean the hospital with the most beds or the one with the most patients, in a city or in a country.
2.  **Compare every member of the group.** Count or measure each member yourself, or cite a source that did. You can skip the comparison in one case: when each person makes only one choice, a choice that more than half of the people made is the most common one.
3.  **Look at the member in second place.** If the top two are close, give both values. If they are tied, say so. If the values come from a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample), claim the order only for that sample, unless an analysis supports the same order in the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population).

If you cannot make or find the comparison, drop the superlative. Give the value for the one member that you know about, or delete the claim. Do not fall back on “one of the most common”: that phrase still ranks the member, and it does not say how high.

Two kinds of claim need more care:

- **“Most” and “most common”:** “Most students chose A” says that more than half of the students chose A. “A was the most common choice” says only that more students chose A than chose any other answer. When there are three or more answers, the most common one can have fewer than half of the students.
- **“The first study” and “the only study”:** you cannot inspect every study that exists, so say what your search found. The [Say what the studies leave unanswered](../chapters/literature-reviews.llms.md#state-the-gap) section gives the wording.

A superlative that you copy from a source becomes your own claim. The source may state the superlative as background, with no comparison behind it. Find the comparison, check that it covers your group and your period, and cite the source that made it.

> **NOTE:**
>
> **Example 9 (Reporting the most common eye color)**  
>
> The [`HairEyeColor` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/HairEyeColor.html) in R count the eye colors of 592 statistics students. The survey took place at the University of Delaware.
>
> > ❌ Most of the students had brown eyes.
> >
> > ✅ Brown was the most common eye color among the 592 students, slightly ahead of blue: 220 students (37.2%) had brown eyes, and 215 (36.3%) had blue eyes.
>
> The ❌ version is false, because 372 of the 592 students had eyes of another color. The ✅ version names the group and gives the count for the color in second place. A reader can see that brown led by only 5 students, so the survey gives little reason to expect the same order at another university.

# 4 Explain every arbitrary analysis choice

An analysis choice is arbitrary when the data do not force it and another defensible value exists. Common arbitrary choices include:

- bin edges and widths;
- smoothing bandwidths and spans;
- thresholds and cutoffs;
- random seeds;
- splits into training and test data;
- subsets, exclusions, and transformations;
- grids of tuning-parameter values.

Each one is a claim that this value suits the analysis, so it needs support like any other claim. Every time you make an arbitrary analysis choice, explain the decision in detail in the prose next to it (Ezra, 2026-11-03). The explanation states:

- what you chose;
- what the alternatives were;
- why you chose this one, with numbers from the data where they bear on it.

If you cannot give a reason for a choice, remove the choice.

> **NOTE:**
>
> **Example 10 (Removing an unexplained binning choice)** The [logistic regression figure](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#fig-logistic-regression) in the DATA 571 notes plots the proportion of men with coronary heart disease against age at enrollment, in the Western Collaborative Group Study data. An earlier version grouped the ages into bins, and its caption listed the bins without saying why they were there:
>
> > ❌ … with the proportion of men who had coronary heart disease in each age group … The groups are ages 39 to 41, 42 to 44, 45 to 47, 48 to 50, 51 to 53 and 54 to 59.
>
> The data did not force the bins. Each age from 39 to 59 has between 17 and 144 men in each behavior pattern, enough to estimate a proportion at each age, and neither the caption nor the commit that added the bins said why the groups were three years wide, or why the last one was six. So the bins were removed, and the figure now plots one proportion per age:
>
> > ✅ … with the proportion of men who had coronary heart disease at each age …
>
> Had the bins stayed, the prose would have needed to give their edges, the widths considered, and a reason drawn from the data, such as the number of men in each bin.

# 5 Correct a wrong value instead of warning about it

When you find a wrong value in your own work, correct the value itself. The same rule holds for a wrong table row, formula, or command. A warning near the value, or elsewhere in the document, is not a correction. A reader may copy the value and never see the warning. A coauthor who does see the warning may assume that someone has fixed the error.

If you only suspect that a value is wrong, check it against its source first. If the source confirms the value, keep it.

Some values are neither right nor wrong until you name a condition. Keep such a value, and state the condition where a reader who copies the value will copy it too:

- **The value is incomplete.** Suppose that a table counts the cases in 2026, and December is still missing. Head the column “January to November 2026”, not “2026”.
- **The value holds only in some situations.** Suppose that a command works only on Windows. Put a comment that says “Windows only” on a line of its own, right before the command.

If you know that a value is wrong but not what the right one is, delete the value. Say in its place that it is missing, and why.

Two kinds of file keep their wrong values:

- **Raw data, which are the data as first recorded.** Keep the raw data file unchanged ([Wilson et al. 2017](#ref-wilson2017good), Data management). Write code that replaces each wrong value in a prepared copy, or marks it as missing when you do not know the right one. Tell readers to use the prepared copy, and list the wrong values in the [data dictionary](../chapters/software-text.llms.md#data-dictionary).
- **An old version of data or code that you shared.** Publish a corrected version, and name it in a warning on the old one. The [Correct every copy that you control](../chapters/published-corrections.llms.md#correct-every-copy) section gives the reason.

An error in a paper that a journal has published needs more steps, which the [Correcting a published paper](../chapters/published-corrections.llms.md) chapter gives.

> **NOTE:**
>
> **Example 11 (Correcting two rows of a table)**  
>
> A [data file](https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data) in the UCI Machine Learning Repository holds measurements of iris flowers. The repository’s [notes on the data](https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.names) say that rows 35 and 38 have errors. The notes also give the right values. Suppose that an author copies the two rows from the file into a report, and then reads the notes.
>
> > ❌ [Table 1](#tbl-iris-wrong) gives the measurements of two flowers.
> >
> > | Row | Sepal length | Sepal width | Petal length | Petal width |
> > |----:|-------------:|------------:|-------------:|------------:|
> > |  35 |          4.9 |         3.1 |          1.5 |         0.1 |
> > |  38 |          4.9 |         3.1 |          1.5 |         0.1 |
> >
> > Table 1: Measurements of two iris flowers, in centimeters.
> >
> > The petal width in row 35 should be 0.2. In row 38, the sepal width should be 3.6, and the petal length should be 1.4.
> >
> > ✅ [Table 2](#tbl-iris-right) gives the measurements of two flowers.
> >
> > | Row | Sepal length | Sepal width | Petal length | Petal width |
> > |----:|-------------:|------------:|-------------:|------------:|
> > |  35 |          4.9 |         3.1 |          1.5 |         0.2 |
> > |  38 |          4.9 |         3.6 |          1.4 |         0.1 |
> >
> > Table 2: Measurements of two iris flowers, in centimeters.
> >
> > The table corrects three values from the repository’s data file, as the repository’s notes say to do.
>
> A reader who copies the ❌ table gets three wrong numbers, even though the author knew the right ones. A reader who copies the ✅ table gets the right numbers, with or without the sentence that follows it. That sentence tells anyone who compares the table with the file why the two differ.

# 6 Do not substitute flippancy for support

Some phrases assert that a claim needs no support instead of supplying any:

- “it is obvious that”
- “clearly, it follows that”
- “it should be familiar to you that”
- “the familiar formula”
- “of course”
- “as everyone knows”

The problem is the appeal, not the individual words. “Clearly” is fine as an adverb of manner (“the methods section clearly describes the sampling frame”), and “of course” is fine when it flags an assumption you have already established. Each becomes a problem only when it stands in for an argument you have not made.

These phrases do no work for the reader. A reader who already knows the result gains nothing from being told that it is familiar, and a reader who does not is told that the gap is their own fault, without being given any way to close it. They also cost the writer something. Working a step out is how you find out whether it holds; calling it obvious settles the question by assertion, and leaves any error in the step where it is. So if you cannot supply a derivation or a citation for a step, treat that as a reason to work the step out, not as a reason to call it obvious.

## 6.1 Replace an appeal to obviousness with support

Replace such phrases with one of the following:

- **A direct derivation.** Show the intermediate steps, or state which identity or algebraic manipulation takes you from one line to the next.
- **A specific citation.** Name the source that establishes the result, and give a chapter, section, page, or equation number whenever the source is long enough that a bare citation would leave the reader searching.
- **A cross-reference.** When you established the result earlier in the same document, point to it by number (see [Defining terms clearly](../chapters/defining-terms.llms.md) for the Quarto cross-reference syntax).

Deleting the phrase and keeping the claim is also usually an improvement: “the log-likelihood function is a sum of three terms” makes the same claim about the log-likelihood function as “the log-likelihood function is obviously a sum of three terms”, and it invites the reader to check the claim rather than to defer to it.

> **NOTE:**
>
> **Example 12 (Replacing an appeal to familiarity)**  
>
> > ❌ Substituting the normal density function into the likelihood function gives the familiar three-term formula.
> >
> > ✅ For an independent sample $x_1, \ldots, x_n$ from a normal distribution with mean $\mu$ and variance $\sigma^2$, substituting the normal density function into the likelihood function and taking logarithms gives $$\ell(\mu, \sigma^2) =
> > -\frac{n}{2}\log(2\pi)
> > - \frac{n}{2}\log\left(\sigma^2\right)
> > - \frac{1}{2\sigma^2}\sum_{i=1}^{n}\left(x_i - \mu\right)^2.$$ The three terms are, in order:
> >
> > - a constant that does not involve the parameters;
> > - a term that depends on $\sigma^2$ but not on $\mu$;
> > - the sum of squared deviations of the data from $\mu$, divided by $-2\sigma^2$.
>
> The second version gives the reader the formula and where it came from, so they can check the algebra themselves. The first version asks them to take the writer’s word for it, and offers no help to anyone who has not seen the result before.

## 6.2 “Trivial” and “trivially”

“Trivial” and “trivially” usually work the same way: they announce that a step is too small to write down, which relieves the writer of writing it down. Treat them as a prompt to check the step, and to write it out if it takes only a line.

The word has one defensible use, which is describing how a general expression reduces to a simpler one in a special case. For example, a weighted average reduces to an ordinary average when all of the weights are equal. Even in that use, “minimal case” or “degenerate case” names the situation more precisely, and avoids the dismissive tone that “trivial” carries.

Back to top

## References

Boutron, Isabelle, Susan Dutton, Philippe Ravaud, and Douglas G. Altman. 2010. “Reporting and Interpretation of Randomized Controlled Trials with Statistically Nonsignificant Results for Primary Outcomes.” *JAMA* 303 (20): 2058–64. <https://doi.org/10.1001/jama.2010.651>.

James, Gareth, Daniela Witten, Trevor Hastie, and Robert Tibshirani. 2021. *An Introduction to Statistical Learning: With Applications in r*. 2nd ed. Springer. <https://doi.org/10.1007/978-1-0716-1418-1>.

Pitkin, R. M., M. A. Branagan, and L. F. Burmeister. 1999. “Accuracy of Data in Abstracts of Published Research Articles.” *JAMA* 281 (12): 1110–11. <https://doi.org/10.1001/jama.281.12.1110>.

Wiktionary contributors. 2026a. *Begging the Question — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/begging_the_question>.

Wiktionary contributors. 2026b. *Equivocation — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/equivocation>.

Wiktionary contributors. 2026c. *Fallacy — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/fallacy>.

Wiktionary contributors. 2026d. *False Dichotomy — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/false_dichotomy>.

Wiktionary contributors. 2026e. *Non Sequitur — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/non_sequitur>.

Wilson, Greg, Jennifer Bryan, Karen Cranston, Justin Kitzes, Lex Nederbragt, and Tracy K. Teal. 2017. “Good Enough Practices in Scientific Computing.” *PLOS Computational Biology* 13 (6): e1005510. <https://doi.org/10.1371/journal.pcbi.1005510>.
