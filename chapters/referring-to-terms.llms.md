# Linking terms and making assumptions explicit

Code

Published

Last modified: 2027-01-01 02:36:28 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A reader can open a document in the middle, so a sentence can use a [term](../chapters/defining-terms.llms.md#def-term) or rely on a fact that this reader has not met. This chapter gives the rules for linking each term to its definition, and for stating each fact that a sentence relies on. The [Defining terms clearly](../chapters/defining-terms.llms.md) chapter gives the rules for writing the definitions.

# 1 Links

These rules say which words to link, where to put the link, and what to write beside it.

## 1.1 Define and link every technical term at its first use in each div

Inside a definition, theorem, example or other div, link a technical term to its formal definition the first time it appears in that div. Outside divs, link it the first time it appears in each prose passage. A link in an earlier div does not carry over, because readers jump into the middle of a page. Link once per div or passage, not at every mention. If the term has no formal definition yet, write the definition in its own definition div, then link to it. Never define a term inline inside another div, because an inline definition cannot be linked to from anywhere else. In a series of related documents, such as course notes, first look for a definition in an earlier document and link to it if one exists. Otherwise write the definition in the earliest document that needs the term. A passage is the prose outside divs between one heading and the next, and each div counts separately from the passage around it and from every other div. For example, if a div defines noise as the outcome minus the “true function”, link the term as `[true function](#def-true-function)`, and first add a definition div with that ID if the document lacks one. A counterexample: the definition of noise links “mean”. The example block after it also uses “mean”, but without a link, wrongly assuming the earlier link carries over. The example block should link “mean” at its own first use.

## 1.2 Link the longest defined phrase

When a longer phrase has its own definition, link the whole phrase to that definition, not a shorter term inside it. For example, link `[logistic regression](#def-logistic-regression)`, not “logistic `[regression](#def-regression)`”. The shorter term names a different concept, so linking it sends the reader to the wrong definition. Link the shorter term only where it stands alone. The same holds when the definition is on another page or site: write `[likelihood ratio test](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lrt-stat)`, not “`[likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik)` ratio test”, which sends the reader to the definition of likelihood, a different concept. If no definition titled with the whole phrase exists, link the phrase to the closest definition that covers it, here the likelihood ratio statistic, and the check then learns the phrase. The `check-term-links` check in [gha](https://github.com/Morrison-Lab/gha/pull/1220) flags a partial link.

## 1.3 Link a flagged term; never delete it

When a check reports a technical [term](../chapters/defining-terms.llms.md#def-term) as unlinked, link the term to its definition, and write the definition first if none exists. Never delete the term, or replace it with a vaguer word, to quiet the check (Ezra, 2026-11-20). For example, write “a `[finite set](#def-finite-set)`”, not “a set” because the check flagged “finite set”. The sentence needs the term, so deleting it passes the check and makes the sentence less precise.

## 1.4 Link the term where the sentence uses it, not in a parenthetical list

Make the name a link inside the sentence that needs it. Do not name the concepts in the sentence and then list their definitions in a parenthetical after it. For example, write `the expected squared prediction error is the sum of the squared [bias](#def-bias), the [variance](#def-variance), and the [residual variance](#def-residual-variance)`, not `the expected squared prediction error is the sum of the squared bias, the variance, and the residual variance (definitions: [bias](#def-bias), [variance](#def-variance), [residual variance](#def-residual-variance))`. The same holds for a source: link the term’s words to the source’s page instead of adding a numbered citation after them, as the [Link the words, not a trailing citation](../chapters/citations-evidence.llms.md#link-the-words) section describes. The parenthetical makes the reader read each term twice, and it separates the link from the place where the term does its work. If a term sits inside math, where a link cannot go, name the term in words in the sentence and link those words. The same holds for a single term: write `[gradient descent](gradient-descent.qmd)`, not `gradient descent ([Gradient Descent](gradient-descent.qmd))`. The `check-quarto-prose` check in [gha](https://github.com/Morrison-Lab/gha/pull/1271) flags a parenthetical that opens with `(definition:` or `(definitions:`, and the `check-avoided-words` check flags a parenthetical that holds only a link ([gha#2034](https://github.com/Morrison-Lab/gha/issues/2034)).

## 1.5 Name the content type when you refer to a title

When text refers to a section, subsection, chapter, page, book, article, or video by its title, name the type of content beside the title, and link only the title. The type tells the reader what they will land on, and a bare title reads as a term or a name, not as a place to go. In the PDF, where a link is plain text, the type word still says what the title names.

> ❌ For the trade-offs, see `[Practical considerations](#practical-considerations)`.
>
> ✅ For the trade-offs, see the `[Practical considerations](#practical-considerations)` section.

The same holds off-site: write “the book *Title*” or “the article [Title](https://example.org)”, not the title alone. A `@sec-` crossref renders its own “Section n” label. It needs no type word. The `check-title-references` check in gha ([gha#2048](https://github.com/Morrison-Lab/gha/pull/2048)) flags a link whose text is the title of the heading or page it targets, written in the title’s case, with no type word beside it. It cannot see a book, article, or video. Their titles live off-site, so check those by hand.

# 2 Making assumptions explicit

These rules cover wording that can carry a claim the text never states, such as “the”, “it”, “so”, and “therefore”.

## 2.1 Turn a presupposition into an explicit entailment

A sentence can carry a fact as an [entailment](#def-entailment) or as a [presupposition](#def-presupposition).

> **NOTE:**
>
> **Definition 1 (Entailment)**  
>
> An **entailment** of a sentence is a [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) that must be true if the sentence is true, and need not be true if the sentence is false ([Wiktionary contributors 2026a](#ref-wiktionary_entailment)).

> **NOTE:**
>
> **Example 1 (A test error that entails a bound)**  
>
> The sentence “the model’s test error is 0.12” has the [entailment](#def-entailment) “the model’s test error is below 0.2”. Its negation, “the model’s test error is not 0.12”, leaves open a test error of 0.3, so the bound need not hold when the sentence is false.

> **NOTE:**
>
> **Definition 2 (Presupposition)**  
>
> A **presupposition** of a sentence is a [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) that must be true whether the sentence is true or false ([Wiktionary contributors 2026b](#ref-wiktionary_presupposition)).

> **NOTE:**
>
> **Example 2 (A test error that presupposes a test set)**  
>
> The sentence “the model’s test error is 0.12” has the [presupposition](#def-presupposition) “the model was evaluated on a test set”. Its negation, “the model’s test error is not 0.12”, still speaks of the model’s test error, so it takes the test set for granted too. The bound “the model’s test error is below 0.2” from [Example 1](#exm-entailment) is not a presupposition, because the negation does not imply it. The test set is not an [entailment](#def-entailment) of the sentence, because it does not depend on whether the sentence is true.

To tell the two apart, negate the sentence: an [entailment](#def-entailment) does not survive the negation, but a [presupposition](#def-presupposition) does. A reader can miss a presupposition, and cannot check or dispute a claim that the text never makes. Wherever you can, state the presupposed fact as a claim of its own, before the sentence that relies on it, so that the text asserts it as an entailment, as the [Stating assumptions before using them](../chapters/derivations.llms.md#stating-assumptions-before-using-them) section describes.

> **NOTE:**
>
> **Example 3 (Asserting a categorical outcome)**  
>
> > ❌ Let $\Outvar \in \{0, 1\}$ be the individual’s true class of the outcome.
> >
> > ✅ Assume the outcome is binary, with its two classes labeled 0 and 1. Let $\Outvar \in \{0, 1\}$ be the individual’s true class.
>
> The phrase “the individual’s true class of the outcome” has the [presupposition](#def-presupposition) that the outcome is categorical, because only a categorical outcome has classes. The negation, “$\Outvar$ is not the individual’s true class of the outcome”, still takes the classes for granted. The ✅ version asserts the assumption, and a reader can see from it that the definition does not cover a numeric outcome.

> **NOTE:**
>
> **Example 4 (Asserting that functional programming is a style)**  
>
> [“Previewing functional programming”](https://morrison-lab.github.io/ifp/chapters/functional-programming.html#what-functional-programming-is), a section of the ifp notes, had this opening sentence as of 2026-12-24, shown with its rewrite:
>
> > ❌ This section previews the whole style.
> >
> > ✅ Functional programming is a style of programming, one of several ways to write a program.
>
> The heading tells the reader what “the whole style” refers to, and a reader can accept the phrase without noticing what it takes for granted. The phrase has the [presupposition](#def-presupposition) that functional programming is a style, which nothing before it says. The negation, “This section does not preview the whole style”, still takes that for granted. The ✅ version makes the classification the claim of the sentence, and the phrase “what the style does well”, later in the same section, can then rely on it. The ✅ version also drops “This section previews”, because a sentence should be [about the subject, not about the text](../chapters/conciseness.llms.md#write-about-the-subject-not-about-the-text).

## 2.2 Do not presuppose what the reader has not encountered

A definite noun phrase, one that starts with “the”, [presupposes](#def-presupposition) that the reader already knows what it refers to. “Fit a line to the synthetic data” is unjustified if no earlier sentence has said what the data are, or where the data came from. Check each “the …” phrase for a referent the reader has already seen. If there is none, introduce the referent first, or write “a” or “some” in place of “the”. Then link each definite noun phrase to what it refers to, with a cross-reference such as `[the synthetic data](#exm-synthetic-data)`, so that a reader who has forgotten or skipped the referent can find it. Skip the link when the referent is introduced in the same div, or in the same prose passage, as the phrase. Inside a div, the antecedent has to be in that div: an earlier div does not count, because readers jump into the middle of a page. For example, an exercise that says “Explain the labels” with no labels named in it has no antecedent, even if an earlier exercise names some. Name the labels in the exercise, or link them to where they are introduced. A personal pronoun (“it”, “its”, “they”, “them”, or “their”) follows the same rule, and a link cannot repair it, so name the referent in the div. For example, a solution that opens “It fails.” or that says “the relationship between them” sends the reader back through earlier divs. Write “The step fails.” or “the relationship between the email and its label” instead. The `check-definite-antecedents` check in [gha](https://github.com/Morrison-Lab/gha/pull/1956) flags a div that opens with one of these pronouns.

## 2.3 Introduce an object with “a” before you call it “the”

A particular object needs an introduction (Ezra, 2026-12-30). Introduce it, in the first sentence that mentions it, with “a” or “an”. Later sentences can then call it “the …”. Follow this order even when the rest of the first sentence says exactly which object it is. Give the object its symbol in the first sentence too, usually with [“let”](../chapters/derivations.llms.md#introducing-a-symbol-in-its-own-sentence).

A link to a definition does not introduce an object. The definition says what the word means in general, but it does not say which object this passage is about.

> **NOTE:**
>
> **Example 5 (Introducing a classifier)**  
>
> The first mention of a [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) in a passage could be written in two ways.
>
> > ❌ The classifier $\classrule$ predicts “high” mileage for each car that weighs less than 2800 pounds. The classifier uses no other information about the car.
> >
> > ✅ Let $\classrule$ be a classifier that predicts “high” mileage for each car that weighs less than 2800 pounds. The classifier uses no other information about the car.
>
> The ❌ version starts with “The classifier”, so the reader looks back for a classifier that no sentence has introduced. The ✅ version introduces the classifier first, and its second sentence can then say “the classifier”.

## 2.4 Say which estimate, probability, or model you mean

A generic noun, such as “estimate”, “probability”, or “model”, names a kind of object. The noun does not say which object of that kind the sentence is about. Use the object’s full name the first time that a div or a passage mentions the object, as in “the [estimated balanced accuracy](https://morrison-lab.github.io/lds/chapters/metrics.html#def-balanced-accuracy)”.

After that first mention, the number of objects of the same kind in the div or the passage decides the name:

- **Only one:** the generic noun is enough. “The estimate” can then stand for the estimated balanced accuracy.
- **Two or more:** use the full name every time. If an object has a symbol but no name of its own, put the symbol after the noun, as in “the [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) $\classrule$”.

A link does not replace the name. The word “estimate” can link to the right definition, but a reader should not have to follow a link to learn what a sentence is about, and a reader of a printed copy cannot follow the link. When a link leads to one object’s definition, make the object’s full name the text of the link. A link from the generic noun to the definition of the kind, as in “an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of the [balanced accuracy](https://morrison-lab.github.io/lds/chapters/metrics.html#def-balanced-accuracy)”, is fine, because that link explains the word “estimate” and does not stand in for a name.

A generic noun that stands for the only object of its kind is an exception to the rule that you [do not clip a term](../chapters/inclusive-writing.llms.md#do-not-clip-a-term). Some nouns have a stricter rule: [never write “the error” alone](../chapters/statistical-terms.llms.md#say-which-error).

> **NOTE:**
>
> **Example 6 (Several estimates in one passage)**  
>
> Suppose that a passage explains how to estimate the [balanced accuracy](https://morrison-lab.github.io/lds/chapters/metrics.html#def-balanced-accuracy) of a [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule): the average, over the [classes](https://morrison-lab.github.io/sds/classification.html#def-class), of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the classifier classifies a new example of that class correctly.
>
> > ❌ For each class, the [sample proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of that class’s test examples that the classifier classifies correctly is an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of the probability that the classifier classifies a new example of that class correctly. The [estimate](https://morrison-lab.github.io/lds/chapters/metrics.html#def-balanced-accuracy) is the average of these sample proportions.
> >
> > ✅ For each class, the [sample proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of that class’s test examples that the classifier classifies correctly is an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of the probability that the classifier classifies a new example of that class correctly. The [estimated balanced accuracy](https://morrison-lab.github.io/lds/chapters/metrics.html#def-balanced-accuracy) is the average of these sample proportions.
>
> The passage discusses several estimates: for each class, one of the probability that the classifier classifies a new example of that class correctly, and one of the balanced accuracy. In the ❌ version, the first sentence calls one class’s sample proportion an estimate. A reader can take “the estimate” in the second sentence to mean that sample proportion, which is only one of the values that the sentence averages. The link on the second “estimate” leads to the definition of balanced accuracy, but only a reader who follows the link learns which estimate is the average. The ✅ version says so in the text.

> **NOTE:**
>
> **Example 7 (One estimate in a passage)**  
>
> > ✅ We trained a [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) to detect heart disease. The classifier’s [estimated balanced accuracy](https://morrison-lab.github.io/lds/chapters/metrics.html#def-balanced-accuracy) is 0.63. The [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) comes from 90 test examples.
>
> The passage gives the full name first and mentions no other estimate, so “the estimate” can mean only the estimated balanced accuracy.

## 2.5 Write “the” in mathematics only for an object shown to be unique

In a mathematical statement, “the” also claims that exactly one such object exists, as a [definite description](https://en.wikipedia.org/wiki/Definite_description) does in logic. Write “a minimizer of the loss function $\loss$” until the text has shown that $\loss$ has exactly one minimizer, and “the minimizer of $\loss$” only after the proof of uniqueness. A loss function with two minimizers has no “the minimizer”, so a sentence about “the minimizer” claims a fact that is false for that loss.

## 2.6 Use a deductive connective only before an entailment

Write “so”, “thus”, “therefore”, “hence”, or “it follows that” before a claim only when the claim is an [entailment](#def-entailment) of the claims before it. A deductive connective tells the reader that the new claim must be true whenever the earlier claims are. When the new claim adds a choice, a convention, or a further assumption, state it as a claim of its own, joined by “and”, “with”, or a new sentence.

> **NOTE:**
>
> **Example 8 (Coding a binary outcome)**  
>
> > ❌ Suppose the outcome is a binary variable, so its two classes are 0 and 1.
> >
> > ✅ Suppose the outcome is a binary variable, with its two classes coded as 0 and 1.
>
> A binary variable has two classes, but being binary does not fix the numbers that name them: a coding of $-1$ and $1$, or of “no” and “yes”, fits a binary variable too. The 0/1 coding is a choice and not an [entailment](#def-entailment) of “binary”. The ✅ version states the coding as a second assumption, joined by “with”.

Back to top

## References

Wiktionary contributors. 2026a. *Entailment — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/entailment>.

Wiktionary contributors. 2026b. *Presupposition — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/presupposition>.
