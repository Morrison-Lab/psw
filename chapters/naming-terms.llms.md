# Naming terms

Code

Published

Last modified: 2026-12-31 10:36:28 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

One concept can have several names, but it needs only one definition. This chapter gives the rules for the names, including names that mislead, and for keeping the definition in one place. The [Defining terms clearly](../chapters/defining-terms.llms.md) chapter gives the rules for writing the definition. As in that chapter, each definition is in its own `#def-` div, which has a title (see the [Using theorem environments in Quarto](../chapters/defining-terms.llms.md#using-theorem-environments-in-quarto) section).

# 1 Names of a concept

These rules cover which names a definition gives, and what it says about them.

## 1.1 Name the synonyms

When a field uses several words for one concept, such as *learning*, *training*, and *fitting* a model, every word that names the concept is an alternative name, and each is treated exactly as the primary name: put all of them in the div title as a comma-separated list, with the primary name first, as in “Postulate, axiom”, and bold each where it first appears in the definition. Do not use parentheses or a phrase such as “also called” in the title. This covers the names other sources use, such as a textbook’s, which belong in the title and in bold too, as in “Risk, expected loss, population risk, true risk, generalization error, expected prediction error”. Say which one the document uses. Name near-synonyms in the definition block or in a callout beside it, and state how they differ. A reader who encounters the other words in another source can then connect them to the concept already learned (see the [Minimize unnecessary jargon](../chapters/word-choice.llms.md#minimize-unnecessary-jargon) section).

## 1.2 Cite the Wiktionary or Wikipedia entry for a defined name

In a `#def-` div, cite the entry for the [term](../chapters/defining-terms.llms.md#def-term) being defined in [Wiktionary](https://en.wiktionary.org/), where an entry exists (Ezra, 2026-11-06). Cite it as an ordinary bibliography citation, `[@key]`, at the end of the sentence that defines the term, as the [Place a citation right after the claim it supports](../chapters/citations-evidence.llms.md#place-citation-after-claim) section asks. Do not hyperlink the bolded name to the entry (Ezra, 2026-12-16). For example, a definition of a [population](../chapters/defining-terms.llms.md#def-population) reads `The **population** of a study is ... [@wiktionary_population].` Give each entry a `@misc` item in `references.bib`, keyed `wiktionary_<entry>` with author `{Wiktionary contributors}`, in the form the [Cite Wikipedia, beside the primary source](../chapters/citations-evidence.llms.md#cite-wikipedia-beside-the-primary-source) section gives for a Wikipedia article. Cite only entries for the defined name itself, not for the words around it, such as “of a study”, and check that each entry exists before citing it. When the defined name is a phrase, look up the whole phrase (Ezra, 2026-12-27). Use the Wiktionary entry when there is one, and otherwise the article in [Wikipedia](https://en.wikipedia.org/). When neither site has an entry for the whole phrase, cite none. Do not cite entries for the words in it, since each one sends the reader to look up a word instead of reading what the phrase means here.

- **A phrase with a Wiktionary entry of its own:** a definition of an equivalence relation reads `An **equivalence relation** on a set is a relation that is reflexive, symmetric, and transitive [@wiktionary_equivalence_relation].` The whole phrase has an entry, so it gets one citation.
- **A phrase with only a Wikipedia article:** a definition of a direct proof reads `A **direct proof** of a statement is ... [@wikipedia_direct_proof].` Wiktionary has no entry for “direct proof” (as of 2026-12-09), and Wikipedia has an article, so the whole phrase cites the article.
- **A phrase with no entry of its own:** a definition of a training-size gap, a name made up for this example, reads `The **training-size gap** is ...`, with no entry citation. Wiktionary has entries for “training” and “gap”, but neither site has one for the phrase (as of 2026-12-27).

An alternative name in the div title that has an entry gets its own citation in the sentence where it first appears in bold. The reader can then look up the ordinary meaning of the word beside the technical one.

## 1.3 Tell synonyms from hyponyms

A *synonym* names the same concept as the primary term, so it belongs in the div title. A *hyponym* names a special case of another term, such as “linear regression” for “regression model”, so it is a different concept. Give each hyponym its own `#def-` div, and never put it in the title of the general term or introduce it with “also called” (Ezra, 2026-10-23). When unsure, check both directions. Is every instance of the new term an instance of the old term? Is every instance of the old term an instance of the new term? If only the first holds, the new term is a hyponym.

## 1.4 Tell synonyms from equivalent concepts

Only true synonyms share a div title as aliases: names for one concept, which has one definition. Two concepts that happen to be equivalent are different concepts, however often they coincide. Give each its own definition, an example after each, and a theorem showing that they agree (see the [Put only the defining equation in a definition](../chapters/defining-terms.llms.md#put-only-the-defining-equation-in-a-definition) section). A test: if each name has its own natural definition, they are two concepts. For example, a loss [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) defined as the negative log of the predicted probability of the observed class and a loss function defined as the [cross-entropy](https://morrison-lab.github.io/pds/cross-entropy.html#def-cross-entropy) between two distributions each have a natural definition, so give each its own div and state that they agree as a theorem, instead of titling one div with both names.

## 1.5 Keep an entrenched misnomer, and clarify it once

Some names the literature has fixed are technically wrong, such as “linear regression” for a model with an [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term), whose mean is an [affine](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#def-affine-map) [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the predictors, not a [linear](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-linear-map) one (Ezra, 2026-10-28). Wherever the wording is yours, use the precise word: write “affine in the predictors” for a function with an intercept term, and “linear” only when the intercept term is zero. Keep a name the reader will meet in other sources, such as linear regression, linear decay, or [linear approximation](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-linear-approximation), because renaming it cuts the reader off from that literature. Clarify it once, in parentheses, at its first use on a page, as in “linear (strictly, affine) decay”, and use the established name unqualified from there on. Where the term is defined, explain the misnomer there: in the definition div itself, or in a remark div immediately after the definition (after its example, when a rule puts the example right after the definition). Say what the term actually means and why the name suggests something else. A parenthetical at a later first use on another page can then point back to that explanation.

> ❌ An *orthogonal matrix* has orthonormal columns, with no word on the name.
>
> ✅ An *orthogonal matrix* has orthonormal columns. The name is a misnomer: “orthonormal matrix” would describe the columns, but “orthogonal” describes the map, which preserves lengths and angles.

No pattern check can tell a misleading name from an accurate one, so a reviewer enforces this rule (see the [Name a quantity for what it is](../chapters/statistical-terms.llms.md#name-a-quantity-for-what-it-is) section).

# 2 One definition for each concept

These rules cover a concept that another page or site already defines.

## 2.1 Link an earlier site’s definition instead of defining a concept again

Our lab’s notes sites form a prerequisite sequence, so before you define a [term](../chapters/defining-terms.llms.md#def-term) or state a result, search for it on the same site and on each site earlier in the sequence. When one defines it, link that definition, and define the term locally only to name a difference. A page named after the concept is the exception: it also [shows the definition](#define-the-concept-in-the-title). Two definitions of one term on two sites drift apart in notation and scope, and a reader who meets both cannot tell which one the notes mean. Search by meaning as well as by name: the same concept under another name, such as “training set” and “training data”, is a duplicate too. A reviewer of a new definition or result asks the same question, and flags a duplicate even when its name differs. The [`check-duplicate-definitions`](https://github.com/Morrison-Lab/gha/tree/main/check-duplicate-definitions) check fails a pull request that adds a definition or result whose id or name the same site or an earlier one already holds. It compares names only, so a duplicate under another name is the reviewer’s to catch. The [`check-math-definitions`](https://github.com/Morrison-Lab/gha/tree/main/check-math-definitions) check flags colliding definitions across sibling repositories.

> ❌ A *function* assigns one output to each input. The mean of a regression model is a function of the predictors.
>
> ✅ The mean of a regression model is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the predictors.

## 2.2 Put a definition restated in local notation in a recall div

Sometimes a page needs another page’s definition in front of the reader, written in the page’s own notation. Put that restatement in a `.recall` div, titled “Recall:” and the term, and link the original `#def-` div from inside it (Ezra, 2026-12-14). A recall div is not numbered and adds no `#def-` id, so the original stays the one definition of the term, and the link tells the reader where it lives. Without the link, a restatement reads as a second definition, which drifts from the original as either changes. The [`check-recall-links`](https://github.com/Morrison-Lab/gha/tree/main/check-recall-links) check fails a pull request that adds or edits a recall div with no link to a `#def-` id.

> **NOTE:**
>
> In this page’s notation, a [hyperplane](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#def-hyperplane) is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) ${{\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} : \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + \beta_{0} = 0\right\}\mathclose{}}}$, with a nonzero [normal vector](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#def-normal-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$.

## 2.3 Show a concept’s definition on the page named after it

A page whose title names a concept shows that concept’s definition in a div, even when an earlier site defines it. A reader who opens a page titled “Noise” expects to learn what [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) is. A title names a concept when the whole title is a [term](../chapters/defining-terms.llms.md#def-term), whether or not any page defines it yet. A title such as “Variance and covariance” joins two such terms, so the page shows both definitions. A title such as “Choosing a model” uses a term but names a task, so a link to the term’s definition is enough.

Put the definition before the first definition, [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), or passage that relies on it. The kind of div depends on which page owns the concept. The owner is the [earliest page whose readers need it](../chapters/teaching.llms.md#put-each-topic-where-its-readers-first-need-it):

- **This page owns the concept:** put the concept’s one `#def-` div here. If the div is on another page, move it, and link to its new place from each page that uses the term.
- **Another page owns the concept:** restate the definition here in a [recall div](#restate-a-definition-in-a-recall-div), which links to the original. Restate it even when the two pages use the same notation.

Read the page’s title before you replace a definition with a link. When you edit a definition or a result on any page, list the terms that the edited line is built from. The page should show the definition of each one, or link to the page that shows it. A reviewer checks the title and the edited line’s terms in the same way.

The lds site has a page titled “Noise”. An edit replaced its definition of noise with a link to sds, and the page went on to define the residual variance as the variance of the noise.

> ❌ An outcome $Y$ deviates from its [true mean function](https://morrison-lab.github.io/lds/chapters/first-model.html#def-true-mean-function) value ${\mu\mathopen{}\left(x\right)\mathclose{}}$ by its [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) $\varepsilon$.

The sentence says how the outcome and its noise are related, but a reader cannot tell whether it defines the noise or states a fact about it. If sds owns the concept, the lds page opens with a recall div:

✅

> **NOTE:**
>
> The [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) $\varepsilon$ of an outcome $Y$ at an input $x$ is the [deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-deviation-pop-mean) of $Y$ from the [true mean function](https://morrison-lab.github.io/lds/chapters/first-model.html#def-true-mean-function) value ${\mu\mathopen{}\left(x\right)\mathclose{}}$: $\varepsilon\stackrel{\text{def}}{=}Y- {\mu\mathopen{}\left(x\right)\mathclose{}}$.

Back to top
