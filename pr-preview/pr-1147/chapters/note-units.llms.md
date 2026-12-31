# Dividing notes into units

Code

Published

Last modified: 2026-12-30 21:32:18 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Lecture notes are built from blocks, such as definitions, theorems, proofs, examples, exercises, and remarks. This chapter gives the rules for choosing the type of each block and for writing each unit of the notes, from one [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) to a whole block. The [Writing for teaching](../chapters/teaching.llms.md) chapter gives other rules for teaching materials.

# 1 Choosing the type of each block

These rules cover which blocks go in a div or callout, and which type each one takes.

## 1.1 Choose a remark or a callout by what the block is about

A remark and a callout look alike, so choose between them by what the block says. A reader should be able to tell from the box alone whether a block belongs to the mathematical development or speaks to the reader about something else.

- A remark (`#rem-`) holds commentary on the definition, result, or example just before it, such as the history of a name, a limit on the scope of a [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition), or the motivation for it. Two kinds of text stay in the definition div instead:
  - a synonym of the [term](../chapters/defining-terms.llms.md#def-term) that the div defines, as the [Name the synonyms](../chapters/naming-terms.llms.md#name-the-synonyms) section says
  - another way to write the symbol that the div defines, as the [State the notation and its alternatives](#state-the-notation-and-its-alternatives) section says
- A callout (`.callout-*`) holds guidance to the reader that is not part of the mathematical development:
  - `.callout-warning` holds a common mistake the reader might make.
  - `.callout-tip` holds study or software advice, such as an R idiom.
  - `.callout-note` holds course logistics or a note about the document itself.

A limit on what a result says is a remark, because it is about the math. A mistake that readers often make when they apply the result is a callout, because it speaks to the reader.

> **NOTE:**
>
> **Example 1 (Moving a software tip out of a remark)**  
>
> > ❌ After the definition of the [logistic function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-logistic-function), a remark says: “R’s `plogis()` computes this function.”
> >
> > ✅ That sentence goes in a `.callout-tip` after the definition. A remark after the definition gives the motivation: “We define this function so that we can model a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) with it.”
>
> The ✅ version keeps the remark about the definition itself and puts the advice on using R where a reader looks for advice.

## 1.2 Choose unboxed prose or a div

What a block is about also decides whether the block gets a box at all. Put every block that has a type in a div or callout of that type, and leave unboxed only the narrative that opens, motivates, or places the blocks, plus the text that joins them, which goes in a `::: notes` div that shows no frame (Ezra, 2026-10-02: “the div structure helps with reading”). The frame of a div tells the reader what kind of block they are about to read, so a reader skimming for a definition or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) finds it by its frame. A frame around every paragraph tells the reader nothing.

Give a block a div or a callout when it is one of these:

- **A definition**: a `#def-` div, one [term](../chapters/defining-terms.llms.md#def-term) per div.
- **A result**: a `#thm-`, `#lem-`, `#cor-`, `#prp-`, or `#cnj-` div. A claim that a later passage relies on is a result, even when the text states it in passing.
- **A proof**: a `proof` div right after the result it proves.
- **An example**: an `#exm-` div after the definition or result it illustrates.
- **An exercise and its solution**: an `#exr-` div followed by a `#sol-` div.
- **Commentary on one block**: a `#rem-` div after that block, or a callout when the commentary speaks to the reader rather than about the math, as the [Choose a remark or a callout by what the block is about](#choose-a-remark-or-a-callout-by-what-the-block-is-about) section explains.
- **A definition from another page, restated in the notation of the page that uses it**: a `.recall` div, as the [recall div](../chapters/naming-terms.llms.md#restate-a-definition-in-a-recall-div) rule describes.
- **A figure or a table**: a `#fig-` or `#tbl-` div.
- **A recurring kind of block that no type above fits**, such as a notation box or a description of a dataset’s variables: a custom div class or callout type made for it, not plain prose.

Leave a block as unboxed prose when it does one of these:

- **Opens a page or a section**: it says what the section covers and why the reader needs it.
- **Motivates a group of blocks**: it gives the reason for studying a topic as a whole, not the reason for one definition or result.
- **Places the material in the course**: it says how a subject relates to neighboring subjects, or what the course covers and leaves out.

Put text that joins two blocks in a `::: notes` div, just before the block that it leads into and after any slide break (Ezra, 2026-12-28). Such text says how the next block follows from the last one. The web page and the PDF show the div as plain text, so it stays unboxed. Slides show it only in speaker view, so the speaker has the transition to say aloud.

To decide a borderline sentence, ask what it is about.

- **About one block**: a sentence that gives one block’s motivation or a caveat about it is commentary on that block, so it goes in a remark or a callout after the block. A synonym and an alternative symbol are the exceptions: each stays in the definition div of the concept it stands for.
- **About the passage**: a sentence that opens a section, or says how the next block depends on the last one, is narrative, so it stays unboxed. A sentence that leads into the next block from before it counts as narrative. Put a joining sentence in a `::: notes` div, which shows on the page without a frame.
- **A claim the notes rely on**: a sentence that defines a term or states a fact that a later block uses goes in a definition or result div, wherever it sits. A bolded keyword in prose usually marks such a definition (see the [Give each defined term its own div](#give-each-defined-term-its-own-div) section later in this chapter).

Give each box one type. A paragraph that states a definition and then warns about a common mistake becomes a `#def-` div followed by a `.callout-warning`. Two checks catch parts of this rule: `check-def-commentary` flags commentary inside a definition div, and `check-results-in-remarks` flags a result inside a remark. No check can tell a sentence that joins blocks from a sentence about one block, so the writer and the reviewer make that call.

> **NOTE:**
>
> **Example 2 (Leaving a course overview unboxed)**  
>
> A course page on machine learning opens with an overview that compares the field with statistics.
>
> > ❌
> >
> > ``` markdown
> > ::: {#rem-ml-and-statistics}
> > Machine learning and statistics both fit models to data.
> > This course emphasizes prediction rather than inference about parameters.
> > :::
> > ```
> >
> > ✅
> >
> > ``` markdown
> > Machine learning and statistics both fit models to data.
> > This course emphasizes prediction rather than inference about parameters.
> > ```
>
> The paragraph compares the field with statistics and says what the course emphasizes. It comments on no single block, so it is narrative and stays unboxed. If it introduced a [term](../chapters/defining-terms.llms.md#def-term) in bold, such as **supervised learning**, that term would move to its own `#def-` div after the paragraph.

> **NOTE:**
>
> **Example 3 (Moving a definition out of an opening paragraph)**  
>
> > ❌
> >
> > ``` markdown
> > We now check how well a fitted line describes the data.
> > The **residual** of an observation is its outcome minus its fitted value.
> > ```
> >
> > ✅
> >
> > ``` markdown
> > We now check how well a fitted line describes the data.
> >
> > ::: {#def-residual}
> > # Residual
> > The **residual** of an observation is its outcome minus its fitted value.
> > :::
> > ```
>
> The first sentence opens the section, so it stays unboxed. The second sentence defines a [term](../chapters/defining-terms.llms.md#def-term) that later blocks use, so it moves to a `#def-` div. The excerpt shows only the choice of box: in full notes, an exercise comes before the definition and an example follows it, as the rule to [ask before defining](../chapters/exercises.llms.md#ask-before-defining) requires, and as the [Show each idea applied and in a figure](../chapters/teaching-illustrations.llms.md#show-each-idea-applied-and-in-a-figure) section requires.

> **NOTE:**
>
> **Example 4 (Taking a transition out of a remark)**  
>
> > ❌
> >
> > ``` markdown
> > ::: {#rem-loss-to-risk}
> > A loss scores one prediction.
> > To compare models, we need a score for a whole model.
> > :::
> > ```
> >
> > ✅
> >
> > ``` markdown
> > ::: notes
> > A loss scores one prediction.
> > To compare models, we need a score for a whole model.
> > :::
> > ```
>
> The two sentences sit between the definition of a loss function and the definition of risk, and say why the second definition is needed after the first. They comment on neither definition alone, so a remark frame tells the reader to expect commentary that is not there. The `::: notes` div has no frame on the web page.

## 1.3 Move each comment out of a definition, result, or example

The div of a definition, a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), or an example holds only that item. A comment inside the div causes two problems. The reader cannot tell the comment from the item itself. Also, no other page can link to the comment. So move each comment out, whether it is a callout nested in the div or a plain sentence between two equations (Ezra, 2026-12-25).

Moving a comment does not settle what kind of block it is. A sentence beside a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) can state another theorem. Choose the new block from what the sentence says:

- **A new claim about the math**: a result div, with a proof. One sign of a claim is a condition and what follows from it, as in “if …, then …”. Another is a statement with its reasons, as in “the formula holds because …”.
- **The meaning of another [term](../chapters/defining-terms.llms.md#def-term)**: a definition div of its own, before the first block that uses the term.
- **One concrete case**: an example.
- **A common mistake, or advice on software**: a callout.
- **Something about the item that adds no claim about the math**, such as a limit on its scope: a remark.

The [Choose a remark or a callout by what the block is about](#choose-a-remark-or-a-callout-by-what-the-block-is-about) section says more about the last two.

Put any other new block after the item, and after its proof if it has one. A remark on a definition also comes after the definition’s examples, as the [Order: general definition, then examples](../chapters/defining-terms.llms.md#order-general-definition-then-examples) section says. A sentence that only leads into the item stays as unboxed prose before it.

Some text beside the main statement is part of the item, so it stays:

- the same statement in words and in symbols
- the symbols that the statement uses
- in a definition, the synonyms of the term, and a note that another section allows there, on [alternative notation](#state-the-notation-and-its-alternatives) or on [a misleading name](../chapters/naming-terms.llms.md#keep-an-entrenched-misnomer)
- the credit for the statement: a citation, or the collapsed “Source” callout
- in an example, the sentences that work through the case and explain it

> **NOTE:**
>
> **Example 5 (Moving two sentences out of a theorem)**  
>
> > ❌ One theorem div holds three sentences:
> >
> > 1.  “The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s with the same finite variance is that variance divided by the number of observations.”
> > 2.  “The theorem does not give the shape of the sample mean’s [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution).”
> > 3.  “Therefore, the variance of the sample mean approaches zero as the number of observations grows.”
> >
> > ✅ The theorem div holds only the first sentence. A remark after the theorem’s proof holds the second sentence. The third sentence becomes a corollary with its own proof. The corollary drops “Therefore” and repeats the hypotheses of the theorem.
>
> The second sentence limits what the theorem says and claims nothing new, so it goes in a remark. The third sentence makes a claim that the theorem does not state. In a remark, that claim would have no proof, and a later page could not cite it as a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result). The excerpt leaves out the theorem’s formula.

The `check-def-commentary` check fails a pull request that nests a new note, warning, caution, or important callout in one of these divs, other than the “Source” callout. It also flags some sentences in a definition that open like a comment, such as “Note that”. Apart from a few stock phrases, such as “moreover”, no check can tell that a plain sentence in a theorem is a comment, so the writer and the reviewer make that call.

## 1.4 Introduce each term in a definition and each rule in a result

A definition introduces a [term](../chapters/defining-terms.llms.md#def-term), and a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) states a general rule. Other pages link to the term or the rule through that block. A term or a rule that first appears in another block has no block of its own, so no page can link to it, and a reader who looks for the definition does not find one.

[Table 1](#tbl-terms-and-rules) says what each type of block may introduce (Ezra, 2026-12-28).

| Block | New [term](../chapters/defining-terms.llms.md#def-term) | New general rule |
|----|----|----|
| Definition | Yes | Only the condition that defines the term |
| [Result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) | No, except its own name, such as “the product rule” | Yes |
| Example or remark | No | No |
| Exercise or solution | No | Only the rule that the next definition or result states |

Table 1: What each type of block may introduce

An exercise can ask for a rule that the page has not stated yet, and its solution can work that rule out. A definition or result right after the solution then states the rule.

A result can also set up its symbols, as in “let a number be even”. A symbol that holds only inside one block is not a new term.

When a block other than a definition needs a term that has no definition, write the definition first, and link to it from the block. When an example or a remark needs a rule that no result states, write the result with its proof, and link to it in the same way.

> **NOTE:**
>
> **Example 6**  
>
> # 2 Moving a term out of a remark
>
> > ❌ A remark on reading [implication](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implication)s says: “An implication with a false [premise](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implication-premise) is sometimes called *vacuously true*.”
> >
> > ✅ A definition titled “Vacuously true implication” says: “An implication is **vacuously true** when its premise is false.” The remark links to that definition.
>
> The ❌ remark gives the only meaning of “vacuously true” on the page, so an exercise that uses the [term](../chapters/defining-terms.llms.md#def-term) has nothing to link to.

The `check-informal-definitions` check flags common wordings, such as “is called” before a term in italics. It cannot recognize every way to introduce a term or a rule, so the writer and the reviewer read each example, exercise, solution, and remark for one.

# 3 Writing each unit

These rules cover how much one unit holds, how the notes state their notation and its alternatives, which form of a definition comes first, when to reuse a written definition, theorem, or exercise, what makes a unit complete, and how to judge whether a block does its job.

## 3.1 Build every unit from smaller atomic units

Make every unit of analysis as concise and minimal as possible. The units are mathematical expressions and divs of every kind: definitions, theorems, lemmas, corollaries, examples, remarks and proofs. When a unit grows complicated, do not write the complexity into it. Abstract the complexity out into smaller, atomic definitions, results and expressions, each with its own name and identifier, and glue the pieces together with hyperlinks.

This is the compositional approach of [modular programming](https://en.wikipedia.org/wiki/Modular_programming): a program is built from small, single-purpose modules that call one another, and a maintainer changes one module without reading the rest. The notes work the same way. A theorem links to the definitions it uses, a proof links to the lemmas it uses, and an expression is written with the named pieces it is built from.

- A display holds one idea. Name each meaningful sub-expression, give it a macro, and build the display from the names (see [Making expressions concise](../chapters/notation.llms.md#making-expressions-concise)).

- A div holds one [term](../chapters/defining-terms.llms.md#def-term) or one result. Move a second term, a side property or a long argument into its own div, and link to it from the place that needs it (see [Give each defined term its own div](#give-each-defined-term-its-own-div)).

- A theorem-type div states the result and its hypotheses, and no reasoning. Words that justify the claim (“so”, “because”, “hence”, “therefore”, “since”) belong in the proof.

- Never put a result in a `#rem-` div. A remark holds commentary: motivation, history, a limit on the scope of a statement, how to read a result. When a remark states something that is true, such as an equation with its conditions, move the statement into a `#thm-`, `#lem-`, `#cor-`, or `#prp-` div with its proof, and leave the commentary in the remark, which links to the result (Ezra, 2026-11-07). An example pointer or a worked number is not a result: put it in an `#exm-` div.

- Look for a claim that a remark argues in words, with no equation. When a remark gives reasons for a claim (“because”, “so”, “it follows that”), the claim is a result and the reasons are its proof, so move them to a result div and a proof div (see [Example 10](#exm-argued-remark)). The check `check-results-in-remarks` looks for a displayed equation, or for a sentence that starts with “Let” and a later one that starts with “Then”, so it misses most claims of this kind, and the writer and the reviewer have to look for them.

- A remark makes one point. When a remark makes two points that a reader could need separately, split it into two remarks, each titled by its own idea, and link from one to the other when one builds on the other (Ezra, 2026-11-12).

- So does every other titled div. A title that joins two topics with a comma and “and” is the sign of two points, so give each point its own div, title, and identifier (see [Example 9](#exm-two-topic-title)). Keep one div in three cases:

  - The pair is the point, as in a contrast (“Even and odd integers”).
  - The “and” is part of a term (“If and only if”).
  - The “and” is inside a result’s statement or an exercise’s inputs (“The greatest common divisor of 252 and 198”).

  A definition div is never one of these cases, because it [holds one term](#give-each-defined-term-its-own-div). The [Give each heading one topic](../chapters/organizing-a-document.llms.md#and-in-headings) section has the matching rule for section headings.

- A proof states the lemmas it needs and links to them, instead of deriving them in the middle of the argument.

- Extract a lemma wherever feasible. When a proof, solution or example states a general fact that does not depend on its setting, such as $\E{Z^2} = \var{Z} + \sqf{\E{Z}}$ for any random variable $Z$, give the fact its own lemma div before its first use, and link to it from each place that uses it. Put the lemma on the prerequisite site that owns the topic ([mds](https://morrison-lab.github.io/mds/), [pds](https://morrison-lab.github.io/pds/) or [sds](https://morrison-lab.github.io/sds/)), not in the course page that needs it. Extract a lemma from a passage when you edit that passage anyway, and do not sweep existing content.

- A link replaces a repeated explanation. If a piece is already written, link to it instead of writing it a second time.

When a unit still looks long, ask what could be named and moved out.

> **NOTE:**
>
> **Example 7 (Splitting one long definition)**  
>
> > ❌ One div defines the ridge estimator, defines its penalty function, and proves that it shrinks the coefficients.
> >
> > ✅ Three divs: a definition of the penalty function, a definition of the ridge estimator that links to the penalty function, and a theorem on shrinkage that links to both.
>
> The ✅ version lets a later chapter link to the penalty function alone, and each piece fits on a slide.

> **NOTE:**
>
> **Example 8 (Splitting a remark that makes two points)**  
>
> > ❌ One remark says that the prediction error of a [fitted value](../chapters/functions-variables.llms.md#def-fitted-value) is the negative of its residual, and that the expected value of the squared prediction error for a new observation is the expected squared prediction error.
> >
> > ✅ Two remarks: one titled “Prediction errors and residuals” makes the first point, and one titled “Expected squared prediction error” makes the second.
>
> The ✅ version lets a page about the expected squared prediction error link to the second remark alone, without sending the reader through the comparison with residuals.

> **NOTE:**
>
> **Example 9 (Splitting a remark whose title joins two topics)**  
>
> [The notes on math for computer science](https://morrison-lab.github.io/mcs/) had two topics in one remark about the symbol $\equiv$.
>
> > ❌ One remark is titled “Two meanings of $\equiv$, and the mod operator”. Its first half tells [congruence](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-congruence) from logical equivalence, which share the symbol. Its second half tells congruence from the mod operator of a programming language.
> >
> > ✅ Two remarks are titled “Two meanings of $\equiv$” and “Congruence is not the mod operator”.
>
> The second ✅ title states its point, which the ❌ title only named as a topic. A page about programming can link to the second remark alone.

> **NOTE:**
>
> **Example 10 (Moving an argued claim out of a remark)**  
>
> [The probability notes](https://morrison-lab.github.io/pds/) had a remark titled “Mean zero holds by definition”. It claimed that requiring the noise to have mean zero does not change which distributions the data can have, and argued for the claim in several sentences. It displayed no equation, so the check said nothing, and four rounds of review passed it too.
>
> > ❌ One remark makes the claim and argues for it.
> >
> > ✅ A proposition writes the error of any prediction function as its gap from the conditional mean plus the noise, and a proof follows it. An example then works one case with numbers.
>
> A reader can check the ✅ version, and another page can cite it. A [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) also has to state its conditions: the review of the new proposition found that “mean zero” had to say “given every value of the input”. The probability notes now hold [that proposition](https://morrison-lab.github.io/pds/noise-models.html#prp-prediction-error-gap).

## 3.2 Give each defined term its own div

[Defining terms clearly](../chapters/defining-terms.llms.md#guidelines-for-defining-terms) covers what a good definition contains. For teaching materials, four further rules keep definitions findable.

- Replace a bolded keyword in running prose with a `#def-` div. A bolded keyword usually marks an inline definition.
- Define one term per `#def-` div. A term defined inside another term’s div, or two terms joined in one title (“Regression and classification”), has no identifier of its own, so nothing can link to it.
- Never nest one theorem-type div inside another. The rule covers `#def-`, `#thm-`, `#lem-`, `#cor-`, `#prp-`, `#cnj-`, `#exm-`, `#rem-`, `#exr-`, and `#sol-`. A special case, such as a linear evaluation [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), gets its own div after the general case, and the two link to each other.
- Keep only the definition, and the other names and symbols for the concept, in a `#def-` div. Put the properties of the defined object, such as the symmetry and idempotence of a matrix, in a separate `#thm-`, `#lem-` or `#prp-` div after it, with a proof where one is known. Each abstract div then gets its own example, as the [Show each idea applied and in a figure](../chapters/teaching-illustrations.llms.md#show-each-idea-applied-and-in-a-figure) section requires.

Every `#thm-`, `#lem-`, `#cor-`, and `#prp-` div links each defined [term](../chapters/defining-terms.llms.md#def-term) that it uses to that term’s definition (Ezra, 2026-11-09), with `@def-id` or a link to the `#def-id` anchor. A reader of the result can then reach the meaning of every term in it. A result with no defined term to link, such as an identity between numbers, says so in an `<!-- check-result-definition-links: allow: reason -->` comment. The `check-result-definition-links` check warns on a result div a pull request edits that links no definition.

Every alternative name for the same concept stays in the div of the term it names and is treated like the primary name: it appears in the div title and is bold where it first appears in the definition. Name synonyms and near-synonyms where the term is defined, and say which one the notes use. A student who encounters one name here and another in a textbook cannot tell whether the difference matters. For a near-synonym, name the seam: critical points include the stationary points and also the points where the derivative does not exist.

## 3.3 State the notation and its alternatives

When a symbol or convention has more than one common form, state the one the notes use and name the others a reader will encounter elsewhere. Put the alternatives in the definition div rather than in a separate remark or callout, so a reader who looks up either symbol finds both in one place. For example, some sources include 0 in the natural numbers and others exclude it, so denote the set as $\nonnegints$ or $\posints$ to make the choice explicit. When a convention has no definition div, name its alternatives where the notes first state it.

## 3.4 Lead with the simplest correct form of a definition

Define a quantity in the form that needs the fewest symbols, and state the textbook form as a theorem that follows. For example, define [variance](../chapters/defining-terms.llms.md#def-variance-expression-and-prose) as the mean squared deviation $\operatorname{E}\left[\operatorname{devn}(X)^2\right]$, where $\operatorname{devn}(X) = X - \operatorname{E}[X]$, and then prove that it equals $\operatorname{E}[X^2] - (\operatorname{E}[X])^2$.

Parsimony outranks convention when choosing a primary definition. The conventional form still appears in the notes, as a named result.

## 3.5 Reuse one written version of each result

When several courses or repositories have already written the same definition, theorem, or exercise, compare the versions on notation, decomposition, parsimony, and clarity. Use the best one, or merge them, and make it the single copy. Other places include or link to that copy instead of keeping a second wording that can drift.

## 3.6 Finish each unit completely

Complete each sentence, step, [term](../chapters/defining-terms.llms.md#def-term), result and exercise, and do not leave part of it implied, merged into a neighbor, or half done. A reader should never have to finish a unit for you. Several rules in this guide are cases of this one:

- **Sentence.** Write each sentence [in words or in math, not both](../chapters/mathematical-writing.llms.md#write-each-sentence-in-words-or-in-math-not-both), so a hybrid becomes one complete sentence of each kind.
- **Step.** Give each operation [its own line and justification](../chapters/derivations.llms.md#one-operation-per-step), and do not “cancel” several operations as one step.
- **Term.** [Give each defined term its own div](#give-each-defined-term-its-own-div), and keep equalities and equivalences out of the definition by stating them as results.
- **Result.** [Restate a result](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution) first derived in a solution as a theorem after the exercise, so the result stands alone.
- **Exercise.** [Split an exercise with several parts](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution), so each exercise asks for one thing.

When you catch yourself taking a shortcut, finish the unit instead. A shortcut saves the writer a few lines and costs every reader the work of rebuilding them.

## 3.7 Judge whether each block does its job

A block can be correct and still teach nothing. Ask two questions of each block that you write or review:

- **Could a reader who has the idea wrong read this block and not notice?** First write down the mistake that a reader is most likely to make. Then read the block as that reader would. Change the block until the wrong idea gives that reader a wrong answer or meets a sentence that rules it out.
- **Does the block fit the larger narrative of the page?** Read the text just before the block and just after it. The block should follow from the text before it, and the text after it should build on the block. The [Make each paragraph follow from the one before](../chapters/organizing-a-document.llms.md#make-each-paragraph-follow-from-the-one-before) section says how to check the order of a text.

When a block does not fit, find out why, because the reason decides the fix:

- **Nothing before it raises the question that it answers**: move it to just after the text that does, or add the missing question or definition before it.
- **It uses other data, [terms](../chapters/defining-terms.llms.md#def-term), or notation than its neighbors**: rewrite it on the case that they already use.
- **It does two jobs**: split it, and put each part where it belongs.
- **It repeats a neighbor**: merge the two.
- **It has the wrong type**: change the type, as when an example that asks the reader a question becomes an exercise.
- **It fits, but the page does not say how**: add a sentence or two before it in a `::: notes` div, as the [Choose unboxed prose or a div](#choose-unboxed-prose-or-a-div) section says.
- **Nothing on the page needs it**: move it to the page that needs it, or cut it.

Joining text cannot repair a block that is in the wrong place, so rule out the other reasons before you add it.

[Table 2](#tbl-block-tests) gives one more test for each type of block.

| Block | Test |
|----|----|
| Definition | A reader can decide whether any given case fits it. |
| Example | It is relevant to its context: it works through one concrete case of the definition or [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) that the passage teaches, and it names that definition or result. |
| Exercise | It sets one task and needs only earlier material. |
| Solution | Each step has a reason, and the last step answers the question that the exercise asked. |
| Result | It makes one claim and states every hypothesis that the claim needs. |
| Proof | Each step cites its reason, and the proof uses every hypothesis. |
| Remark | It tells the reader something that the block before it does not. |
| Figure or table | A reader can see the stated point in it, and its caption makes sense alone. |
| Read or Watch callout | It says what the reader will learn from the source. |

Table 2: One test for each type of block

> **NOTE:**
>
> **Example 11 (Changing one case so that a misreading fails)**  
>
> Some students think that an [implication](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implication) is false whenever its [premise](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implication-premise) is false. An example of the definition of [implies](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implies) tests three implications.
>
> > ❌ The three cases are:
> >
> > 1.  “If 3 is greater than 2, then 3 is greater than 1” is true.
> > 2.  “If 3 is greater than 2, then 3 is greater than 4” is false.
> > 3.  “If 3 is less than 5, then 3 is less than 6” is true.
> >
> > ✅ The third case becomes: “If 3 is greater than 4, then 3 is greater than 5” is true.
>
> A student with the misreading gets all three ❌ cases right, because every premise there is true. The premise of the ✅ case, that 3 is greater than 4, is false. A false premise makes an implication true, so the misreading now gives the wrong answer.

No check can tell what a reader would misunderstand or whether a block fits the narrative, so the writer and the reviewer make that call.

Back to top
