# Word choice

Code

Published

Last modified: 2026-12-27 05:07:47 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. Anthropic’s AI model Claude drafted later revisions and additions. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

A reader understands a text sooner when its words are plain, precise, and used the same way each time.

# 1 Plain words

Use words that your readers already know, that set the tone you want, and that add something to the sentence.

## 1.1 Prefer Old English words

I recommend trying to replace Latin-derived words and phrases with Old English-derived equivalents ([“Anglish”](https://anglish.org/wiki/Anglish) words) where possible; it generally makes writing simpler and easier to read. Latin words create artificial barriers to understanding. Many Latin-derived words commonly used in scientific writing are composed from roots and affixes which are not commonly used in their basic forms; hence, readers cannot determine the meanings of these words by decomposing them. Instead, they need to memorize the meanings of these words directly. In contrast, the components of composite Anglish words are typically also used individually, so the meanings of the composites can be derived directly. [Table 1](#tbl-latin-anglish-synonyms) lists some common Latinate words and phrases and Anglish alternatives.

| Latin     | Anglish |
|-----------|---------|
| prior to  | before  |
| necessary | needed  |

Table 1: Commonly used Latin words and phrases and Anglish alternatives

See also <https://bark-fa.github.io/Anglish-Translator/>

English has three layers of vocabulary because of its history ([Wikipedia contributors 2026](#ref-wikipedia_history_of_english)):

- [Old English](https://en.wikipedia.org/wiki/Old_English) came to Britain with [Germanic-speaking](https://en.wikipedia.org/wiki/Germanic_languages) settlers in the [mid-5th to 7th centuries](https://en.wikipedia.org/wiki/Anglo-Saxon_settlement_of_Britain). Its words are the source of the Anglish alternatives above.
- French and Norman words entered after the [Norman Conquest](https://en.wikipedia.org/wiki/Norman_Conquest) of 1066, about 10,000 of them in [Middle English](https://en.wikipedia.org/wiki/Middle_English), particularly [term](../chapters/defining-terms.llms.md#def-term)s for government, church, law, the military, fashion, and food.
- [Latin and Greek words](https://en.wikipedia.org/wiki/Latin_influence_in_English) entered in the [Renaissance](https://en.wikipedia.org/wiki/Renaissance), as increased literacy and travel helped writers adopt many foreign words.

Because the borrowed words came in through government, church, law, and learned writing, many of them still read as formal and learned. Their Old English counterparts read as plain and everyday. A reader does not notice this contrast in a single word, but across a paragraph it sets the tone: “commence” and “utilize” sound official, while “begin” and “use” sound direct. When you choose between two synonyms, choose the one whose tone matches your readers and your purpose.

To find a replacement for a word, look the word up on the [Open English Wordnet website](https://en-word.net/) ([source on GitHub](https://github.com/globalwordnet/english-wordnet)). Open English Wordnet groups English words into sets of synonyms, called synsets. A word with several meanings appears in several synsets, one for each meaning, so choose the synset that matches the meaning you intend. Then pick the word in that synset that your readers are most likely to understand easily.

[Overused vocabulary](../chapters/avoid-cliches.llms.md#overused-vocabulary) lists more words, many of them Latin-derived, that writers reach for by reflex, with plainer alternatives.

I am aware that this book, and even this chapter, contains many Latin word choices where there are Anglish alternatives. It is a work in progress, and also, I am not advocating 100% Anglish purity. Use whichever words and phrases you think your readers are most likely to understand easily. Preferring Anglish is merely a useful heuristic to help achieve our ultimate goal of producing clear, easy-to-read writing.

Just to be clear, although I prefer Anglish words, I have no particular preference for Anglish people or culture; it is only a practical consideration, based on the realities of English as the current default language of science and the relatively-recent hybridization of the English language.

## 1.2 Minimize unnecessary jargon

Jargon is vocabulary specific to a field. Some jargon is necessary: a precise technical [term](../chapters/defining-terms.llms.md#def-term) can replace a long explanation, and readers in the field expect it. But jargon becomes a barrier when a normal word would work just as well, or when you use a common word with a special, field-specific meaning without defining it.

Prefer normal words used in their usual sense. When you do need a technical term, define it clearly at first use, then keep using the same term rather than switching between synonyms. When the field itself uses several names for the concept, list them where you define it (see the [Name the synonyms](../chapters/naming-terms.llms.md#name-the-synonyms) section).

> **NOTE:**
>
> **Example 1 (Replacing unnecessary jargon)**  
>
> > ❌ We leveraged a bespoke pipeline to operationalize the ingestion of heterogeneous data modalities.
> >
> > ✅ We wrote a custom program to combine data from several sources.
>
> The plain version is shorter, and it states what was actually done.

For each technical word, ask whether it carries meaning that a plainer word would lose. If it does not, replace it with the plainer word. If it does carry necessary meaning but a reader outside your subfield would not understand it, define it clearly at first use.

## 1.3 Leave out words that judge difficulty or add nothing

“Just” and “easy” (“easily”) rarely carry meaning. The Google style guide says “just” is “a filler word that you can delete without affecting your meaning” and says to try eliminating “easy” and “easily” “because usually the same meaning can be conveyed without” them ([Google, n.d.](#ref-google2025style), entries “just” and “easy, easily”). “Easy” also judges the reader: a reader who finds the step hard is told the difficulty is their own. [Do not substitute flippancy for support](../chapters/supporting-claims.llms.md#do-not-substitute-flippancy-for-support) covers the same problem for “obvious” and “clearly”.

Keep the word when it carries meaning. “Just before the loop ends” states a position in time, and deleting “just” changes it.

Write about people in a formal [register](../chapters/avoid-cliches.llms.md#def-register), as in a syllabus’s welcome statement or a course policy. “Whatever” in “whatever your background” reads as a shrug, as if the writer did not mind who the reader is. Keep “whatever” where it quantifies over values, as in “whatever input the function receives, it returns a list”.

A list of the reader’s traits, such as race, gender, background, or personality, earns its place only when the text after it uses them, for example by naming a resource or a policy for one of them. Otherwise the list says nothing a reader can act on; cut it:

> ❌ I want every one of you to succeed, whatever your race, gender, background, or personality.
>
> ✅ I want every one of you to succeed.

# 2 Precise words

Each word and each statement should tell the reader exactly what you mean.

## 2.1 Avoid vague and metaphorical language

Write simple, direct prose (Ezra, 2026-11-03). Scientific claims should be precise enough to test. Vague or metaphorical phrases can sound evocative, but they leave the reader guessing at the specific quantity or mechanism you mean. Whenever you can, replace a metaphor with the precise [term](../chapters/defining-terms.llms.md#def-term) for the thing you are describing. Test every word, whatever its part of speech: it must be literally true of what it names or describes. A point does not “sit” at a height, and an estimate does not “live” in an interval. Write that the point is at the height and the estimate is in the interval. No list of phrases is complete, so apply the test to every word instead of looking a phrase up. [Table 2](#tbl-vague-precise) lists some common vague phrases and more precise alternatives.

| Vague or metaphorical | More precise                             |
|-----------------------|------------------------------------------|
| infection pressure    | incidence rate                           |
| disease burden        | incidence rate, or prevalence proportion |
| the signal was strong | the effect size was large                |
| a huge effect         | a risk ratio of 4.2                      |

Table 2: Vague or metaphorical phrases and more precise alternatives

The precise alternative is not always shorter, but it tells the reader exactly which quantity you measured, which makes your claim verifiable. When a metaphor genuinely aids intuition, state the precise quantity first, then offer the metaphor as a secondary aid.

Informal idioms are metaphors too. “Kicks in”, “the whole point” and “getting there” stand in for a literal claim; state the claim. [Use literal language](../chapters/inclusive-writing.llms.md#use-literal-language) explains why idioms exclude some readers, and gives more examples. Stock metaphors such as “pave the way” and “shed light on” are [clichés](../chapters/avoid-cliches.llms.md#def-cliche), and [Overused vocabulary](../chapters/avoid-cliches.llms.md#overused-vocabulary) lists more of them.

Money words are idioms too when no money is involved. “Costs us”, “buys us”, “at the price of”, “pays off”, “affordable”, “cheap” and “the whole bargain” borrow from commerce to describe a trade-off, and the reader must translate them back. A verb “trade” does the same: “that trade” and “we trade accuracy for speed” put a bargain where there is a relationship between two quantities. Say what is lost or gained, and which quantity changes with which. Keep a literal use: a computational cost, a monetary cost, or a cost [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that the text defines as a term.

> ❌ Nesting the cross-validation loop costs another factor of $K$ in computing time.
>
> ✅ Nesting the cross-validation loop multiplies the computing time by $K$.

> ❌ Continuity buys us the intermediate value theorem.
>
> ✅ Continuity gives us the intermediate value theorem.

> ❌ The penalty costs us a little flexibility at the ends of the curve.
>
> ✅ The penalty reduces the curve’s flexibility a little at its ends.

> ❌ That trade is the whole bargain of gradient descent.
>
> ✅ Gradient descent decreases the objective function only when each step is small enough for the [linear approximation](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-linear-approximation) to hold.

Do not give a mathematical object a mind. A derivative does not “recommend” a direction, a model does not “know” or “want” anything, and an approximation is not “trustworthy”. Each such phrase hides a precise claim, and the reader needs that claim stated plainly. State the condition under which the claim holds, with the inequality or the order of the error, and display it when it is a key equation.

> ❌ The derivative recommends a step, and the recommendation is trustworthy only as far as the step is small.
>
> ✅ The linear approximation has error $o(\norm{\vh})$ as $\vh \to \vzero$, so the objective function decreases along the negative gradient only for steps $\vh$ that are small enough.

Describe what a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) or an algorithm does with the verbs used for functions (Ezra, 2026-12-01, on lds#3532). An algorithm takes its input, maps the input to an output, and returns the output. It does not “get” its input or “give” its output. Those informal verbs hide which object is the input and which is the output.

> ❌ The learning algorithm gives the same fitted model whenever it gets the same training set.
>
> ✅ The learning algorithm maps each training set to exactly one fitted model.

No check enforces this rule, because “gives” and “gets” are fine where no function is meant, as in “continuity gives us the intermediate value theorem” above, and a pattern cannot tell which kind of sentence it is reading.

Be as specific as feasible. When the text has a specific object, name it, and do not let a generic placeholder stand in for it, such as “some set”, “a set A” or “the object”. A placeholder makes the reader ask which set is meant, and the writer has already answered that question. Keep a placeholder only where the statement is abstract on purpose, such as a general definition that holds for any set. The same aim, stated from the other side: state a result at the generality it holds, no narrower than its argument needs. A fact that a proof proves only for one case, when the argument works for all cases, is a lemma left unextracted ([Extract a lemma wherever feasible](../chapters/note-units.llms.md#build-every-unit-from-smaller-atomic-units)).

> ❌ The mode is an element of the set A at which the density is largest.
>
> ✅ The mode is an element of the [range](https://morrison-lab.github.io/mcs/chapters/functions.html#def-range) of the random variable at which the density is largest.

The `check-avoided-words` check in gha warns on a [domain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-domain), [codomain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-codomain), range or sample space named by a bare capital letter or by “some”, such as “domain A” or “some range”. It cannot tell whether a specific object exists, so a warning only asks you to check.

Some single words cause a different problem. Words such as “obviously”, “clearly” and “trivially” can assert that a claim needs no support instead of supplying any. [Do not substitute flippancy for support](../chapters/supporting-claims.llms.md#do-not-substitute-flippancy-for-support) says when those words are a problem and what to write instead.

**Check a sentence again after you make it more precise.** A precise sentence usually claims more than a vague sentence does. “Infection pressure was high” does not say what was measured. “The incidence rate was high” says that the study measured [new infections per unit of person-time](https://en.wikipedia.org/wiki/Incidence_%28epidemiology%29). Suppose that the study instead measured the proportion of participants who had an infection on one day. That proportion is a [prevalence](https://morrison-lab.github.io/sds/classification.html#def-prevalence), so the study does not support the sentence about incidence. “The prevalence was high” is precise, and the study can support that sentence.

An edit meant to change only the wording can therefore add an error. Treat the new sentence as a new claim, even if you have already checked the old one:

- List each detail that the edit added, such as a quantity, a group, a period, a direction, or a cause.
- Check each added detail against the data, the [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation), or the source.
- Look for words that claim an exact match, such as “exactly”, “precisely”, “identical”, “equivalent”, or “the same”. Look also for a plain “is” where the evidence shows only “is related to”. Keep such a word only when the match holds without exception.
- Do the check after every such edit, including the last one before you submit.

When you cannot support an added detail, remove it, or replace it with one that you can support. Do not return to a vague phrase that hides what you measured. A general statement is acceptable when it is true, the reader can tell what the statement covers, and [an example follows the statement](#follow-an-abstract-statement-with-an-example).

> **NOTE:**
>
> **Example 2 (Making a statement about a p-value more precise)**  
>
> A study tests a [null hypothesis](https://morrison-lab.github.io/sds/inference.html#def-null-hypothesis) that gives the [test statistic](https://morrison-lab.github.io/sds/inference.html#def-test-statistic) a single [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). The [p-value](https://morrison-lab.github.io/sds/inference.html#def-p-value) is 0.03. The first draft says:
>
> > The p-value is small, so the data are evidence against the null hypothesis.
>
> The author wants to say what the number 0.03 means:
>
> > ❌ The p-value is 0.03, so the probability that the null hypothesis is true is exactly 3%.
> >
> > ✅ The p-value is 0.03: if the null hypothesis is true, the probability of a test statistic at least as extreme as the observed one is 3%.
>
> The first draft does not explain the number. Both revisions add a probability of 3%. They differ in what that probability describes:
>
> - The ❌ revision says that 3% is the probability that the null hypothesis is true. A p-value is computed as if the null hypothesis were true, so the p-value [is not that probability](https://morrison-lab.github.io/sds/inference.html#rem-p-value-not-posterior). The word “exactly” makes the false claim sound more careful.
> - The ✅ revision says that 3% is a probability about the test statistic, and the revision states the condition under which that probability was computed. Each added detail matches the definition of a p-value.

The same check applies when the claim rests on a source that you cite: [claim no more than the source shows](../chapters/citations-evidence.llms.md#what-makes-a-citation-relevant).

## 2.2 Follow an abstract statement with an example

An abstract or general statement is fine, as long as a concrete example follows it. A vague statement is not: one that names no specific case leaves the reader to invent one, and they may invent the wrong one.

For example, consider this bullet from a list of what machine learning needs:

> statistics to say what a finite sample of data supports

The bullet is general, which is fine. What it lacks is an instance that shows the reader what “supports” means. Adding one turns it into something a reader can check:

> statistics to say what a finite sample of data supports: if most of the spam in a pile of training emails mentions money, statistics tells us whether that pattern should hold for next month’s emails or is a quirk of this particular pile

When you write a general claim, ask what one specific case of it looks like, and put that case right after the claim.

## 2.3 Say which thing

The word *thing* almost never survives a second look. Name the object, quantity, step or idea it stands for.

> ❌ The main thing to check is the residuals.
>
> ✅ Check the residuals first.

The plural and the filler phrases built on it (“a number of things”, “other things”, “things like that”) are the same problem. Each one tells the reader that something exists without saying what.

> ❌ Several things can inflate the standard errors.
>
> ✅ Correlated predictors and clustered observations can inflate the standard errors.

If you cannot name the object, quantity, step or idea, the sentence is not yet ready to write.

## 2.4 Choose each preposition on purpose

A preposition states a relationship between two things. Small words such as *of*, *for*, *with* and *using* are easy to reach for by reflex, and each one can stand for many different relationships (ownership, purpose, cause, part and whole, tool, source). When the sentence does not say which relationship it means, the reader has to guess. Readers who are learning English, and readers who read literally, guess worst.

For each preposition, ask what relationship it states. If you cannot answer in one phrase, replace it with a verb that names the relationship.

> **NOTE:**
>
> **Example 3 (Naming the relationship)**  
>
> > ❌ The error of the prediction is large.
> >
> > ✅ The prediction misses the observed outcome by a large amount.
>
> *Of* could mean the error the prediction makes, the error in the way it was computed, or an error that belongs to the prediction in some other way. The verb *misses* says which.
>
> > ❌ We fit the model for the training set.
> >
> > ✅ We estimate the model’s coefficients from the training set.
>
> *For* could mean on behalf of, in order to serve, or using. *From* states the relationship exactly: the training set is the source of the estimates.

Keep a plain preposition when it states the relationship exactly, such as *in* for location and *by* for the agent of a passive verb.

# 3 Names of concepts

A name should tell the reader which concept, model, or quantity you mean, and should mean the same each time.

## 3.1 Give a technical word one meaning

A word that names a technical concept keeps that one meaning on every page. Two fields often use the same word for different concepts. When a reader encounters the word in its second sense, they must stop and work out which concept the sentence means.

Pick the word’s established meaning in the course sequence, and name the other concept with a different phrase. If the other field’s word is still useful, list it as a labeled alias in the definition of the concept it names.

For example, *hypothesis* means a statistical hypothesis: a claim about a [population](../chapters/defining-terms.llms.md#def-population), such as a null hypothesis that a test examines. In machine learning, *hypothesis* also names a candidate prediction [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function).

> ❌ The learner picks one hypothesis from the hypothesis set.
>
> ✅ The learner picks one function from the prediction function family.

The definition of the prediction function family can then say that machine-learning texts call it a *hypothesis class* or *hypothesis space*.

Likewise, call the inverse of a covariance matrix the [*concentration matrix*](https://morrison-lab.github.io/pds/variance-covariance.html#def-precision-matrix), not the *precision matrix* (Ezra, 2026-11-28). In a machine-learning course, [*precision*](https://morrison-lab.github.io/lds/chapters/metrics.html#def-precision) already names a classification metric: the fraction of a classifier’s positive predictions that are correct. A reader who meets “precision matrix” beside that metric must stop and work out which precision the sentence means.

> ❌ The graphical lasso estimates a sparse precision matrix.
>
> ✅ The graphical lasso estimates a sparse concentration matrix.

The pds definition of the concentration matrix then lists *precision matrix* as a labeled alias, because many sources use that name.

## 3.2 Call the distribution Gaussian

The word *normal* names several unrelated concepts in mathematics and statistics. It names the normal equations of least squares, a normal vector perpendicular to a surface, and a normal subgroup. In everyday use, it also means *typical*. When the subject is the distribution, *Gaussian* has no such competing meaning in the same context, so use it.

> ❌ The errors need not be normal.
>
> ✅ The errors need not be Gaussian.

Use the same word in every phrase built on the distribution:

- Write *Gaussian distribution*, not *normal distribution*.
- Write *standard Gaussian*, not *standard normal*.
- Write *multivariate Gaussian*, not *multivariate normal*.
- Write *the errors are Gaussian*, not *the errors are normally distributed*.

Keep *normal* where it names a different concept, as in the *normal equations*. Keep *normal* in a quoted title or a cited name, such as `rnorm` in R, where you report what the source calls it.

## 3.3 Call the exponentiated coefficient an odds multiplier

In a [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) model, a change $\diff \vpredvar$ in the predictors multiplies the [odds](https://morrison-lab.github.io/pds/probability-basics.html#def-odds) by $\e{\dprod{\vcoef}{\diff \vpredvar}}$, and a one-unit increase in predictor $j$ multiplies them by $\e{\coef{j}}$. Call that number the *odds multiplier* of the change, not the *odds factor* (Ezra, 2026-11-12). *Multiplier* says what the number does to the odds, while *factor* already has other meanings in these notes:

- a [categorical variable](https://morrison-lab.github.io/sds/data.html#def-categorical-var) in R;
- a latent variable in factor analysis;
- a number that divides another.

> ❌ The odds factor of a one-unit increase in age is $\e{\coef{\text{age}}}$.
>
> ✅ The odds multiplier of a one-unit increase in age is $\e{\coef{\text{age}}}$.

The symbol stays $\oddsfactor$, written with the shared `\oddsfactor` macro: the rule is about the word in the prose, not the macro’s name.

## 3.4 Name the model and the fitting method separately

A model and the method that fits it are two separate choices. The model is the structure assumed for how the outcome depends on the parameters:

- the distribution of the outcome;
- the link function;
- the mean structure;
- any random effects or hierarchy.

The fitting method is how the parameters are learned from the data under that structure, such as least squares, maximum likelihood, or Bayesian inference. Either choice can be changed without the other: a [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) model fitted by maximum likelihood and the same model fitted by Bayesian inference are one model fitted two ways. So a paradigm word such as *Bayesian* or *frequentist* describes the method, never the model (Ezra, 2026-09-28).

> ❌ We fit a Bayesian logistic regression model.
>
> ✅ We fit a logistic regression model by Bayesian inference.

The [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) belongs to Bayesian inference, not to the model. So does a [hyperprior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-hyperprior) on the top-level parameters of a [hierarchical model](https://morrison-lab.github.io/sds/bayesian-inference.html#def-hierarchical-model). Write “a hierarchical model fitted by Bayesian inference”, not “a Bayesian hierarchical model”.

A phrase is fine when it names only a method, such as *Bayesian inference* or *the [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) of* $\coef{j}$. So is a phrase that names something done across models, such as *Bayesian model comparison*.

Rewording around the paradigm word does not fix a sentence that still credits the method with a property of the model:

> ❌ A [linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) model whose parameters are estimated by Bayesian inference is probabilistic.
>
> ✅ A linear regression model with Gaussian errors is probabilistic, because it gives the outcome a distribution for each value of the predictors.

## 3.5 Name a quantity for what it is

A name should say what kind of thing the quantity is. Each kind of quantity has its own name:

- **A variance** measures spread.
- **A risk** is an expected loss.
- **An error** is a realized difference between a prediction and an outcome.

Calling a variance an error, or calling a quantity “irreducible” without saying given what, misleads the reader.

For example, the variance of the outcome given the inputs is the *residual variance*. It is a component of the expected squared prediction error, not an error, and it is irreducible only given the inputs the model uses: a further input that predicts the outcome reduces it.

> ❌ The irreducible error is the part no model can remove.
>
> ✅ The residual variance is the part no model using the same inputs can remove.

Mention the common name once, as an alias in the definition, and use the accurate [term](../chapters/defining-terms.llms.md#def-term) everywhere else. No mechanical check can tell a misleading name from an accurate one, so this rule is enforced by review.

## 3.6 Name a group instead of saying what it is not

When a group has a name, use the name instead of a phrase such as “sentences that are not”. The phrase says only what the group lacks, and the reader must look back for the word it leaves out.

Try these wordings in order:

1.  An established name, such as “odd integers” for the integers that are not even.
2.  The other group’s name with a prefix, such as “nondeclarative sentences”.
3.  The full phrase, such as “collections that are not partitions”, when no name is familiar to your readers. Do not stop at “that are not”.

Check that the name covers exactly the group you mean. A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that is not increasing need not be decreasing, so “decreasing functions” cannot replace “functions that are not increasing”.

> **NOTE:**
>
> **Example 4**  
>
> # 4 Naming the second group in a title
>
> > ❌ Declarative sentences, and sentences that are not
> >
> > ✅ Declarative and nondeclarative sentences

## 4.1 Write the full phrase

Do not leave out words the phrase needs to be complete. A clipped phrase such as “the true mean function” asks the reader to supply the missing words, and the reader may supply different ones than you meant. Readers who are learning English, and readers who read literally, cannot always recover them. Name what the object is a function of, and what it is conditional on.

Name a function with the word “function”: write “cost function”, “loss function”, “logit function”, and “logistic function”, not “the cost”, “the loss”, “the logit”, or “the logistic”, when the sentence is about the function itself. Do not clip a technical term, even one that the text has introduced. Write the full term at every use. An acronym or initialism is neither clipped nor elliptical, and this rule allows it. The rule covers every named function. A bare name without “function” means the value of the function at a specific input, and “X function” means the function itself:

- **Cost:** the cost of a particular parameter vector is the value of the cost function there.
- **Loss:** the loss of one observation is the value of the loss function at that observation.
- **Logit:** the logit of a particular probability is the value of the logit function at that probability.

Name the input in the sentence or its context, so the reader can tell a value from the function.

The same rule applies to symbols. Write a function with its argument, such as $\truemeanf{\predvar}$, not the bare function name, unless the sentence is about the function as a whole and the page has said so. A symbol in a sentence should look like the same symbol in the display equation it refers to.

> **NOTE:**
>
> **Example 5 (Writing the full phrase and the argument)** The display equation is $\Outvar = \truemeanf{\predvar} + \noise$.
>
> > ❌ The outcome variable is the true mean function plus noise.
> >
> > ✅ The outcome variable is the true mean function of the outcome variable given the input value $\predvar$, namely $\truemeanf{\predvar}$, plus noise.

> **NOTE:**
>
> **Example 6 (Naming a function in full)**  
>
> > ❌ The cost is convex in the parameters.
> >
> > ✅ The cost [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is convex in the parameters.
>
> > ❌ The logit is the inverse of the logistic.
> >
> > ✅ The logit function is the inverse of the logistic function.
>
> > ✅ The cost of the initial parameter vector is 4.2, and each step lowers it. (A value of the cost function at a specific input, so “function” is not needed.)

# 5 Words that depend on context

Words such as “it”, “above”, “now”, and “also” get their meaning from the text or the time around them, so a reader can take a different meaning from the one you intend.

## 5.1 Name the referent when a closer noun could take the pronoun

A reader attaches a pronoun or a demonstrative, such as *it*, *this*, *that*, *which*, or *they*, to the nearest noun phrase before the pronoun that fits the grammar. When that noun phrase is not the one you mean, the sentence still reads smoothly, so the reader takes away the wrong fact without ever being unsure. Rereading your own draft rarely catches the mistake, because you already know the referent. Check the grammar instead of the sense: find the nearest noun phrase before each pronoun, and ask whether that noun phrase is the one you mean. If it is not, replace the pronoun with the noun.

> ❌ The lasso shrinks the coefficients toward zero, as ridge regression does, but it sets some of them exactly to zero.
>
> ✅ The lasso shrinks the coefficients toward zero, as ridge regression does, but the lasso sets some of them exactly to zero.

In the ❌ version, the nearest noun phrase before *it* is “ridge regression”, so the sentence says that ridge regression sets coefficients to zero. Ridge regression shrinks coefficients but does not set them exactly to zero. Rewording the clause does not help if a noun phrase you do not mean still sits closer to the pronoun.

Keep a pronoun whose nearest noun phrase is the one you mean:

> ✅ The lasso sets some coefficients exactly to zero, so it also selects variables.

## 5.2 Refer to a place in the document by its label

Do not use “above” or “below” for a position in a document. The same source renders as a web page, a slide deck and a handout, and each format orders and breaks the content differently, so “above” can point at nothing, or at the wrong thing. Style guides advise “earlier” or “preceding” and “later” or “following” for a position in a document ([Google, n.d.](#ref-google2025style), entry “above”; [Google, n.d.](#ref-google2025style), entry “below”). Prefer the label of the result, figure, table or section, because a label tells the reader what to find and survives a reordering.

> **NOTE:**
>
> **Example 7 (Replacing “above” with a label)**  
>
> > ❌ The next figure draws the fits behind the table above.
> >
> > ✅ The next figure draws the fits behind `@tbl-fits`.
>
> The rewrite needs a label on the table, so labeling it is part of the fix. Quarto renders `@tbl-fits` as “Table 2”, and the number follows the table when the page changes. A comparison, such as “a value above the threshold”, does not refer to a position in the document and is fine.

## 5.3 Give a date or a version instead of a time-relative word

Do not write “now”, “new” or “currently” for a state that will change. The Google style guide says these words “can render such documentation inaccurate, outdated, or unmeaningful” ([Google, n.d.](#ref-google2025style), “Timeless documentation”) and says of “currently”: “Avoid because this word is implied” ([Google, n.d.](#ref-google2025style), entry “currently”). Say which date, version or release the statement holds for.

The guide does not list “recently”, but it fails the same way. In course notes it also fails when pages reorder, because “recently” assumed an order of lectures that the page does not fix.

> **NOTE:**
>
> **Example 8 (Replacing “recently” with a pointer)**  
>
> > ❌ A missing *that* is a common cause of garden-path sentences, as we recently saw.
> >
> > ✅ A missing *that* is a common cause of garden-path sentences, as [Avoid garden-path sentences](../chapters/grammar.llms.md#avoid-garden-path-sentences) shows.

## 5.4 Keep “this” and “also” out of consecutive sentences

The Stanford course notes on mathematical writing say to “avoid words like ‘this’ or ‘also’ in consecutive sentences”. They explain that such words, and “unusual or polysyllabic utterances”, “tend to stick in a reader’s mind longer than other words, and good style will keep ‘sticky’ words spaced well apart” ([Knuth et al. 1987](#ref-knuth1987mathematical), point 9). So avoid using “this” or “also” in two sentences in a row.

> **NOTE:**
>
> **Example 9 (Spacing out “this” and “also”)**  
>
> > ❌ This model also fits the training data well. This fit also holds on the test set.
> >
> > ✅ The model also fits the training data well. Its fit carries over to the test set.
>
> The ❌ pair uses “this” and “also” in both sentences. The ✅ pair rewords the sentences but keeps both claims, and uses “also” once and “this” not at all, without a synonym such as “too” in the second sentence.

The same point of the notes says to “use parallelism when parallel concepts are being discussed” ([Knuth et al. 1987](#ref-knuth1987mathematical), point 9). A word repeated to make two statements parallel is repeated on purpose, so keep it, as [Repeat the wording of parallel results, then point out the difference](../chapters/theorems.llms.md#repeat-the-wording-of-parallel-results-then-point-out-the-difference) describes.

Back to top

## References

Google. n.d. *Google Developer Documentation Style Guide*. Web page. <https://developers.google.com/style>.

Knuth, Donald E., Tracy Larrabee, and Paul M. Roberts. 1987. *Mathematical Writing*. <https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf>.

Wikipedia contributors. 2026. *History of English — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/History_of_English>.
