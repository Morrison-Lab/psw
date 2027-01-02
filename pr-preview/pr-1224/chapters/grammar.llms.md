# Grammar

Code

Published

Last modified: 2027-01-02 03:28:26 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. Anthropic’s AI model Claude drafted later revisions and additions. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

> **NOTE:**
>
> **Definition 1 (Grammar)**  
>
> The **grammar** of a language is the system of rules by which the people who use the language form its words and combine the words into sentences ([Wiktionary contributors 2026b](#ref-wiktionary_grammar); [Wikipedia contributors 2026b](#ref-wikipedia_grammar)).

> **NOTE:**
>
> **Example 1 (Agreement is part of English grammar)**  
>
> “The estimates are close” follows a rule of English [grammar](#def-grammar), and “the estimates is close” breaks that rule. The rule says which form of the verb combines with a plural subject.

> **NOTE:**
>
> **Example 2 (Spelling is not part of grammar)**  
>
> American writers usually spell the word “color”, and British writers usually spell it “colour”. The rule that chooses between these spellings is not part of the [grammar](#def-grammar) of English. Both are spellings of one word, which combines with other words in the same way.

In linguistics, [grammar](#def-grammar) usually excludes spelling and punctuation ([Wikipedia contributors 2026b](#ref-wikipedia_grammar), introduction). Punctuation still belongs beside grammar in a style guide, because punctuation shows a reader how the words of a sentence combine. Good style also goes further than grammar: when two sentences both follow the rules, choose the one that is easier to read.

Clear grammar removes friction between your ideas and your reader. This chapter collects a few grammatical habits that consistently make scientific writing easier to read.

# 1 Pronouns

A pronoun stands for a noun that the reader must find. These three sections cover the kinds of pronouns that most often leave the reader searching.

## 1.1 Relative pronouns

Relative pronouns introduce a clause that describes a preceding noun. The relative pronouns are:

- *that*
- *which*
- *who*
- *whom*
- *whose*

Two habits make these clauses easier to read: choosing between *that* and *which* correctly, and keeping the relative pronoun rather than dropping it.

### 1.1.1 Restrictive vs. non-restrictive clauses: *that* vs. *which*

> **NOTE:**
>
> **Definition 2 (Restrictive clause)** A **restrictive clause** is a relative clause that identifies which thing you mean, and that cannot be removed without changing the meaning of the sentence.

> **NOTE:**
>
> **Definition 3 (Non-restrictive clause)** A **non-restrictive clause** is a relative clause that adds information the reader does not need in order to know which thing you mean.

Use *that* for a [restrictive clause](#def-restrictive-clause). Use *which*, set off by commas, for a [non-restrictive clause](#def-non-restrictive-clause).

> **NOTE:**
>
> **Example 3 (Restrictive clause (*that*))**  
>
> > The dataset **that** we collected in 2023 contains 4,000 records.
>
> The clause “that we collected in 2023” tells the reader which dataset we mean. Removing it changes the meaning, so the clause is restrictive and takes *that* with no comma.

> **NOTE:**
>
> **Example 4 (Non-restrictive clause (*which*))**  
>
> > Our 2023 dataset, **which** contains 4,000 records, is publicly available.
>
> The clause “which contains 4,000 records” adds a detail, but the reader already knows which dataset we mean. The clause is non-restrictive, so it takes *which* and is set off by commas.

A quick test: if you can drop the clause without changing which thing you are describing, use *which* and commas; otherwise, use *that*.

### 1.1.2 Attach a relative pronoun to the nearest noun

A relative pronoun refers to the noun just before it. When *whose*, *which*, *that*, or *who* follows two or more nouns, the reader takes the closest one as the referent. If you mean an earlier noun, repeat it, and start a new sentence with it. The nearest-noun rule is one case of the general rule for every pronoun: each one has a single antecedent that the reader can identify without guessing (see also [Demonstrative pronouns](#demonstrative-pronouns)). No automated check enforces the relative-pronoun case, because deciding what a pronoun refers to takes meaning, not pattern matching, so a reviewer reads for it.

> **NOTE:**
>
> **Example 5 (Repeating the noun a relative pronoun should attach to)**  
>
> > ❌ We place a Gaussian distribution on each coefficient, **whose** variance is fixed in advance.
> >
> > ✅ We place a Gaussian distribution on each coefficient. **The distribution’s** variance is fixed in advance.
>
> In the first sentence, “whose” can refer to “coefficient”, the nearest noun, although the writer means the distribution. Naming “the distribution” removes the guess.

### 1.1.3 Do not omit relative pronouns

English lets you drop a relative pronoun in some sentences, but keeping it makes the structure of the sentence explicit and easier to parse on the first read. Prefer to keep *that*, *which*, or *who*, even when the grammar would let you drop it.

> **NOTE:**
>
> **Example 6 (Restoring an omitted relative pronoun)**  
>
> > ❌ This body of work laid the methodological groundwork I now apply to enteric fever.
> >
> > ✅ This body of work laid the methodological groundwork **that** I now apply to enteric fever.
>
> The word “that” signals immediately that a describing clause is beginning, so the reader does not briefly misread “the methodological groundwork I” as a single phrase and then have to backtrack.

Dropping the pronoun is especially misleading after *those*, because *those* can also start a noun phrase, as in “those topics”, so the reader first tries to join it to the word that follows.

> **NOTE:**
>
> **Example 7 (Restoring *that* after *those*)**  
>
> > ❌ The topics listed are only those their catalog descriptions name.
> >
> > ✅ The topics listed are only those **that** their catalog descriptions name.
>
> Without “that”, the reader expects a noun right after “those”, and has to reread when the next word, “their”, turns out not to be a noun.

## 1.2 Demonstrative pronouns

There are four demonstrative words:

- *this*
- *that*
- *these*
- *those*

They can serve two roles. As adjectives, they modify a noun: “**this** result”, “**those** samples”. As standalone pronouns, they replace a noun: “**This** shows…”, “**That** means…”.

When a demonstrative stands alone as a pronoun, the reader has to search backward for its referent — and often the referent is a whole preceding clause rather than a single noun, which leaves the reference ambiguous. Prefer to follow a demonstrative with the noun it points to, so the reference is explicit. [Relative pronouns](#relative-pronouns) follow the same rule: a clause that starts with *whose* or *which* attaches to the nearest noun before it. The adverbs *here* and *there* point the same way: “getting there” leaves the reader to guess where “there” is. Use *here*, *there*, *then*, or a bare *this* only when its referent is proximal, that is, named just before it in the same clause. When the referent is farther back, in an earlier clause, sentence, or heading, repeat its name instead.

A demonstrative at the end of a sentence has no room after it for a naming noun, so a bare sentence-final *this* or *that* always leaves its referent unnamed. End the sentence with the noun instead.

> **NOTE:**
>
> **Example 8 (Naming the referent)**  
>
> > ❌ The model overfit the training data. **This** poses a problem for deployment.
> >
> > ✅ The model overfit the training data. **This overfitting** poses a problem for deployment.
> >
> > ❌ The first model’s estimates were biased upward. The second model avoids **this**.
> >
> > ✅ The first model’s estimates were biased upward. The second model avoids **this bias**.
>
> Adding the nouns “overfitting” and “bias” states exactly what each “this” refers to, instead of leaving the reader to infer it. The second pair ends its sentence with the demonstrative, so the fix has to add the noun after it, at the very end.

> **NOTE:**
>
> **Example 9 (Naming the place instead of saying “there”)**  
>
> > ❌ The bias of a prediction at an input is the average fit there minus the true mean function there.
> >
> > ✅ The bias of a prediction at an input $\predvar$ is the average fit at $\predvar$ minus the true mean function at $\predvar$.
>
> In the first version, each “there” points back past a whole noun phrase to “an input”, so the reader has to work out that both functions are evaluated at that input. The second version names the input $\predvar$ and repeats it at each comparison.

## 1.3 Quantifiers used as pronouns

Words that say how many, or how much, of something cause the same problem as demonstratives when they stand alone in place of a noun. Grammars call these words *quantifiers*, and call a quantifier that stands alone an *indefinite pronoun*. The common ones are:

- *both*
- *all* (and counted forms such as *all three*)
- *each*
- *any*
- *some*
- *most*
- *many*
- *few*
- *none*

*Every* belongs to the same family, but it cannot stand alone (“every” needs a noun, as in “every model”), so it never causes this problem.

You do not need a complete list of quantifiers to apply the advice. Whenever a quantifier stands where a noun should be, the reader has to search backward to find out what it quantifies. Follow the quantifier with the noun: “**both models**”, “**all three estimators**”, “**each interval**”. An “of” phrase that names the noun works too: “**none of the intervals**”.

> **NOTE:**
>
> **Example 10 (Naming what a quantifier refers to)**  
>
> > ❌ We fit a linear model and a spline model to the 2019 and 2020 surveys. **Both** return the same fit.
> >
> > ✅ We fit a linear model and a spline model to the 2019 and 2020 surveys. **Both models** return the same fit.
>
> In the first version, “both” could mean the two models or the two surveys. Adding “models” settles which pair the sentence is about.

# 2 Avoid garden-path sentences

A *garden-path sentence* leads the reader into one reading and then forces them to go back and reread when the rest of the sentence does not fit ([Wikipedia: Garden-path sentence](https://en.wikipedia.org/wiki/Garden-path_sentence)). The sentence may be grammatical, but the reader parses it twice.

A common cause of garden-path sentences in technical writing is a clause that describes a noun but has lost its opening *that* or *that were*. Without the pronoun, the reader takes the noun and the start of the clause as one phrase and has to reattach the words that follow. [Do not omit relative pronouns](#do-not-omit-relative-pronouns) gives the general rule.

When you reread a sentence and stumble, find the point where your first reading went wrong, and rewrite the sentence so that the first reading is the right one.

> **NOTE:**
>
> **Example 11 (Rewriting a garden-path sentence)**  
>
> > ❌ Report only SHAs a command you ran printed in full.
> >
> > ✅ Report only SHAs that appeared in full in the output of a command that you ran.
>
> In the first version, the reader takes “SHAs a command you ran” as one phrase, then reaches “printed” and has to work out that “a command you ran printed in full” is a clause describing the SHAs. The rewrite marks the clause with “that” and keeps each verb next to its own subject.

A phrase that opens a sentence with a verb ending in “-ing”, such as “Setting the gradient to zero”, describes the subject of the clause that follows it. The reader attaches the phrase to that subject, so the subject must be the one that does the action ([Strunk 1920](#ref-strunk1920elements), rule 7). When it is not, the phrase is called a *dangling modifier*, and the reader has to go back and find who acted.

> **NOTE:**
>
> **Example 12 (Attaching an opening phrase to its subject)**  
>
> > ❌ Setting the gradient to zero, the normal equations follow.
> >
> > ✅ Setting the gradient to zero gives the normal equations.
>
> In the ❌ version the subject is “the normal equations”, which do not set anything to zero. The ✅ version makes the opening phrase the subject of “gives”.

# 3 Avoid scope ambiguity

> **NOTE:**
>
> **Definition 4 (Scope ambiguity)** A phrase has **scope ambiguity** when a modifier in it can attach to more than one part of the phrase, so that the phrase has two or more grammatical readings ([Wikipedia: Syntactic ambiguity](https://en.wikipedia.org/wiki/Syntactic_ambiguity)).

> **NOTE:**
>
> **Example 13 (Two readings of “competing fairness criteria”)**  
>
> > ❌ Competing fairness criteria
>
> The phrase has [scope ambiguity](#def-scope-ambiguity), because “competing” can attach to either of the two words after it:
>
> - **Competing (fairness criteria):** “competing” describes the criteria, and the phrase means fairness criteria that conflict with one another.
> - **(Competing fairness) criteria:** “competing” describes “fairness”, and the phrase means criteria that come from competing notions of fairness.
>
> Each reading has its own rewrite:
>
> > ✅ Fairness criteria that conflict with one another
> >
> > ✅ Criteria from competing notions of fairness

[Scope ambiguity](#def-scope-ambiguity) is most common when two or more modifiers stand in front of a noun. Each modifier may describe the noun at the end, or the modifier next to it, and the reader cannot ask which one you meant. Decide which grouping you mean, and rewrite the phrase with a preposition or a relative clause so that only that grouping fits. When two of the words form a [compound modifier](#def-compound-modifier), a hyphen can also fix the grouping, as the [Hyphenate a compound modifier before its noun](#hyphenate-a-compound-modifier-before-its-noun) section shows later on this page. When every modifier is a noun, the [Rewrite noun strings and hidden verbs](../chapters/inclusive-writing.llms.md#rewrite-noun-strings-and-hidden-verbs) section gives the same advice.

A limiting word such as “only” or “even” can attach to more than one part of a sentence in the same way. Put it right before the word or phrase that it limits ([Strunk 1920](#ref-strunk1920elements), rule 16).

> **NOTE:**
>
> **Example 14 (Placing “only” before what it limits)**  
>
> > ❌ The lasso only sets some [coefficients](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) to zero.
> >
> > ✅ The lasso sets only some coefficients to zero.
>
> In the ❌ version “only” can limit the verb, and the sentence then says that setting coefficients to zero is all the lasso does, though the lasso also shrinks the coefficients that it keeps. The ✅ version puts “only” before “some coefficients”, so it says that the lasso leaves the other coefficients nonzero.

# 4 Complete a word that names a relation

## 4.1 Name the object of a relational noun

Some nouns name a relation, so they are incomplete without the thing they relate to. Relational nouns include:

- *cause* (of what?)
- *effect* (of what, on what?)
- *reason* (for what?)
- *result* (of what?)
- *example* (of what?)

When one of these nouns appears without its “of” or “for” phrase, the reader has to recover the missing object from context, just as with a pronoun that has no clear referent. Write the object next to the noun.

> **NOTE:**
>
> **Example 15 (Comparing four versions of one sentence)** Each version tries to say what usually causes garden-path sentences.
>
> > 1.  A common cause in technical writing is a clause that describes a noun but has lost its opening *that* or *that were*.
> > 2.  In technical writing, a common cause is a clause that describes a noun but has lost its opening *that* or *that were*.
> > 3.  In technical writing, a common cause of garden-path parsing is a clause that describes a noun but has lost its opening *that* or *that were*.
> > 4.  A common cause of garden-path sentences in technical writing is a clause that describes a noun but has lost its opening *that* or *that were*.
>
> Versions 1 and 2 never say what the clause causes, so the reader has to look back to find what “cause” refers to. Version 3 names the object, “garden-path parsing”, but its fronted phrase delays the subject (see [Lead with the subject](../chapters/conciseness.llms.md#lead-with-the-subject)), and “garden-path parsing” introduces a second [term](../chapters/defining-terms.llms.md#def-term) for the “garden-path sentences” that the section defines. Version 4 names the object, uses the defined term, and starts with the subject.

A noun that names a characteristic is relational too: a bias, a [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance), an expected squared error, or a risk is always the bias, variance, error, or risk *of* something. Name the class of objects the characteristic describes, such as “the bias of an estimator” or “the expected squared error of a predictor”, every time the characteristic is stated, in a title as well as in prose. “The bias” alone leaves the reader to guess whether it belongs to an estimator, a prediction, or a fitted model.

> **NOTE:**
>
> **Example 16 (Naming what a bias describes)**  
>
> > 1.  The bias is the average fit minus the true mean function.
> > 2.  The bias of a prediction at an input $\predvar$ is the average fit at $\predvar$ minus the true mean function at $\predvar$.
>
> Version 1 never says what has the bias, so a reader who meets it as a theorem title cannot tell whether it is the bias of a coefficient estimate, a prediction, or a whole fitted model. Version 2 names the class of objects, predictions at an input $\predvar$, and names $\predvar$ again where the two functions are compared, instead of pointing back to it with “there”.

## 4.2 State what a necessity word is for

A necessity word says that an action or a property is needed: *should*, *must*, *needs to*, *ought to*, *has to*, or *is required*. Like a [relational noun](#relational-nouns), it is incomplete on its own, because an action is needed only *for* some purpose or *under* some condition. When the purpose is missing, the reader cannot tell whether the claim is a mathematical requirement, a convention, or the writer’s preference, or what goes wrong if the advice is ignored.

Name the purpose or the condition in the same sentence or the one before it, for example with a clause that starts with “for”, “so that”, or “otherwise”. The purpose can stay unstated only when the sentence before already names it, or when the requirement sits in a list whose heading names the goal.

> **NOTE:**
>
> **Example 17 (Stating what a requirement is for)**  
>
> > 1.  ❌ The sample size should be large.
> > 2.  ✅ For the [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) to be approximately Gaussian, the sample size must be large.
> > 3.  ❌ Predictors should be standardized before fitting a lasso model.
> > 4.  ✅ Predictors should be standardized before fitting a lasso model, so that the penalty shrinks every coefficient on the same scale.
>
> Version 1 does not say what a small sample would break, so the reader cannot judge how large is large enough. Version 2 names the goal, an approximately Gaussian sample mean, so the reader knows that the Gaussian approximation decides how large the sample must be. Version 3 does not say why standardizing helps, so the reader cannot tell whether the step applies to their data. Version 4 gives the reason, so a reader whose predictors already share one scale knows that the step changes nothing.

## 4.3 Name both sides of a comparison

A comparison has two sides: the one that you describe, and the one that you compare it with. A word such as “higher”, “better”, or “faster” is incomplete without the second side, just as a [relational noun](#relational-nouns) is incomplete without its object. When the second side is missing, the reader has to guess what it is ([Perelman et al. 1998, sec. 6.14.2](#ref-perelman1998mayfield)).

Check each comparison for three faults:

- **The second side is missing.** Add the second side after “than”, “as”, or “with”. A word such as “improved” can compare a group with its own past or with another group, so say which one you mean. A superlative needs the group that it was chosen from, as in “the heaviest of the 71 chicks”.
- **The two sides are different kinds of quantity or object.** Compare a weight with a weight, not with a group of chicks. To fix a mismatch, repeat the noun on the second side. If the noun is in the same clause, “that of” or “those of” can replace the noun.
- **The second side has two readings.** Add a short verb such as “did”, or repeat the words that the two sides share ([Perelman et al. 1998, sec. 6.14.3](#ref-perelman1998mayfield)).

You can leave out the second side in three cases:

- **The text already names the second side.** The name is in the sentence that makes the comparison or in the sentence before, and the reader has nothing else to choose from, as in “The old method took 40 seconds, and the new method was faster.”
- **The sentence ties the comparison to a change.** The second side is then the state before the change, as in “The reaction runs faster as the temperature rises.”
- **The words are a fixed phrase that compares nothing.** One such phrase is “higher education”.

> **NOTE:**
>
> **Example 18 (Naming the group that the casein group is compared with)**  
>
> The [`chickwts` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/chickwts.html) in R give the weights of 71 chicks, six weeks after the chicks were randomly allocated to six feed supplements. Each group is named for its supplement.
>
> > ❌ The casein group had a higher [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) weight.
> >
> > ✅ The casein group had a higher sample mean weight than the horsebean group did.
>
> A reader of the ❌ version may assume that the casein group came out ahead of all five other groups. The casein group did not: the sample mean weight was 324 g in the casein group, 160 g in the horsebean group, and 329 g in the sunflower group. The ✅ version claims only what the data show.

> **NOTE:**
>
> **Example 19 (Comparing a weight with a weight)**  
>
> The groups are the ones in [Example 18](#exm-missing-second-side).
>
> > ❌ The [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) weight of the casein group was higher than the horsebean group.
> >
> > ✅ The sample mean weight of the casein group was higher than that of the horsebean group.
>
> The ❌ version compares a weight with a group of chicks. In the ✅ version, “that of” stands for “the sample mean weight of”, so both sides are weights.

> **NOTE:**
>
> **Example 20 (Separating two readings of “than”)**  
>
> > ❌ The reviewers trusted the simulation more than the authors.
> >
> > ✅ The reviewers trusted the simulation more than the authors did.
> >
> > ✅ The reviewers trusted the simulation more than they trusted the authors.
>
> In the ❌ version, the authors could be people who trusted the simulation or people whom the reviewers trusted. Each ✅ version adds a verb, so only one reading remains.

# 5 Verbs

## 5.1 Give every clause its own verb

Give every clause its own verb. Do not leave a verb out of a clause and let the reader copy it from the clause before. Linguists call this omission *gapping*, a kind of *ellipsis*: in “statistics calls it the intercept, and machine learning the bias”, the second clause has lost “calls it”. A clause that has lost its verb and everything after it, as in “statistics calls it the intercept, and machine learning too”, has the same problem.

A reader has to notice the gap, find the verb it stands for, and carry it over. A reader who is learning English may not see the gap at all, and may read “machine learning the bias” as a phrase about learning. Writing the verb out costs a word or two.

> **NOTE:**
>
> **Example 21 (Restoring a dropped verb)**  
>
> From a definition of the [offset](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#def-affine-offset) of an [affine map](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#def-affine-map) in the lads notes, with the symbol for the offset changed to $\vcoef_{0}$:
>
> > ❌ In the definition of an affine map, the vector $\vcoef_{0}$ is called the offset of $f$ (statistics also calls it the intercept, and machine learning the bias).
> >
> > ✅ In the definition of an affine map, the vector $\vcoef_{0}$ is called the offset of $f$. Statistics also calls it the intercept, and machine learning calls it the bias.
>
> From a proof about chains of inequalities, in the mcs notes:
>
> > ❌ So two steps that are each $\le$ or $<$ give $<$ if either is $<$, and otherwise $\le$.
> >
> > ✅ So two steps that are each $\le$ or $<$ give $<$ if either is $<$, and they give $\le$ otherwise.
>
> In each ✅ version, every clause has its own verb, so the reader does not have to copy one across.

The rule is about clauses, not about lists. One verb can take several subjects or several objects in a single clause: “Statistics and machine learning both use the [term](../chapters/defining-terms.llms.md#def-term)” has one clause and one verb. One subject can also take several verbs, each written out: “The lasso shrinks the coefficients and sets some of them to zero.” A short verb such as “does” can stand in for a verb phrase in the same sentence, as in “Ridge regression shrinks the coefficients, and the lasso does too”, because the reader still sees a verb in each clause.

This rule covers words left out of a sentence. The ellipsis mark for the omitted terms of a sequence belongs in math, as in $x_1, \ldots, x_n$. The section [Do not clip a term](../chapters/inclusive-writing.llms.md#do-not-clip-a-term) in the inclusive-writing chapter covers words left out of a technical term.

## 5.2 Match each verb to its subject

Give a singular subject a singular verb, and give a plural subject a plural verb. Check with the most care when another noun stands between the subject and the verb, because the verb can end up matching the nearer noun. To check a sentence, find its verb. Ask who or what the verb is about. Then read the verb together with that noun.

> **NOTE:**
>
> **Example 22 (Matching a verb to its own subject)**  
>
> This sentence describes R’s [`ChickWeight` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ChickWeight.html), which record the weights of 50 chicks as they grew.
>
> > ❌ The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the weights increase with age.
> >
> > ✅ The variance of the weights increases with age.
>
> The variance increases, so the verb is singular. The plural noun “weights” is only part of the phrase that says which variance is meant.

These subjects need more care:

- **Two nouns joined by “and”** are plural: “the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) and the [intercept](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept) are estimated together”. A pair that names one idea is singular: “trial and error is slow”. So is a pair after “each” or “every”: “every slope and every intercept is estimated”.
- **Two nouns joined by “or” or “nor”** take the verb that fits the nearer noun ([Purdue Online Writing Lab, n.d.](#ref-purdue_owl_agreement)): “neither the intercept nor the slopes are zero”.
- **A phrase such as “as well as” or “together with”** does not change the number of the subject ([Purdue Online Writing Lab, n.d.](#ref-purdue_owl_agreement)): “the intercept, as well as the slopes, is estimated”.
- “The number of” is singular, because the subject is “number”: “the number of chicks falls over time”.
- “A number of” means “several”, so a subject that starts with this phrase is plural: “a number of chicks have no weight on day 21”. When you know the count, give the count instead: “five chicks have no weight on day 21”.

## 5.3 Treat “data” as plural

Write “the data are”, not “the data is”. Write “these data”, not “this data”. General writing accepts both forms. Style guides disagree about technical writing. Three examples:

- The Google style guide asks for “the data is” ([Google, n.d.](#ref-google2025style), “data”).
- The APA style guide lists “data” among the irregular plurals ([American Psychological Association, n.d.](#ref-apa_plural_nouns)).
- The blog of the AMA Manual of Style quotes the advice to “always treat *data* as plural” in scientific writing ([AMA Style Insider 2013](#ref-ama2013troublesome)).

We follow the plural. When a journal asks for the singular, use the singular throughout the document.

For one value, write “value” or “measurement”. Some other nouns with Latin or Greek plurals also take plural verbs: “this criterion is” but “these criteria are”, and “this phenomenon is” but “these phenomena are”.

# 6 Appositive fronting

An *appositive* is a noun phrase that renames or describes the noun beside it. In “Bovine respiratory disease (BRD), a disease complex with a multifactorial etiology, kills calves”, “a disease complex with a multifactorial etiology” is an appositive of “BRD”. *Appositive fronting* moves the appositive to the start of the sentence, before the noun it describes, which then follows as the subject: “A disease complex with a multifactorial etiology, BRD is a leading cause of mortality in calves.” Often the subject becomes a pronoun, as in “A disease complex with a multifactorial etiology, it is a leading cause of mortality in calves”, which needs an antecedent for “it” in the sentence before.

Fronting is a stylistic choice, with costs and benefits.

**Benefits**

- It states the category before the specifics. The reader learns what kind of thing the subject is, then what is said about it.
- It joins two statements without a connecting verb such as “is” or “serves as”, so the sentence is shorter.
- It puts a familiar description first and the new claim last, where the reader’s attention lands.

**Costs**

- The fronted phrase must describe the grammatical subject that follows. Otherwise it dangles: “A disease complex with a multifactorial etiology, mortality in calves is high” says that mortality is a disease complex.
- The reader waits for the subject and verb, which runs against the advice to [lead with the subject](../chapters/conciseness.llms.md#lead-with-the-subject). A long fronted appositive delays them, and a reader may take the phrase for the subject (compare [Avoid garden-path sentences](#avoid-garden-path-sentences)).
- The sentence no longer asserts the description as a main-clause claim, so the reader may treat it as background even when it is the point.
- A pronoun subject (“it”) needs an antecedent in the previous sentence. A reader who cannot find it must stop to look.
- It seems more formal and literary, which suits some venues and not others.

**Guideline.** Front an appositive when it is short, familiar to the reader, and describes the subject. Keep the plain “X is Y” form when the description is the new information the paper depends on, when it is long, or when the subject is a pronoun without a clear antecedent.

> **NOTE:**
>
> **Example 23 (Plain and fronted forms)**  
>
> > Plain: Bovine respiratory disease (BRD) is a disease complex with a multifactorial etiology and serves as a significant cause of mortality among preweaned calves and weaned cattle alike.
> >
> > Fronted: A disease complex with a multifactorial etiology, BRD is a leading cause of mortality in both preweaned calves and weaned cattle.
>
> The fronted version is shorter and puts the category first. It works here because “a disease complex with a multifactorial etiology” describes BRD, the subject that follows it, and the subject is named, not a pronoun. If the multifactorial etiology is what the paper is about, the plain form states it as a claim the reader can challenge, and is the better choice.

# 7 Punctuation

## 7.1 Put a comma before the last item of a list

In a list of three or more items, put a comma before the “and” or “or” that closes the list. This comma is called the *serial comma*, or the *Oxford comma*. With it, the reader sees where each item ends, and does not have to guess whether the last two items form a pair.

Write “the mean, the median, and the mode”, not “the mean, the median and the mode”. The same holds when the items are long, are split across source lines, or contain math.

> **NOTE:**
>
> **Example 24 (Adding the serial comma)**  
>
> > ❌ We compare the lasso, ridge regression and elastic net.
> >
> > ✅ We compare the lasso, ridge regression, and elastic net.
>
> In the first version, a reader can take “ridge regression and elastic net” as a single method that combines the two. The comma before “and” shows that there are three methods.

A list of two items takes no comma: “the mean and the median”. A phrase that opens a sentence is set off by its own comma, and it does not make a list: “In practice, the mean and the median agree.”

A line that must keep a list without the serial comma, such as a quotation or the ❌ half of an example, takes the marker `<!-- check-serial-comma: allow -->`.

## 7.2 Join two independent clauses with more than a comma

An *independent clause* has its own subject and verb, and can stand alone as a sentence. Do not join two of them with only a comma ([Strunk 1920](#ref-strunk1920elements), rule 5). Strunk allows only a comma between very short clauses of the same form, as in “Man proposes, God disposes.” Anywhere else, the lone comma is an error called a *comma splice*. Repair it in one of three ways:

- Write two sentences.
- Put a comma and a conjunction, such as “and”, “but”, or “so”, between the clauses. The conjunction tells the reader how the second clause relates to the first.
- Put a semicolon between two short clauses whose relation is plain without a conjunction.

“However” and “therefore” are adverbs, not conjunctions. Put a period or a semicolon before one that starts an independent clause, and a comma after it.

> **NOTE:**
>
> **Example 25 (Repairing a comma splice)**  
>
> These sentences describe R’s [`ChickWeight` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ChickWeight.html), which record the weights of 50 chicks as they grew.
>
> > ❌ Chick 18 has only two weighings, we kept it in the analysis.
> >
> > ✅ Chick 18 has only two weighings, but we kept it in the analysis.
>
> The word “but” says that the two weighings were a reason to leave the chick out. The ❌ version leaves the reader to work out that relation.

The opposite error splits one sentence in two ([Strunk 1920](#ref-strunk1920elements), rule 6). A *dependent clause* has a subject and a verb, but cannot stand alone as a sentence. It often starts with a word such as “although”, “because”, or “which”. Keep it in the sentence that it belongs to:

> ❌ We kept chick 18 in the analysis. Although it has only two weighings.
>
> ✅ We kept chick 18 in the analysis, although it has only two weighings.

## 7.3 Hyphenate a compound modifier before its noun

> **NOTE:**
>
> **Definition 5 (Compound modifier)** A **compound modifier** is a group of two or more words that describes a noun as a single adjective would ([Wikipedia contributors 2026a](#ref-wikipedia_compound_modifier); [Wiktionary contributors 2026a](#ref-wiktionary_compound_modifier)).

> **NOTE:**
>
> **Example 26 (Telling a compound modifier from separate adjectives)**  
>
> - **A small-sample correction:** “small” describes the sample, not the correction, so “small-sample” is a [compound modifier](#def-compound-modifier).
> - **A large retrospective study:** each adjective describes the study by itself, so the two adjectives are not a compound modifier and take no hyphen.

When a [compound modifier](#def-compound-modifier) comes right before its noun, join its words with a hyphen. The hyphen shows the reader which words belong together. The Google style guide asks for this hyphen “if needed for clarity”, and says that adding one is “almost never wrong”, apart from the exceptions that the guide lists ([Google, n.d.](#ref-google2025style), “Hyphens”). We recommend adding it by default: you know which reading you mean, so you may not notice that there is another one.

> **NOTE:**
>
> **Example 27 (Joining the words that belong together)**  
>
> The [Akaike information criterion](https://morrison-lab.github.io/sds/model-validation.html#def-aic) has a corrected version for small samples ([Hurvich and Tsai 1989](#ref-hurvich1989regression)).
>
> > ❌ The corrected version adds a small sample correction to the original criterion.
> >
> > ✅ The corrected version adds a small-sample correction to the original criterion.
>
> In the ❌ version, “small” can describe the correction. In the ✅ version, “small” describes the sample, which is the true reading: for a given number of [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter)s, the correction grows as the sample shrinks.

A number and its unit also form a compound modifier. Keep the unit singular: “a 12-week trial”, not “a 12 weeks trial”. Before an abbreviated unit, use a space instead of a hyphen: “a 5 mg dose”.

When two modifiers share their last word, you can write that word once. Keep the hyphen on the first modifier: “first- and second-order [derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative)”.

Leave the hyphen out in these common cases, unless the reader could misread the phrase without the hyphen:

- **The modifier comes after its noun:** “an age-adjusted rate”, but “the rate is age adjusted”.
- **The first word is an adverb that ends in “-ly”:** “a randomly assigned treatment”. The ending already shows that the adverb describes the word after it. In “early-stage cancer”, “early” is an adjective, so the hyphen stays.
- **The first word is an adverb of degree, such as “very” or “more”:** “a very small sample”. Add the hyphen when “more” could mean a greater number: “more-precise estimates” are not additional estimates.
- **The compound is a familiar name that is usually written without a hyphen:** “a machine learning model”. When both spellings are common, as with “[least-squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) line”, use the hyphen.

The words of a compound modifier can also form a noun. The noun usually takes no hyphen: “we fit the line by least squares”.

When the dictionary lists an adjective or a noun with a hyphen, always keep that hyphen. Examples are the adjective in “the study was cross-sectional” and the noun in “two years of follow-up”.

A hyphen shows which words belong together, but it does not say how they are related. When a modifier has more than two words and is not an established name, or when the reader could still take the phrase in two ways, move words after the noun, as the [Rewrite noun strings and hidden verbs](../chapters/inclusive-writing.llms.md#rewrite-noun-strings-and-hidden-verbs) section describes:

> ❌ We report the two-year-follow-up completion rate.
>
> ✅ We report the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of patients who completed two years of follow-up.

Keep an established name of more than two words before its noun, and spell the name as your field does: “an intention-to-treat analysis”, “a [Markov chain Monte Carlo](https://morrison-lab.github.io/rme/chapters/mcmc.html#def-mcmc) sampler”.

Back to top

## References

AMA Style Insider. 2013. *Ex Libris: Grammar Girl’s 101 Troublesome Words You’ll Master in No Time*. Blog post. <https://amastyleinsider.com/2013/06/19/ex-libris-grammar-girls-101-troublesome-words-youll-master-in-no-time/>.

American Psychological Association. n.d. *Plural Nouns*. APA Style, web page. <https://apastyle.apa.org/style-grammar-guidelines/grammar/plural-nouns>.

Google. n.d. *Google Developer Documentation Style Guide*. Web page. <https://developers.google.com/style>.

Hurvich, Clifford M., and Chih-Ling Tsai. 1989. “Regression and Time Series Model Selection in Small Samples.” *Biometrika* 76 (2): 297–307. <https://doi.org/10.1093/biomet/76.2.297>.

Perelman, Leslie C., James Paradis, and Edward Barrett. 1998. *The Mayfield Handbook of Technical & Scientific Writing*. Mayfield Publishing Company. <https://web.mit.edu/course/21/21.guide/home.htm>.

Purdue Online Writing Lab. n.d. *Subject/Verb Agreement*. Web page. <https://owl.purdue.edu/owl/general_writing/grammar/subject_verb_agreement.html>.

Strunk, William, Jr. 1920. *The Elements of Style*. Harcourt, Brace; Howe. <https://www.gutenberg.org/ebooks/37134>.

Wikipedia contributors. 2026a. *Compound Modifier — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Compound_modifier>.

Wikipedia contributors. 2026b. *Grammar — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Grammar>.

Wiktionary contributors. 2026a. *Compound Modifier — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/compound_modifier>.

Wiktionary contributors. 2026b. *Grammar — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/grammar>.
