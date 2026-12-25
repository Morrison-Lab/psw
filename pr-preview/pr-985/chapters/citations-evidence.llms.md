# Citations and evidence

Code

Published

Last modified: 2026-12-25 10:03:42 (PST)

Every claim in scientific writing should be supported by either citations to relevant sources or direct evidence from data or experiments. This principle is fundamental to maintaining credibility, enabling verification, and building on the accumulated knowledge of the scientific community.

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

Later on this page, the [What makes a citation relevant](#what-makes-a-citation-relevant) section limits a claim by its source instead of by its use: claim no more than the cited source shows.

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

In teaching notes, a claim about what a method does is an empirical or a theoretical claim like any other. Back it on the page: add an example that shows the behavior on real data, or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) whose proof establishes it, and link the claim’s words to that example or result, as the [Link the words, not a trailing citation](#link-the-words) section asks. A claim with nothing behind it asks the reader to take the method’s behavior on trust, and a reader who has never seen the behavior cannot check it or recognize it in their own data.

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

The same comparison applies when you summarize someone else’s work: [claim no more than the cited source shows](#what-makes-a-citation-relevant).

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

# 3 Explain every arbitrary analysis choice

An analysis choice is arbitrary when the data do not force it and another defensible value exists. Common arbitrary choices include:

- bin edges and widths;
- smoothing bandwidths and spans;
- thresholds and cutoffs;
- random seeds;
- splits into training and test data;
- subsets, exclusions, and transformations;
- grids of tuning-parameter values.

Each one is a claim that this value suits the analysis, so it needs support like any other claim. Every time you make an arbitrary analysis choice, explain the decision in the prose next to it (Ezra, 2026-11-03). The explanation states:

- what you chose;
- what the alternatives were;
- why you chose this one, with numbers from the data where they bear on it.

If you cannot give a reason for a choice, remove the choice.

> **NOTE:**
>
> **Example 9 (Removing an unexplained binning choice)** The [logistic regression figure](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#fig-logistic-regression) in the DATA 571 notes plots the proportion of men with coronary heart disease against age at enrollment, in the Western Collaborative Group Study data. An earlier version grouped the ages into bins, and its caption listed the bins without saying why they were there:
>
> > ❌ … with the proportion of men who had coronary heart disease in each age group … The groups are ages 39 to 41, 42 to 44, 45 to 47, 48 to 50, 51 to 53 and 54 to 59.
>
> The data did not force the bins. Each age from 39 to 59 has between 17 and 144 men in each behavior pattern, enough to estimate a proportion at each age, and neither the caption nor the commit that added the bins said why the groups were three years wide, or why the last one was six. So the bins were removed, and the figure now plots one proportion per age:
>
> > ✅ … with the proportion of men who had coronary heart disease at each age …
>
> Had the bins stayed, the prose would have needed to give their edges, the widths considered, and a reason drawn from the data, such as the number of men in each bin.

# 4 Do not substitute flippancy for support

Some phrases assert that a claim needs no support instead of supplying any:

- “it is obvious that”
- “clearly, it follows that”
- “it should be familiar to you that”
- “the familiar formula”
- “of course”
- “as everyone knows”

The problem is the appeal, not the individual words. “Clearly” is fine as an adverb of manner (“the methods section clearly describes the sampling frame”), and “of course” is fine when it flags an assumption you have already established. Each becomes a problem only when it stands in for an argument you have not made.

These phrases do no work for the reader. A reader who already knows the result gains nothing from being told that it is familiar, and a reader who does not is told that the gap is their own fault, without being given any way to close it. They also cost the writer something. Working a step out is how you find out whether it holds; calling it obvious settles the question by assertion, and leaves any error in the step where it is. So if you cannot supply a derivation or a citation for a step, treat that as a reason to work the step out, not as a reason to call it obvious.

Replace such phrases with one of the following:

- **A direct derivation.** Show the intermediate steps, or state which identity or algebraic manipulation takes you from one line to the next.
- **A specific citation.** Name the source that establishes the result, and give a chapter, section, page, or equation number whenever the source is long enough that a bare citation would leave the reader searching.
- **A cross-reference.** When you established the result earlier in the same document, point to it by number (see [Defining terms clearly](../chapters/defining-terms.llms.md) for the Quarto cross-reference syntax).

Deleting the phrase and keeping the claim is also usually an improvement: “the log-likelihood function is a sum of three terms” makes the same claim about the log-likelihood function as “the log-likelihood function is obviously a sum of three terms”, and it invites the reader to check the claim rather than to defer to it.

> **NOTE:**
>
> **Example 10 (Replacing an appeal to familiarity)**  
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

## 4.1 “Trivial” and “trivially”

“Trivial” and “trivially” usually work the same way: they announce that a step is too small to write down, which relieves the writer of writing it down. Treat them as a prompt to check the step, and to write it out if it takes only a line.

The word has one defensible use, which is describing how a general expression reduces to a simpler one in a special case. For example, a weighted average reduces to an ordinary average when all of the weights are equal. Even in that use, “minimal case” or “degenerate case” names the situation more precisely, and avoids the dismissive tone that “trivial” carries.

# 5 What makes a citation relevant

A relevant citation is one that actually supports the specific claim you are making.

## 5.1 Match the source to the claim

Common problems with citation relevance include:

- **Citing review papers indiscriminately**: While review papers are valuable for general background, cite the original research when making specific claims about particular findings
- **Citing papers that don’t address the claim**: Ensure the cited work actually discusses the point you’re making
- **Over-generalizing from narrow studies**: Don’t cite a study with limited scope to support a broad general claim
- **Using outdated sources**: When current knowledge has superseded older findings, cite more recent work
- **Claiming more than the source shows**: Make the claim no stronger than what the cited work reports. A report of a prototype that was built and dropped supports “a model was built for hiring”, not “models take part in hiring”. A study of scores used before trial supports a claim about pretrial decisions, not one about sentencing. Weaken the claim to what the source shows, or find a source for the stronger claim (lds#3728, a review of the ethics chapter’s citations, 2026-12-04).

A review of 28 studies of medical journals estimated that about one in four references was cited for a statement that it did not fully support ([Jergas and Baethge 2015](#ref-jergas2015quotation)).

To ensure relevance:

- Read the papers you cite (at least the relevant sections)
- Verify that the cited work actually supports your specific claim
- Cite the most direct source available
- When citing for general background versus specific claims, make the distinction clear

## 5.2 Keep the unit that the source counted

When you restate a number from a source, keep its unit: the kind of item that the source counted, such as papers, patients, or clinic visits. For a percentage, also keep the group that it is a percentage of. One paper can report many [p-values](https://morrison-lab.github.io/sds/inference.html#def-p-value), so “half of the papers” and “half of the p-values” are different claims, and a source that supports one may contradict the other. The unit often changes when a writer shortens the source’s sentence.

If you need the number in another unit, look for it in the source, or compute it from the source’s data. Do not get it by changing the noun.

The rule to [check each summary](#check-summaries) asks for the same care with the numbers in your own text.

> **NOTE:**
>
> **Example 11 (Restating a result about papers)**  
>
> Nuijten et al. ([2016](#ref-nuijten2016prevalence)) used a program to recalculate the [p-values](https://morrison-lab.github.io/sds/inference.html#def-p-value) in papers from eight psychology journals.
>
> > ❌ About half of the p-values did not match the [test statistic](https://morrison-lab.github.io/sds/inference.html#def-test-statistic) and degrees of freedom printed beside them.
> >
> > ✅ In about half of the papers where the program found test results, at least one p-value did not match the test statistic and degrees of freedom printed beside it.
>
> The study found a mismatch in 49.6% of those papers, but in only 9.7% of the p-values. The ❌ version puts the first percentage on the second noun, so it overstates the share of p-values about fivefold.

# 6 What makes a source trustworthy

Not all sources are equally reliable. Consider these factors when evaluating trustworthiness:

## 6.1 Peer review

Peer-reviewed publications in reputable journals have undergone expert scrutiny. This doesn’t guarantee correctness, but it provides a baseline level of quality control.

## 6.2 Reputation of authors and institutions

Work from recognized experts and well-regarded institutions tends to be more reliable, though this should not be the sole criterion.

## 6.3 Replication and consensus

Findings that have been replicated by independent groups or that represent scientific consensus are more trustworthy than isolated claims.

## 6.4 Transparency and reproducibility

Studies that:

- Clearly describe their methods
- Share their data and code
- Disclose potential conflicts of interest
- Have been successfully reproduced by others

are more trustworthy than those lacking these features.

## 6.5 Preprints and non-peer-reviewed sources

Preprints can be valuable for accessing cutting-edge research, but they have not undergone peer review. When citing preprints:

- Note that they are preprints
- Check whether a peer-reviewed version has since been published
- Exercise extra scrutiny of the methods and conclusions

## 6.6 Sources to generally avoid

Some sources typically lack the rigor needed for scientific writing:

- Wikipedia and general encyclopedias as the only source for a claim (cite them beside the primary source, as [Cite Wikipedia, beside the primary source](#cite-wikipedia-beside-the-primary-source) explains)
- Popular press articles about scientific findings (cite the original research instead)
- Blogs and social media posts (unless discussing public discourse or documenting specific claims made in those venues)
- Predatory or pay-to-publish journals without genuine peer review
- Retracted papers

# 7 Copy-paste with caution

Copying exact wording — whether from another writer or from your own earlier work, and even with a citation — can cause problems: plagiarism, if the wording is not clearly marked as a quotation, and a shift in voice that makes the text harder to read.

## 7.1 Decide whether to copy

A few guidelines:

- **Do not copy-paste prose from anyone who is not a coauthor** of the document you are currently writing. If you must reproduce someone else’s exact words, mark them as a direct quotation and cite the source.
- **Prefer paraphrasing over quoting.** Restating an idea in your own words, with a citation, usually reads better than a block quotation, and it shows that you understand the idea.
- **Do not recycle your own published text without thought.** Reusing passages from your earlier papers (self-plagiarism) can violate journal policies; cite the earlier work instead of repeating it.

A related case is repetition *within* your own document. When a passage you are tempted to copy already appears elsewhere, cross-reference it instead of repeating it: this keeps a single source of truth and improves concision.

## 7.2 Paraphrase in your own sentence structure

Rewording a source sentence by sentence is still copying. A sentence that keeps the source’s structure and trades its words for synonyms is the source’s sentence, not yours. A citation does not make the copy acceptable: the citation credits the idea, and readers still take the wording to be your own. Copying of this kind can go unrecognized. In a study of 262 students, tested before a class activity on plagiarism, only about one in five recognized a reworded copy with a correct citation as plagiarism ([Zwick et al. 2019](#ref-zwick2019), Evidence of student learning).

To paraphrase a source:

1.  Read the passage until you can explain it without looking at it.
2.  Close the source.
3.  Explain the idea from your notes, the mathematics, or the data, in sentences that you build yourself.
4.  Reopen the source. Check that your version keeps the meaning and does not repeat the wording.
5.  Cite the source, with a locator such as a section or page number.

Keep the source’s technical [term](../chapters/defining-terms.llms.md#def-term)s. A near-synonym for a technical term can change the claim. When the source’s exact words matter, [quote them](#quote-the-original) instead. Quote only the words that matter, and explain the rest yourself. When a passage follows the source’s order of ideas for more than a sentence, say so in a [source note](#adapting-another-courses-material), whether the source is a paper, a book, or another course.

> **NOTE:**
>
> **Example 12 (Paraphrasing a sentence about plagiarism)**  
>
> Suppose that two writers need the claim in this quotation:
>
> > Unintentional plagiarism frequently occurs in undergraduate writing assignments because students are unaware of the complexity of correct paraphrasing and citation rules. ([Zwick et al. 2019](#ref-zwick2019), Abstract)
>
> Each writer restates the sentence and cites the abstract (this example leaves out the repeated citations):
>
> > ❌ Accidental plagiarism often happens in college writing assignments because students do not know how complicated proper paraphrasing and citation rules are.
> >
> > ✅ Many undergraduates do not realize how many conditions a correct paraphrase or citation must meet, so their coursework often contains plagiarism that they did not intend.
>
> The ❌ version replaces words one at a time and keeps the order of every phrase in the source. The ✅ version makes the same claim in a sentence of its own, starting from the students instead of the plagiarism.

## 7.3 Trace every passage to its origin

For every passage in your draft, be able to say where it came from: your own reasoning, your own data, a source that you can name, or [common knowledge](#common-knowledge) in your field. A passage that you can neither derive nor trace is a warning sign. The passage may be another author’s sentence that you copied into old notes without a citation.

Text from an AI writing assistant may also contain another author’s sentences. A language model can memorize parts of the text that it was trained on: by querying one model, GPT-2, in a deliberate attack, researchers extracted hundreds of verbatim text sequences from its training data ([Carlini et al. 2021](#ref-carlini2021), Abstract). If a model returns a memorized sentence to you, the sentence itself does not show that it is a copy.

When you cannot trace a passage, do one of these:

- find the source, read it, and rewrite the passage from it with a citation;
- derive the claim yourself, and show the [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation) or the data;
- cut the passage.

> **NOTE:**
>
> **Example 13 (Replacing a claim that nobody can trace)**  
>
> A draft about hospital waiting times, which are strongly skewed, contains a sentence that no coauthor remembers writing:
>
> > ❌ A sample size of 30 is large enough for the usual [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) for a mean.
>
> The authors cannot find where the sentence came from, so they test the claim with a simulation:
>
> > ✅ We simulated 10,000 samples of size 30 from an [exponential distribution](https://morrison-lab.github.io/pds/random-variables.html#def-exponential), chosen because it is strongly skewed, like our waiting times. The 95% t interval for the mean contained the true mean in 93% of the samples (simulation standard error 0.3 percentage points), so for data this skewed, 30 [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) give slightly less than the stated coverage. The code and its random seed are in Supplement S1.
>
> The ❌ sentence sounds familiar, but familiarity is not a source. The ✅ sentences report what the authors did, and the shared code lets a reader repeat the simulation.

## 7.4 Compare a draft with its sources before sharing it

Before you share a draft, compare it with every source that you used, including web pages. Look for wording that you copied without noticing. For a short draft, read each passage beside its source. For a longer draft, use text-matching software, which lists the wording that a draft shares with other documents. Your university may provide such software, so ask your library which program you can use.

Read each match yourself, and decide what it needs:

- **Copied wording that you can replace:** explain the idea again [in your own sentences](#paraphrase-in-your-own-structure), with a citation.
- **Copied wording that must stay exact:** [quote it](#quote-the-original), with a citation.
- **A passage that is already quoted, with a citation:** leave it.
- **Wording that any author would use, such as a method’s name:** leave it.

Do not make a match disappear by swapping words. The reworded sentence is still the source’s sentence, and the software no longer warns you about it.

Do not judge a draft by its similarity percentage. Software finds similar text, but it cannot determine whether the text is plagiarized. In a test of 15 web-based programs, some programs helped to find plagiarism, but they missed some of it and sometimes flagged text that was not plagiarized ([Foltýnek et al. 2020](#ref-foltynek2020), Abstract).

A report with no matches does not show that a draft is original. A program can match only the documents that it searches, and it can miss a close paraphrase ([Foltýnek et al. 2020](#ref-foltynek2020), Disguising technique-based coverage). To check whether a program searches one of your sources, copy a sentence from the body of that source into a test file, and submit the file. A sentence from the abstract is a weaker test, because abstracts are often public when the full text is not. If the program does not match the sentence to that source, compare your draft with the source by hand. Repeat the test for each of your main sources.

A service can store the documents that it receives and share them with others ([Foltýnek et al. 2020, Conclusions and recommendations](#ref-foltynek2020)). Before you upload an unpublished draft, read the service’s storage policy and ask your coauthors whether they agree to the upload.

> **NOTE:**
>
> **Example 14 (Reading a similarity report)**  
>
> An author submits a draft about plagiarism software to a text-matching program. The program’s report gives a similarity of 2%, and it lists three matches with Foltýnek et al. ([2020](#ref-foltynek2020)):
>
> 1.  The draft says “The paper reports on a collaborative test of 15 web-based text-matching systems”, with a citation but no quotation marks.
> 2.  The draft quotes the words “clearly do not find all plagiarism”, with quotation marks and a citation.
> 3.  The draft uses the phrase “plagiarism detection”, which is in the paper’s title.
>
> Two authors respond to the report:
>
> > ❌ The similarity is only 2%, so I changed nothing.
> >
> > ✅ I rewrote the first passage as “To learn how much copying the software would report, the authors ran documents in eight languages through 15 text-matching programs”, and I kept its citation. I left the second passage, which is a marked quotation. I left the third, which is the usual name of the topic.
>
> The ❌ response relies on the percentage, so a copied sentence stays in the draft. The ✅ response gives a decision for each match.

## 7.5 Check bulk-drafted text before the rest of a draft

Some drafts contain long stretches of text that no current author wrote and that nobody has checked sentence by sentence. Examples are a chapter from an AI writing assistant, a set of old notes merged into a new document, and a section inherited from an earlier project. Check such text before the passages that you wrote yourself, because nobody on the team can say from memory where its wording came from. Finish the check before you build on the text.

To find such text, look in the document’s version history for long passages that were added all at once, and ask your coauthors how they drafted each section. For each passage:

1.  [Compare it with its likely sources](#compare-with-sources). If you do not know its sources, search the web for a few distinctive sentences in quotation marks.
2.  [Trace it to its origin](#trace-every-passage), even when the comparison finds no match.
3.  Rewrite copied wording, or quote it. Cite the source either way. A citation alone [does not make copied wording acceptable](#paraphrase-in-your-own-structure).
4.  Tell your coauthors about each copied passage that you found. Name the passage, its source, and how it entered the draft. Say which related text you have not checked yet.

The last step lets your coauthors look for other text with the same origin. If you already published a document that contains the copied passage, correct the published version too, and say there what you corrected. For a journal article, ask the editor to publish a correction.

> **NOTE:**
>
> **Example 15 (Reporting a copied passage to coauthors)**  
>
> One author finds copied sentences in a report’s background section. The section was assembled from old meeting notes. The author fixes the paragraph and then writes to the team:
>
> > ❌ I cleaned up the background section.
> >
> > ✅ Paragraph 2 of the background section repeated two sentences from Foltýnek et al. ([2020](#ref-foltynek2020), Abstract) without quotation marks. The sentences came from the meeting notes that we merged in March. I rewrote the paragraph from the paper and cited it. Paragraphs 3 to 5 came from the same notes, and I have not checked them yet.
>
> The ❌ message hides the copying, so nobody knows to check the other paragraphs. The ✅ message names the passage, the source, and the origin, and it says which paragraphs still need a check.

# 8 Link liberally

A link lets a reader check a claim or learn more without searching for the source themselves. When in doubt, add the link; leave one out only for a specific reason. Link these things whenever they appear:

- a [term](../chapters/defining-terms.llms.md#def-term) to the place where it is defined, in the same document or another one;
- a result to the theorem, equation or section that establishes it;
- a definition, theorem or named method to its [Wikipedia](https://www.wikipedia.org/) article, when one exists (see [Cite Wikipedia, beside the primary source](#cite-wikipedia-beside-the-primary-source));
- a cited source to its [DOI](https://www.doi.org/) or official URL;
- software, packages and datasets to their documentation or home page;
- a person named in the text, such as an instructor, an author, or the originator of a method, to their faculty or personal page, or to their [Wikipedia](https://www.wikipedia.org/) article when they have no page of their own, on the first mention in each page (Ezra, 2026-12-03);
- a mention of another course, such as a prerequisite in a syllabus, to that course’s page in a course catalog or course explorer (Ezra, 2026-11-12);
- a set of notes, a book, or a website named in the text, such as “the CSCI 481 notes”, to its home page, even when the same sentence links to one of its pages;
- a related section elsewhere in the document, instead of repeating its content;
- a back-reference, such as “as defined above” or “the model from the previous section”, to the content that it points back to.

A reader who skipped the earlier section, or who opened the page from a link to its middle, can jump to the content that a back-reference points to only if the back-reference is a link. Put the link on the words that name the target, once per paragraph. Where you can, use the target’s name instead of “above” or “earlier”, since a word that names a position becomes wrong when a later edit moves the content (see [Avoid forward references](../chapters/paper-organization.llms.md#avoid-forward-references)).

> **NOTE:**
>
> **Example 16 (Linking a reference back to earlier content)**  
>
> > ❌ The likelihood of the logistic regression model from the previous chapter is a product of Bernoulli probabilities.
> >
> > ✅ The likelihood of the [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression) model is a product of Bernoulli probabilities.
>
> In the ✅ version, the link takes the reader to the model’s definition.

In [Quarto](https://quarto.org/docs/authoring/cross-references.html), use a cross-reference such as `@def-confidence-interval` for a definition or result in the same document, so the link updates when numbering changes (see [Defining terms clearly](../chapters/defining-terms.llms.md)). For a target on another page, use an ordinary link to that page’s anchor.

A sentence saying that the notes already did something, such as “these notes have already fit this model” or “we showed earlier that the [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) is unbiased”, makes a claim about the notes themselves. Link the words that name the work to the place that did it, and read that place to confirm that it did what the sentence says (Ezra, 2026-11-12). If no place did it, the claim is false, and no link can repair it. Rewrite the sentence to state the fact or the assumption directly.

> **NOTE:**
>
> **Example 17 (Correcting a claim about a model that no page fits)**  
>
> An [exercise on support vector machines](https://morrison-lab.github.io/lds/chapters/svms.html#exr-linear-refresher) in the [DATA 571 notes](https://morrison-lab.github.io/lds/) opened with this claim:
>
> > ❌ Everything in this lecture is built on a linear (strictly, affine) classifier these notes have already fit. A logistic regression on two inputs returned …
> >
> > ✅ Everything in this lecture is built on a linear (strictly, affine) classifier, such as a logistic regression. Suppose a logistic regression fit on two inputs returned …
>
> No page of the notes fit a model with the [coefficients](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) that the exercise went on to list, so a reader who went looking for the fit would not find one. The ✅ version poses the coefficients as an assumption, which is all that the exercise needs (lds#2356).

Leave a link out only for a reason such as one of the following:

- the target is private, such as a repository of graded homework;
- the same target is already linked earlier in the same paragraph;
- the target is unstable, and a stable alternative such as a DOI exists.

> **NOTE:**
>
> **Example 18 (Adding links a reader would use)**  
>
> > ❌ We fit the model with the lme4 package and report a 95% confidence interval for each fixed effect.
> >
> > ✅ We fit the model with the [lme4](https://cran.r-project.org/package=lme4) package and report a 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) for each fixed effect.
>
> A reader who does not know lme4, or wants the exact meaning of “confidence interval” in this guide, can now follow the link instead of searching.

> **NOTE:**
>
> **Example 19 (Linking a prerequisite course)**  
>
> > ❌ Prerequisites: MATH 341 and MATH 342, or instructor permission.
> >
> > ✅ Prerequisites: [MATH 341](https://morrison-lab.github.io/swc/course/MATH-341.html) and [MATH 342](https://morrison-lab.github.io/swc/course/MATH-342.html), or instructor permission.
>
> A student who has not taken a listed course can see what it covers and when it is offered before deciding whether to enroll.

A link to one page of a site does not show readers where the whole site starts. So link the site’s name to its home page, and link the page’s title to the page. When the two links would touch, put a word between them, because two links side by side look like one.

> **NOTE:**
>
> **Example 20 (Linking the name of a set of notes)**  
>
> > ❌ The CSCI 481 notes explain vanishing gradients in the chapter [Training Deep Networks](https://morrison-lab.github.io/dds/chapters/training-deep-networks.html).
> >
> > ❌ The [CSCI 481 notes](https://morrison-lab.github.io/dds/) [Training Deep Networks](https://morrison-lab.github.io/dds/chapters/training-deep-networks.html) chapter explains vanishing gradients.
> >
> > ✅ The [CSCI 481 notes](https://morrison-lab.github.io/dds/) explain vanishing gradients in the chapter [Training Deep Networks](https://morrison-lab.github.io/dds/chapters/training-deep-networks.html).
>
> The first ❌ version names the notes and gives no link to them. In the second, the two links touch, so a reader cannot see that they lead to different places.

In course notes, link courses the text does not mention too: list in each topic’s Further reading the courses at your own institution that cover that topic, under every department prefix that teaches it, each linked to its catalog page (Ezra, 2026-12-04, on mds#967). A student who wants more of a topic then sees where to take it next.

Order each list of resources from the most introductory item to the most advanced (Ezra, 2026-12-19, psw#860). The rule covers every Further reading section. It also covers every other list of books, videos, courses, or similar resources. A reader often stops partway down such a list, so the first item should be the one that most readers can use next. Judge each item’s level by the background it assumes. Neither an item’s fame nor its publication date sets its place. No script can tell which of two books is harder, so writers and reviewers check the order by reading each item.

> **NOTE:**
>
> **Example 21 (Ordering a Further reading list on additive models)**  
>
> > ❌ Further reading: the original monograph on additive models, a book-length treatment with R code, an introductory textbook chapter, a graduate textbook chapter.
> >
> > ✅ Further reading: an introductory textbook chapter, a graduate textbook chapter, a book-length treatment with R code, the original monograph on additive models.
>
> The corrected list begins with the chapter most readers of the notes can follow and ends with the research monograph.

A phrase whose topic none of your own notes covers still gets a link. “There is no page of ours to link to” is not a reason to leave it out. Choose one of two targets for it (Ezra, 2026-12-09):

- an external reference, when the topic lies outside what your notes teach: the official documentation for a phrase that names a specific API, command, or language feature, such as Java’s [`Arrays.binarySearch`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Arrays.html#binarySearch(int%5B%5D,int)), the [`du` command](https://www.gnu.org/software/coreutils/manual/html_node/du-invocation.html), or a [Python keyword](https://docs.python.org/3/reference/lexical_analysis.html#keywords), and the [Wikipedia](https://www.wikipedia.org/) article for a general concept;
- a new page or new notes site of your own, when your notes will keep needing the topic, for example because a course you teach covers it or because several pages already mention it.

Leaving the phrase without a link is not a third choice. When you start a new page for the topic, link the phrase to that page in the same change.

> **NOTE:**
>
> **Example 22 (Linking a term that no notes site covers)**  
>
> > ❌ Every Ubuntu download mirror publishes a file listing the SHA-256 hash of each installer file.
> >
> > ✅ Every Ubuntu download mirror publishes a file listing the [SHA-256 hash](https://en.wikipedia.org/wiki/SHA-2) of each installer file.
>
> The sentence comes from an exercise in discrete-math notes, whose topics do not include cryptography. A new notes page on hashing would serve only this one sentence, so the Wikipedia article is the better target.

# 9 Cite Wikipedia, beside the primary source

Wikipedia is free to every reader, and its articles on definitions, theorems and methods are usually reliable enough to orient a newcomer. So cite the Wikipedia article for each definition, theorem or named method whenever one exists: the citation gives readers a second, free presentation without leaving them to search for it.

The Wikipedia citation adds to the traditional reference and never replaces it. Cite it through the bibliography like any other source, with a `@misc` entry in `references.bib` (author `{Wikipedia contributors}`, the article’s URL, the access date) keyed `wikipedia_<article_title>`, and put the citation right after the content it covers, as `[@wikipedia_poisson_distribution]`. Cite the article the same way when the content is the name of a concept you define, at the end of the sentence that defines it, as the [Cite the Wiktionary or Wikipedia entries for a defined name](../chapters/defining-terms.llms.md#cite-defined-name-entries) rule describes. Keep the primary source’s citation beside the claim it supports. Never list a Wikipedia article in a Further reading section. Wikipedia appears only as a citation beside the content it covers. A Further reading section lists primary sources, textbooks, courses and other resources instead.

- Cite the article for the specific concept, not a broader article that mentions it.
- Read the article’s definition before citing it, because notation and conventions vary, and a reader who follows the link should find the same concept you defined. If the article’s convention differs from yours, say how.
- Use a stable URL for the article, not a search result.
- Cite an article once where its [term](../chapters/defining-terms.llms.md#def-term) is defined, not at every use; later uses link to your own definition.

> **NOTE:**
>
> **Example 23 (Citing a definition’s Wikipedia article)**  
>
> > ❌ A *Poisson random variable* counts events in a fixed interval.
> >
> > ✅ A *Poisson random variable* counts events in a fixed interval ([Wikipedia contributors 2026a](#ref-wikipedia_poisson_distribution)).
>
> A reader who wants another presentation of the Poisson distribution now has one, and the definition itself still comes from your own text and its traditional reference.

# 10 Link the words, not a trailing citation

When a source backs the name of a theorem, method, or dataset that a sentence uses, and the source has a stable web page, hyperlink the words themselves to that page. The name of a concept that a definition defines is the exception: cite its sources normally, at the end of the defining sentence, as the [Cite the Wiktionary or Wikipedia entries for a defined name](../chapters/defining-terms.llms.md#cite-defined-name-entries) rule describes (Ezra, 2026-12-16). Do not write the words and then add a numbered citation or a parenthetical link after them. A trailing number such as \[3\] makes the reader leave the sentence to find out what it points to, and it separates the link from the words it supports. A parenthetical such as `(see the Wikipedia article)` has the same fault. A dataset reference follows the same rule (Ezra, 2026-11-04): link the dataset’s name to the dataset’s description, as in `` Use the [`Smarket` data](#dat-smarket). ``, not `` Use the `Smarket` data (@dat-smarket). ``, whose cross-reference renders as a parenthetical “(Dataset 1)” after the name.

Link the longest phrase that names the thing, in the sentence that uses it. Choose a direct hyperlink over a pointer sentence wherever a phrase can carry the link (Ezra, 2026-11-10). A pointer sentence, such as “See the Wikipedia article for more.” or “See `@sec-x` for details.”, makes the reader leave the claim to find the link, and it names the target without saying what the target shows. Link the maximal phrase in the sentence that makes the claim, and drop the pointer. Keep a pointer sentence only where no phrase in the passage can carry the link, such as a pointer to a result as a whole. Keep the numbered `[@key]` citation for a claim that no phrase names, for a source without a stable page, such as a book, and for a locator such as `p. 5`. Where a link replaces the citation, the link is the credit, so the page needs no bibliography entry. A manuscript for a journal does need one, as the [Datasets](../chapters/manuscript-submission.llms.md#cite-datasets) section explains.

> **NOTE:**
>
> **Example 24 (Linking a named theorem to its Wikipedia article)**  
>
> > ❌ `By the central limit theorem [@wikipedia_central_limit_theorem], the sample mean is approximately normal.`
> >
> > ✅ By the [central limit theorem](https://en.wikipedia.org/wiki/Central_limit_theorem), the [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) is approximately normal.
>
> The second version gives the reader the article from the word they were already reading.

> **NOTE:**
>
> **Example 25 (Linking the claim instead of pointing to it)**  
>
> > ❌ `Bias and variance trade off against each other. See the Wikipedia article for more.`
> >
> > ✅ [Bias and variance trade off against each other](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff).
>
> The second version makes the claim itself the link, so it needs no second sentence.

When a link credits or supports one part of a long web page, such as a section of a syllabus, link that part’s anchor, not the top of the page (Ezra, 2026-12-15). A link to the top of the page leaves the reader to search for what you used, which is the job a locator does for a printed source. Put the link on the words that name the part, so the anchor and its name stay together. Prefer the page’s own heading id, such as `#grading`, to a text fragment, such as `#:~:text=...`. A heading id survives edits to the passage’s wording, while a text fragment that no longer matches drops the reader at the top of the page with no warning. Use a text fragment only when the page gives the passage no id.

> **NOTE:**
>
> **Example 26 (Crediting one section of another course’s syllabus)**  
>
> > ❌ `(Adapted from the "Grading" section of the [CS 103 syllabus](https://example.edu/cs103/syllabus).)`
> >
> > ✅ `(Adapted from the ["Grading" section](https://example.edu/cs103/syllabus#grading) of the CS 103 syllabus.)`
>
> The second version takes the reader straight to the section it names.

# 11 Number bracketed citations

On the lab’s notes sites, a bracketed citation, `[@key]`, prints as a number, such as \[1\] or \[1, p. 5\]. An in-text citation, `@key`, prints the author name and the number, such as “Hastie et al. \[2\]”. Write `[@key]` when the source supports a claim, and `@key` when the author is the subject of the sentence. Never start a sentence or a list item with a bare `@key` unless the author is its subject. The author list becomes the subject, so a list of such items prints the same author name, such as “Wikipedia contributors \[3\]”, again and again. Write the description first, and end the sentence with the bracketed `[@key]`. The sites get this from the shared citation style and filter in [Morrison-Lab/macros](https://github.com/Morrison-Lab/macros/blob/main/citations/README.md).

# 12 Let the citation name the source

Keep a citation short, and let its markup print what it can. An in-text citation, `@key`, prints the author names, so do not also type them in the sentence around it, and do not add “a figure in” or “the book by” to point to the source. To point to a part of the source, put a locator in brackets after the key, such as `@key [Figure 6.7]` or `@key [p. 18]`.

> **NOTE:**
>
> **Example 27 (Citing the figure that a layout follows)**  
>
> > ❌ `The figure follows the layout of a figure in James et al. [@james2021islr2, Figure 6.7].`
> >
> > ✅ `The figure follows the layout of @james2021islr2 [Figure 6.7].`
>
> The first version types the author names by hand and adds “a figure in”, so it spends six words on what the citation already says. Typed names can drift from the bibliography entry, and an author-year style prints them twice. On the notes sites, the second version prints as “The figure follows the layout of James et al. \[2, Figure 6.7\].”

# 13 Place a citation right after the claim it supports

Place citations immediately after the claim or claims they support. A citation at the end of a sentence reads as support for the whole sentence, so when it supports only one claim in it, put it beside that claim. When one source supports every claim in a sentence, the end of the sentence is right after the claims.

> **NOTE:**
>
> **Example 28 (Placing a citation after a definition)**  
>
> > ❌ A *Poisson random variable* ([Wikipedia contributors 2026a](#ref-wikipedia_poisson_distribution)), or *Poisson count*, counts events in a fixed interval.
> >
> > ✅ A *Poisson random variable*, or *Poisson count*, counts events in a fixed interval ([Wikipedia contributors 2026a](#ref-wikipedia_poisson_distribution)).
>
> The article presents the definition, and the definition is the claim, so the citation follows the definition rather than interrupting it after the [term](../chapters/defining-terms.llms.md#def-term).

# 14 Cite a source once per passage

## 14.1 Cite once, at the claim

Cite a source once in each div or passage, at the claim it supports. A second citation of the same source in the same div adds a number that the reader must look up again and tells them nothing new. Cite again only when the second claim rests on a different part of the source, and then give a locator, such as `[@key, p. 5]`. The rule to cite a Wikipedia article once, where its [term](../chapters/defining-terms.llms.md#def-term) is defined, is a case of this one.

> **NOTE:**
>
> **Example 29 (Citing one source once in a definition)**  
>
> > ❌ A *Poisson random variable* counts events in a fixed interval ([Wikipedia contributors 2026a](#ref-wikipedia_poisson_distribution)). Source: Wikipedia contributors ([2026a](#ref-wikipedia_poisson_distribution)).
>
> > ✅ A *Poisson random variable* counts events in a fixed interval ([Wikipedia contributors 2026a](#ref-wikipedia_poisson_distribution)).
>
> Both versions credit the same article. The second one does it once, at the end of the sentence that the article supports.

## 14.2 Cite at the end of the sentence, not in a “Source:” line

When a citation only credits the source of a definition or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), put it at the end of the sentence that it supports, as `[@key]`. Do not move it to a separate `Source: @key.` line. The line restates what the citation already does, and it makes a reader ask why the source is credited twice.

> **NOTE:**
>
> **Example 30 (Crediting the source of a definition)**  
>
> > ❌ A *theorem* is a statement that has been proved. Source: Wikipedia contributors ([2026b](#ref-wikipedia_theorem)).
> >
> > ✅ A *theorem* is a statement that has been proved ([Wikipedia contributors 2026b](#ref-wikipedia_theorem)).
>
> Both versions credit the same article. The second one is shorter, and its citation sits beside the claim that the article supports.

This rule covers a citation that only credits a source. A page that adapts another course’s material still credits it in a collapsed “Source” callout, as the [Adapting another course’s material](../chapters/citations-evidence.llms.md#adapting-another-courses-material) section asks.

## 14.3 Find the pages again after you split a cited sentence

A page range beside a sentence covers everything in that sentence. It does not say which part of the sentence is on which page. So when you split a cited sentence in two, or turn it into a list, the old page range may be wrong for each new part.

Open the source again, find each part, and give it its own pages. If two parts rest on the same page, cite it once, after the second part. Do not divide the old page range among the parts by guessing.

If the parts are the items of a list in the source, count the source’s items too. A bulleted list looks complete, so say when it leaves some of them out.

> **NOTE:**
>
> **Example 31 (Splitting a sentence about grid search)**  
>
> A draft covered two points in one sentence, cited to pages 282–283 of Bergstra and Bengio ([2012](#ref-bergstra2012random)). The writer splits the sentence:
>
> > ❌ The number of trials in a grid search grows exponentially with the number of hyperparameters (pp. 282–283). Grid search is simple to implement, and it is reliable when there are only one or two hyperparameters (pp. 282–283).
> >
> > ✅ The number of trials in a grid search grows exponentially with the number of hyperparameters (p. 282). Grid search is simple to implement, and it is reliable when there are only one or two hyperparameters (p. 283).
>
> The paper makes the first point on page 282 and the second on page 283. The ❌ version copies the old page range to both sentences, so the reader has to search two pages for each point.

# 15 Best practices

To effectively support your claims:

1.  **Cite as you write**: Add citations immediately when making claims, rather than planning to “add references later”
2.  **Use citation management tools**: Zotero and Mendeley store your sources and format your citations, and BibTeX formats references for LaTeX, as the [Keep references in a reference manager](../chapters/writing-tools.llms.md#keep-references-in-a-manager) section explains
3.  **Check your citations**: Before submitting, verify that every citation supports its associated claim
4.  **Provide context**: Help readers understand why a source is relevant (for example, “Smith et al. (2020) demonstrated that…” rather than just “(Smith et al., 2020)”)
5.  **Balance primary and review sources**: Use primary sources for specific findings, reviews for general background
6.  **Stay current**: Supplement foundational older references with recent work showing the current state of knowledge
7.  **Cite diverse sources**: When possible, include work from different research groups and perspectives

# 16 Quote the original

Quote and cite the source that said it, not a later source that quotes it. Check the wording and the page against the original.

> ❌ Mitchell (1997), as quoted in Goodfellow et al. (2016), defines …
>
> ✅ “A computer program is said to learn …” ([Mitchell 1997](#ref-mitchell1997))

Never take a quotation or a citation from a secondary quotation, such as a blog post, a wiki, or a lecture that quotes the work, even with a note that it came from there, and never ask a reader or reviewer to check it against their own copy. Find the primary source instead: the book or paper itself, a library copy, or a preview from its publisher or Google Books, and read the passage there before you quote or cite it. If you cannot reach the primary source, leave the quotation out.

> ❌ Knuth’s finiteness requirement, quoted from a blog post and a wiki, with the note “taken from secondary quotations, so check it against your copy.”
>
> ✅ Knuth’s finiteness requirement, quoted after reading section 1.1 of *The Art of Computer Programming*, volume 1, in a preview of the book.

Credit a quotation to whoever speaks it in the primary source, even when the speaker is quoting someone else. When attribution is in doubt, read the primary source (a transcript, the original page) first. Uncertainty about who said a line is not evidence about who said it.

# 17 Copy organization names from their source

When a bibliography entry names an organization, copy the name from the organization’s own page (its about page, README or footer) rather than expanding an acronym from memory.

# 18 Verify each bibliography entry

Check each detail of a bibliography entry against an official source. Look the work up through [Crossref search](https://search.crossref.org/) or its [REST API](https://api.crossref.org/), check the title, volume, issue and pages against the record, and add the DOI. Then open the DOI, and check that the title and the authors on the page match the entry. A DOI can open without an error and still belong to a different work. Check a constant in a cited theorem, such as the factors in an inequality, against a second free, official source, and say in the pull request what you checked against what.

# 19 Cite an alias directly

When a source uses another name for a defined [term](../chapters/defining-terms.llms.md#def-term), write the alias in bold and cite the source after it, as in `also called the **alias** [@key, section]`. The citation already says that the source uses the name, so do not add a sentence such as “The source uses that name”.

> ❌ `also called the **alias**. The cited textbook uses that name.`
>
> ✅ `also called the **alias** [@key, section]`

# 20 Cite the original for named results

When you present a result that carries a person’s name, or whose first appearance is well documented, cite the publication where it first appeared alongside a modern textbook that teaches it. The original shows readers where the result comes from and credits its authors. The textbook is where a student will actually learn it.

When the credit is only a citation, end the last sentence of the definition or theorem with the citation `[@key, locator]`, as in [Example 30](#exm-cite-at-sentence-end). A reference adds no commentary to the statement, and a separate remark that holds only a citation is clutter. When the credit needs substantial prose about the source or history of the content, put that prose in a short remark after the statement and its proof, not inside the definition or theorem itself, so that each theorem div still holds one result.

Apply the rule to:

- named theorems, inequalities, and algorithms;
- definitions that a specific paper introduced;
- results whose usual name is not the whole story, such as Chebyshev’s inequality, which Bienaymé derived earlier.

Do not apply it to:

- routine lemmas;
- textbook exercises;
- results with no identifiable first source.

When the credit is disputed or the first source is unclear, say so in one sentence and cite a history of the result instead of naming a source you have not checked.

Check every detail of the original against an official source, such as:

- the publisher;
- the journal’s archive;
- a library such as [Numdam](https://www.numdam.org/).

Never cite an unauthorized copy, and never fill in a title, volume, or page number from memory.

> **NOTE:**
>
> **Example 32 (Crediting Chebyshev’s inequality)**  
>
> > ❌ Chebyshev’s inequality bounds the probability that …
> >
> > ✅ Chebyshev’s inequality bounds the probability that … Bienaymé derived the bound ([Bienaymé 1853](#ref-bienayme1853)), and Tchébychef proved a more general form ([Tchébychef 1867](#ref-tchebichef1867)). A modern treatment is in Blitzstein and Hwang ([2019](#ref-blitzstein2019introduction)).

# 21 Put the content first

Headings and sentences should name the topic, not its author: “A formal definition of machine learning”, not “Mitchell’s definition”. Follow a quotation with its citation alone, without commentary on who said it or where it was repeated. Do not narrate the source’s materials either, such as which slides or chapter the words open: set the quotation off as a block quote, end it with the citation, and go on with the content (Ezra, 2026-11-24). The citation already says who wrote the words and where.

> ❌ Hastie and Tibshirani open their slides on this topic with “The truth is never linear!” \[3\].
>
> ✅
>
> > The truth is never linear! \[3\]

# 22 Adapting another course’s material

When teaching material draws on another course, write your own version of the content rather than summarizing how that course presents it. Credit the source in a note at the start or end of the adapted section.

Put that note in a div, never in running prose. An attribution is not part of the argument, and a reader skimming the section should be able to tell it apart from the content it credits. In Quarto, use a collapsed `.callout-note` titled “Source”, which frames the credit and keeps it out of the way on the page. A `::: notes` div keeps the credit out of the slides, but on an HTML page it renders as a plain unstyled `<div>`, which looks like running prose; use it only on a site whose stylesheet sets `.notes` apart.

The same applies to license notices and to statements of how the adaptation differs from the source.

❌ A plain paragraph between the heading and the first definition:

``` markdown
This section is adapted from @zhou2024, used under the MIT License.
```

✅ The same credit in a collapsed callout:

``` markdown
::: {.callout-note collapse="true"}
#### Source

This section is adapted from @zhou2024, used under the MIT License.
:::
```

Say what you adapted. A credit names the content (definitions, [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result)s, examples, data, or wording), the structure (the order of topics and the section outline), or both. “Adapted from” alone does not tell a reader which parts follow the source, and a license that limits adaptation, such as ShareAlike or NonCommercial, applies differently to each. When the adaptation differs from the source in a way a reader would want to know, say how in a few words.

❌ A credit that does not say what was adapted:

``` markdown
This section is adapted from @zhou2024.
```

✅ The same credit, naming the structure, the content, and the change:

``` markdown
This section is adapted from @zhou2024:
it follows the source's order of topics and its examples,
with the code rewritten for R.
```

# 23 Material from your own work

Do not formally acknowledge material you borrow from yourself or your own group. “Your group” means you and the other members of the labs that maintain the work, such as the Morrison Lab and UCD-SERG. Link to it, but do not credit it, except for the credits and citations listed below. This covers:

- Material your group wrote that moves between repositories you maintain. When lecture notes move from one course repository to another, leave the sister-repository credit out of the new work. Material in those repositories that someone outside the group wrote keeps its credit (see below).
- Text, figures or code reused from work that you or your group wrote elsewhere, such as a lab manual your group maintains (the UCD-SERG lab manual, for example), your own papers, or your own software.
- A template or tool of your group’s that you built the site from.

A formal acknowledgment tells the reader the material came from someone else, so it does not belong on material that is your own, wherever that material is stored. A co-author outside your group is someone else: when you reuse a co-written paper or manual, the work itself gets no credit (a publisher-required citation aside, see below), but credit each outside co-author by name, in a sentence or an author line. The rule concerns acknowledging reuse of your own material. Citing a published paper or released software of yours as the original publication of a result, or as a tool you used, is ordinary citation and stays. A passage or figure reused from a published paper of yours follows the publisher’s reuse terms, which may require a citation; that is the only citation the reuse itself can require.

Do not cite your own course notes or sites as the source of a definition or result either. Instead, cite the original publication where you can identify one, and a modern textbook (see [Cite the original for named results](#cite-the-original-for-named-results)), and link to your own page as further reading.

❌ A citation of the group’s own notes as the source of a definition:

``` markdown
The Cauchy-Schwarz inequality bounds the inner product by the product of the norms [@morrison2026mds].
```

✅ The original source and a textbook, with a cross-reference link to the group’s page:

``` markdown
The Cauchy-Schwarz inequality bounds the inner product by the product of the norms [@original, sec. 2; @textbook, ch. 3].
See also the
[Cauchy-Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz)
in the sister notes.
```

Carry over what the source of your material itself credits:

- A book, paper or other work the material follows. For example, the Benjamin-Chung Lab Manual, which the UCD-SERG manual credits.
- A person outside your group whose lecture or notes that source adapted, credited by name. For example, the lds course credits Kameron Decker Harris, Brian Hutchinson and Logan Sizemore, so any repository that reuses those lectures credits them too.

A link to a sister site that sends the reader to further reading is a cross-reference, not an attribution, so it stays.

When you find an existing credit to your own work, remove it and add or keep a link to it.

# 24 Name the source of every attribution

Name the person, book, paper, or site that makes a claim. Do not write “some authors”, “some people”, “many researchers”, “studies have shown”, “it is well known”, or “experts agree”. Each of these phrases tells the reader that a source exists and withholds it, so the reader can neither check the claim nor read further.

When a claim has no source in your draft, find one. Search the books and papers that the project already cites, then the literature, and cite what you find with a locator. Do not delete the claim or [hedge](../chapters/avoid-cliches.llms.md#def-hedge) it to avoid the search: the claim was worth writing, so it is worth the work of sourcing it.

If, after searching, no source states the claim, write it in your own voice (“I expect”, “the example below shows”) instead of attributing it to others.

> **NOTE:**
>
> **Example 33 (Naming the author who uses a word)**  
>
> > ❌ Some authors call the part of the error that no model can remove “irreducible”.
> >
> > ✅ James et al. ([2021, 18](#ref-james2021islr2)) call the part of the error that no model can remove the “irreducible error”.
>
> The ✅ sentence names the authors and gives a page, so a reader can check the wording and the claim against the book.

# 25 Date a claim that can change

Some claims are true only for a while. The world can change and make the sentence false without anyone editing the sentence. Such claims include:

- what a software package, tool, or service does, supports, or sets by default;
- which version, release, or model is the latest;
- counts, prices, and who maintains or owns something;
- anything you checked by looking it up.

Give each such claim the date on which it was true, as in “as of 2026-07-24” or “(checked July 2026)”. A reader who meets the claim later can see how old it is and check it again before relying on it. An undated claim reads as a fact that will not change, so readers repeat it long after it has stopped being true.

Write the date itself, not a word relative to the time of writing, as [Give a date or a version instead of a time-relative word](../chapters/word-choice.llms.md#give-a-date-or-a-version-instead-of-a-time-relative-word) explains.

A claim that cannot change needs no date. A mathematical identity, a definition, a statement about a named version of a language or package, and the date of a past event stay true. A vendor’s distinction between two of its own features is not in this group: the vendor can merge or rename the features in any release.

> **NOTE:**
>
> **Example 34 (Dating a claim about a package)**  
>
> > ❌ The package is not on CRAN, so install it from GitHub.
> >
> > ✅ The package was not on CRAN as of 2026-03-01, so install it from GitHub.
>
> A reader months later cannot tell from the ❌ sentence whether it is still true. The ✅ sentence shows when it was checked, so the reader knows to look at CRAN before following the advice.

# 26 Common citation errors to avoid

- **Citation needed**: Making claims without any supporting citation or evidence
- **Vague attribution**: Using phrases like “studies have shown” or “some authors” without naming the studies or authors (see [Name the source of every attribution](#name-the-source))
- **Appeal to obviousness**: Using “obviously”, “clearly”, or “as everyone knows” in place of a derivation or a citation
- **Circular citation**: Citing a paper that doesn’t contain the claimed information but cites another paper that does (cite the original source)
- **Redundant citation**: Citing the same source more than once in one div or passage (see [Cite a source once per passage](#cite-once-per-passage))
- **Citation padding**: Adding citations that don’t actually support your claims just to appear well-referenced
- **Selective citation**: Only citing work that supports your position while ignoring contradictory evidence
- **Ghost authorship**: Failing to cite work that directly influenced your ideas

# 27 Examples

## 27.1 Poor (unsupported claim)

> Machine learning models often perform poorly on small datasets.

**Problem**: This claim is stated as fact without any support.

## 27.2 Better (citation provided)

> Machine learning models often perform poorly on small datasets ([Vapnik 1998](#ref-vapnik1998); [Hawkins 2004](#ref-hawkins2004)).

**Improvement**: Citations provide evidence for the claim.

## 27.3 Best (citation with context)

> Machine learning models often perform poorly on small datasets. Vapnik (1998) showed that the generalization error of learning algorithms typically decreases as training set size increases, and Hawkins (2004) demonstrated that complex models are particularly prone to overfitting when trained on limited data ([Vapnik 1998](#ref-vapnik1998); [Hawkins 2004](#ref-hawkins2004)).

**Improvement**: The specific support each citation provides is explained.

## 27.4 Poor (irrelevant citation)

> Python is the most popular programming language for data science ([Knuth 1984](#ref-knuth84)).

**Problem**: Knuth’s 1984 paper on literate programming doesn’t address Python or data science.

## 27.5 Better (relevant citation)

> Python is the most popular programming language for data science ([Stack Overflow 2024](#ref-stackoverflow2024)).

**Improvement**: The citation is to a current survey of programming language usage.

# 28 Conclusion

Supporting claims with appropriate citations and evidence is not optional—it is essential to scientific communication. It allows readers to verify your claims, understand the foundation of your arguments, and locate resources for further learning. Always ask yourself: “How does my reader know this is true?” If your text does not answer that question, add a citation or present direct evidence.

Back to top

## References

Bergstra, James, and Yoshua Bengio. 2012. “Random Search for Hyper-Parameter Optimization.” *Journal of Machine Learning Research* 13: 281–305. <https://www.jmlr.org/papers/v13/bergstra12a.html>.

Bienaymé, Irénée-Jules. 1853. “Considérations à l’appui de La Découverte de Laplace Sur La Loi de Probabilité Dans La Méthode Des Moindres Carrés.” *Comptes Rendus de l’Académie Des Sciences* 37: 309–24. <https://www.numdam.org/item/JMPA_1867_2_12__158_0/>.

Blitzstein, Joseph K., and Jessica Hwang. 2019. *Introduction to Probability*. 2nd ed. Chapman; Hall/CRC. <https://doi.org/10.1201/9780429428357>.

Boutron, Isabelle, Susan Dutton, Philippe Ravaud, and Douglas G. Altman. 2010. “Reporting and Interpretation of Randomized Controlled Trials with Statistically Nonsignificant Results for Primary Outcomes.” *JAMA* 303 (20): 2058–64. <https://doi.org/10.1001/jama.2010.651>.

Carlini, Nicholas, Florian Tramèr, Eric Wallace, et al. 2021. “Extracting Training Data from Large Language Models.” *30th USENIX Security Symposium (USENIX Security 21)*, 2633–50. <https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting>.

Foltýnek, Tomáš, Dita Dlabolová, Alla Anohina-Naumeca, et al. 2020. “Testing of Support Tools for Plagiarism Detection.” *International Journal of Educational Technology in Higher Education* 17 (1): 46. <https://doi.org/10.1186/s41239-020-00192-4>.

Hawkins, Douglas M. 2004. “The Problem of Overfitting.” *Journal of Chemical Information and Computer Sciences* 44 (1): 1–12. <https://doi.org/10.1021/ci0342472>.

James, Gareth, Daniela Witten, Trevor Hastie, and Robert Tibshirani. 2021. *An Introduction to Statistical Learning: With Applications in r*. 2nd ed. Springer. <https://doi.org/10.1007/978-1-0716-1418-1>.

Jergas, Hannah, and Christopher Baethge. 2015. “Quotation Accuracy in Medical Journal Articles—a Systematic Review and Meta-Analysis.” *PeerJ* 3: e1364. <https://doi.org/10.7717/peerj.1364>.

Knuth, Donald E. 1984. “Literate Programming.” *Comput. J.* (USA) 27 (2): 97–111. <https://doi.org/10.1093/comjnl/27.2.97>.

Mitchell, Tom M. 1997. *Machine Learning*. McGraw-Hill.

Nuijten, Michèle B., Chris H. J. Hartgerink, Marcel A. L. M. van Assen, Sacha Epskamp, and Jelte M. Wicherts. 2016. “The Prevalence of Statistical Reporting Errors in Psychology (1985–2013).” *Behavior Research Methods* 48 (4): 1205–26. <https://doi.org/10.3758/s13428-015-0664-2>.

Pitkin, R. M., M. A. Branagan, and L. F. Burmeister. 1999. “Accuracy of Data in Abstracts of Published Research Articles.” *JAMA* 281 (12): 1110–11. <https://doi.org/10.1001/jama.281.12.1110>.

Stack Overflow. 2024. *Stack Overflow Developer Survey 2024*. <https://survey.stackoverflow.co/2024/>.

Tchébychef, P. L. 1867. “Des Valeurs Moyennes.” *Journal de Mathématiques Pures Et Appliquées*, 2nd series, vol. 12: 177–84. <https://www.numdam.org/item/JMPA_1867_2_12__177_0/>.

Vapnik, Vladimir N. 1998. *Statistical Learning Theory*. Wiley. <https://www.wiley.com/en-us/Statistical+Learning+Theory-p-9780471030034>.

Wikipedia contributors. 2026a. *Poisson Distribution — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Poisson_distribution>.

Wikipedia contributors. 2026b. *Theorem — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Theorem#Terminology>.

Wiktionary contributors. 2026a. *Begging the Question — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/begging_the_question>.

Wiktionary contributors. 2026b. *Equivocation — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/equivocation>.

Wiktionary contributors. 2026c. *Fallacy — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/fallacy>.

Wiktionary contributors. 2026d. *False Dichotomy — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/false_dichotomy>.

Wiktionary contributors. 2026e. *Non Sequitur — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/non_sequitur>.

Zwick, Melissa, Melanie L. Springer, Julia K. Guerrero, Daniella DiVentura, and Karen P. York. 2019. “An Activity to Promote Recognition of Unintentional Plagiarism in Scientific Writing in Undergraduate Biology Courses.” *Journal of Microbiology & Biology Education* 20 (2): 70. <https://doi.org/10.1128/jmbe.v20i2.1751>.
