# Writing mathematics in sentences

Code

Published

Last modified: 2026-12-29 21:00:32 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. Anthropic’s AI model Claude drafted later revisions and additions. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

A mathematical paper is made of sentences, and the formulas are part of the sentences. This chapter collects rules for fitting formulas into prose. It draws on the lecture notes of a Stanford course on mathematical writing ([Knuth et al. 1987](#ref-knuth1987mathematical)). This chapter selects the rules that bear most on formulas. Several of the course’s other rules appear in other chapters, and [Table 1](#tbl-knuth-elsewhere) points to them. The notes also cover refereeing, which the [Writing a peer review](../chapters/peer-reviews.llms.md) chapter covers. They cover spelling and punctuation too, which this book does not. The [Writing theorems and proofs](../chapters/theorems.llms.md) chapter gives the rules for stating and proving a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result).

# 1 Keep formulas inside sentences

Readers encounter a formula as part of a sentence, so the words around it decide whether the formula can be read.

## 1.1 Separate formulas with words

Put words between two formulas. Without them, the reader cannot tell where one formula ends and the next begins.

> **NOTE:**
>
> **Example 1 (Separating two formulas)**  
>
> > ❌ Define $f_k$, $k \ge 2$.
> >
> > ✅ Define $f_k$, where $k \ge 2$.
>
> In the ❌ version the comma between the two formulas seems to belong to the first one. The ✅ version names the relation between them.

## 1.2 Do not start a sentence with a symbol

A sentence that starts with a symbol is hard to see as a new sentence, because the formula runs on from the period before it. Start with a word, such as the name of the object.

> **NOTE:**
>
> **Example 2 (Starting a sentence with a word)**  
>
> > ❌ $t^2 - 5$ has two real roots.
> >
> > ✅ The polynomial $t^2 - 5$ has two real roots.

## 1.3 Write logical symbols as words in prose, and as symbols in displays

In prose, write “implies”, “for every” and “there exists”, not $\Rightarrow$, $\forall$ and $\exists$. The same goes for the symbols for “therefore” and “such that”. Keep the symbols in a work on logic.

In a displayed equation, prefer the symbols: $\all$ instead of “for every”, and $\exists$ instead of “there exists” (Ezra, 2026-12-25). A display is already written in symbols, so a phrase such as “for every” inside it makes the reader switch between two languages.

> **NOTE:**
>
> **Example 3 (Writing a quantifier in a sentence, then in a display)**  
>
> > ❌ $\all \vx$, the [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) of $\vx$ is nonnegative:
> >
> > $$\norm{\vx} \ge 0 \quad \text{for every } \vx \in \reals^2. \tag{1}$$
> >
> > ✅ For every [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\vx$, the norm of $\vx$ is nonnegative:
> >
> > $$\norm{\vx} \ge 0, \quad \all \vx \in \reals^2. \tag{2}$$
>
> The ❌ version has each form in the wrong place: the symbol is in the sentence, and the words are in the display. In the ✅ version the sentence is all words, and the display is all symbols.

Put each [quantifier](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier) before the statement it governs when the statement has a second quantifier, or when a trailing “for every” could attach to more than one clause. The order of the quantifiers decides the meaning: “for every $\vx$ there is a $\vy$” lets $\vy$ depend on $\vx$, while “there is a $\vy$ such that for every $\vx$” asks for one $\vy$ that serves every $\vx$. A single trailing quantifier after a short formula is clear, as in “$\norm{\vx} \ge 0$ for every vector $\vx$”.

> **NOTE:**
>
> **Example 4 (Putting the quantifiers first)**  
>
> > ❌ $\vx + \vy = \vzero$ for some vector $\vy$, for every vector $\vx$.
> >
> > ✅ For every vector $\vx$, there is a vector $\vy$ such that $\vx + \vy = \vzero$.
>
> Read in the order written, the ❌ version says that one vector $\vy$ cancels every vector $\vx$, which is false. The ✅ version puts both [quantifiers](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier) first, in the order that gives the intended meaning: each $\vx$ has its own $\vy$.

## 1.4 Test the sentence with the formulas removed

Many readers skim past the formulas on a first reading. Replace each formula by a placeholder such as “blah”. If the sentence no longer reads smoothly, rewrite it.

## 1.5 Tie formulas together with commentary

A list of formulas with no words between them is the style of a homework paper. Say what each step does and why the next one follows. A sentence such as “Because the set $S$ has an element, we can pick one and call it $s$” tells the reader where the argument is going, and the bare formula does not.

## 1.6 Make the prose say what the formula says

The sentence that introduces or interprets a formula must describe that formula.

### 1.6.1 Translate by meaning, not symbol by symbol

A sentence and a formula that make the same claim are translations of each other. The [Give every relationship stated in words a formal expression](#give-every-relationship-stated-in-words-a-formal-expression) section and the [Give a defined quantity its expression and its prose reading](../chapters/defining-terms.llms.md#give-a-defined-quantity-its-expression-and-its-prose-reading) section say when a reader needs both forms.

Translate the meaning of the whole claim. Do not replace one symbol or one word at a time. A symbol-by-symbol reading only pronounces the formula. It does not say what the formula means. A word-by-word transcription of a sentence can give a false equation.

To turn a formula into a sentence:

1.  Name the quantity on the left-hand side by what it measures. Its symbol can go beside that name, but not in place of it.
2.  Name the relation, such as “is”, “is at most”, or “is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to”.
3.  Find the operation on the right-hand side that is done last. The description of that side opens with that operation, such as “the sum of”, “the ratio of”, or “the largest of”.
4.  Name the objects that a sum, a product, or a maximum ranges over, such as “over the patients”. Do not read out its index and its limits.
5.  Name each remaining piece by its role in the problem.
6.  State every condition that the formula carries, such as “for every dose” or “among patients of the same age”.

> **NOTE:**
>
> **Example 5 (Reading a sum by its meaning)**  
>
> Let $\covmat$ be a $p \times p$ [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) covariance [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) whose [eigendecomposition](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigendecomposition) has the [orthonormal](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-orthonormal-vectors) [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector)s $\vq_1, \ldots, \vq_p$ and the [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue)s $\eigval_1, \ldots, \eigval_p$. Let $\mahal(\vx, \vecf{\mean})$ be the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) from $\vx$ to $\vecf{\mean}$ under $\covmat$. The formula to translate gives the [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared):
>
> $$\mahal(\vx, \vecf{\mean})^2 = \sumip \frac{\sqf{\tprod{\vq_i}{\devof{\vx}{\vecf{\mean}}}}}{\eigval_i}.
> \tag{3}$$
>
> > ❌ Delta of $\vx$ and $\vecf{\mean}$, squared, is the sum from $i$ equals 1 to $p$ of $\vq_i$ transpose times $\vx$ minus $\vecf{\mean}$, squared, over $\eigval_i$.
> >
> > ✅ The squared Mahalanobis distance from $\vx$ to $\vecf{\mean}$ is a sum over the orthonormal eigenvectors $\vq_1, \ldots, \vq_p$ of $\covmat$. Each eigenvector contributes the squared [coordinate](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-coordinates) of $\devof{\vx}{\vecf{\mean}}$ along it, divided by its eigenvalue.
>
> The ❌ sentence pronounces the symbols. A reader who cannot read the formula gains little from that sentence. The sentence is also ambiguous: its second “squared” could apply to $\vecf{\mean}$ alone or to the whole product.
>
> The ✅ version names the distance, the eigenvectors, the coordinates, and the eigenvalues. It lets the reader see what the formula implies: a difference along an eigenvector with a large eigenvalue adds less to the squared distance than an equal difference along an eigenvector with a small eigenvalue. The [theorem that states this formula](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#thm-mahalanobis-eigen) gives it in both forms.

To turn a sentence into a formula:

1.  Restate the sentence as a comparison of two quantities, with a verb that names the relation: “is”, “exceeds”, or “is at most”.
2.  Define a symbol for each quantity that the comparison is built from. A symbol for a count stands for the number, not for the objects that are counted.
3.  Put the symbol for the relation between the two quantities.
4.  Apply the operations in the order that the meaning requires. That order can differ from the order of the words: “the mean of the squares” squares first, and “the square of the mean” squares last.
5.  Test the formula with numbers that make the sentence true.

Word-by-word translation can reverse an equation. In a study of college students in the sciences, one of the two main sources of reversed equations was matching the order of the symbols to the order of the words ([Clement 1982](#ref-clement1982algebra)).

> **NOTE:**
>
> **Example 6 (Turning a sampling ratio into an equation)**  
>
> The sentence to translate describes the sample of a [case-control study](https://morrison-lab.github.io/sds/categorical-tests.html#def-case-control-study): “There are four controls for each case.”
>
> Restated as a comparison, the sentence says that the number of controls is four times the number of cases. Let $n_0$ be the number of controls. Let $n_1$ be the number of cases.
>
> > ❌ $4 n_0 = n_1$
> >
> > ✅ $n_0 = 4 n_1$
>
> The ❌ equation keeps the order of the words: four, controls, case. The ✅ equation follows the restated comparison.
>
> A test with numbers finds the error. A study with 100 cases has 400 controls. The ✅ equation gives $400 = 4 \times 100$, which is true. The ❌ equation gives $4 \times 400 = 100$, which is false.

After either translation, translate back:

1.  Cover the original.
2.  Turn your version into the other form.
3.  Compare the result with the original.

Look for a condition that one form leaves out. Look also for an operation that the two forms apply in a different order. The [Check the finished pair symbol by symbol](#check-the-finished-pair-symbol-by-symbol) section gives the next check. No automated check can tell whether a translation keeps the meaning, so reviewers apply this rule by reading each pair.

### 1.6.2 Check the finished pair symbol by symbol

Check every [term](../chapters/defining-terms.llms.md#def-term) in the sentence against the formula, symbol by symbol. The words and the symbols must name the same quantity, the same data, and the same kind of average. When you change one, change the other in the same edit.

> **NOTE:**
>
> **Example 7 (A sentence that names the wrong average)** Suppose the formula is $\E{\paren{\newoutvar - \predvalf{\predvar}}^2}$, a [population](../chapters/defining-terms.llms.md#def-population) mean at one covariate value $\predvar$. The sentence “the average squared error over the training set” does not describe it. It names a sample average over many observations. Write “the expected squared prediction error at $\predvar$” instead.

The relation the sentence names must be the relation the formula shows. A sentence that runs into a display introduces the symbol its relation words name:

- “is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to” introduces $\propto$;
- “approximately” introduces $\approx$;
- “at most” introduces $\le$, and “at least” introduces $\ge$;
- “less than” introduces $<$, and “greater than” introduces $>$;
- “equals” introduces $=$.

A [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result)’s title names a relation in the same way, so the result’s math shows it. When the formula shows a stronger relation than the sentence names, such as an equality the sentence calls a proportionality, either display the relation the sentence names, or reword the sentence to name the one the formula shows.

> **NOTE:**
>
> **Example 8 (A sentence that names the wrong relation)**  
>
> > ❌ The posterior probability of class $k$ is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to its [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) $\pi_k$ times its class density $f_k(\vx)$:
> >
> > $$\Prf{Y = k \mid \vX = \vx} = \frac{\pi_k f_k(\vx)}{\sum_{l} \pi_l f_l(\vx)}. \tag{4}$$
> >
> > ✅ The posterior probability of class $k$ is proportional to its prior $\pi_k$ times its class density $f_k(\vx)$:
> >
> > $$\Prf{Y = k \mid \vX = \vx} \propto \pi_k f_k(\vx). \tag{5}$$
>
> The ❌ marks the pair of sentence and display, not the display alone. The ❌ display is true, and it implies the proportionality, because its denominator does not depend on $k$. It still shows an equality, so the reader has to find that step alone. Keeping the equality is also fine, if the sentence says what the equality states: “equals its prior times its class density, divided by their sum over the classes”.

When you review a document, read each sentence that introduces a display, and each result title, against the math it describes. Flag a relation word whose symbol the math does not show. Also check what no pattern can: that the sentence’s two sides are the formula’s two sides, that “increases” and “decreases” match the sign of the change, and that “for every” and “for some” match the [quantifiers](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier). The [`check-prose-math-relations`](https://morrison-lab.github.io/gha/reference/check-prose-math-relations.html) check in gha flags the relation words above on the lines a pull request adds, and it leaves the other cases to review.

Before you submit, reread each formula next to the sentence that describes it. Do the same after every edit to either one. Related rules cover [using one notation for one quantity](../chapters/functions-variables.llms.md#matching-names-and-notation) and [defining every variable when you introduce it](../chapters/defining-terms.llms.md#define-terms-at-first-use).

## 1.7 Pair words with formulas

The sentence and the formula each state the whole [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result).

### 1.7.1 Write each sentence in words or in math, not both

A sentence is either entirely in words or entirely in math. A single inline expression inside a word sentence is fine, as in “the prediction function $\predfn$ equals the conditional mean”. A sentence that states one condition in words and a second condition as a relation between expressions is a hybrid. Split it into two complete sentences: the first states the result in words, and the second states it as a displayed formula.

The same holds inside a formula: write a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) in a formula as a named symbol, not as a phrase in words. Name it in a sentence first, as in “Let $E(n)$ be the predicate”$n$ is even”“, and then use the name.

> ❌ $\forall n \in \mathbb{Z}, (\neg (n \text{ is even}) \Rightarrow n \text{ is odd})$
>
> ✅ $\all n \in \bbZ, (\neg E(n) \Rightarrow O(n))$, where $O(n)$ is the predicate “$n$ is odd”.

A condition in [set-builder](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set-builder) notation, as in “the set of integers that are even”, is a different case, which this rule leaves alone.

> **NOTE:**
>
> **Example 9 (Splitting a hybrid sentence)**  
>
> > ❌ The reducible risk is zero if and only if $\P(\predfnf{\Predvar} \ne \E{\Outvar \mid \Predvar}) = 0$.
> >
> > ✅ The reducible risk is zero if and only if the prediction function differs from the conditional mean with probability 0.
> >
> > $$\ba
> > \E{\sqf{\condE{\Outvar}{\Predvar} - \predfnf{\Predvar}}} &= 0
> > \\
> > \iff \Pf{\predfnf{\Predvar} \ne \condE{\Outvar}{\Predvar}} &= 0
> > \ea$$
>
> The ❌ version puts the first condition in words and the second in math. The ✅ version says the result once in words and once in math.

### 1.7.2 Give every relationship stated in words a formal expression

When a sentence states a mathematical relationship, also write that relationship as a formal expression. A relationship is any claim that links quantities, such as:

- an equality or an inequality;
- a limit;
- a proportionality;
- a bound or an ordering;
- a “depends on”.

Keep the sentence, because it tells the reader what the relationship means, and add the displayed formula, because it tells the reader exactly what the relationship is. Prose alone leaves the reader to guess the quantities, the direction, and the conditions. Put every condition of the prose in the formula too, and introduce its symbols in the sentence. Keep the sentence and the formula separate, as the rule to [write each sentence in words or in math](#write-each-sentence-in-words-or-in-math-not-both) requires: the display may follow a lead-in such as “In symbols:”, and the formula is not part of the sentence in words.

> **NOTE:**
>
> **Example 10 (Adding the formula to a prose relationship)**  
>
> > ❌ If random variables $X$ and $Y$ are independent, the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of their sum is the sum of their variances.
> >
> > ✅ If random variables $X$ and $Y$ are independent, the variance of their sum is the sum of their variances. In symbols:
> >
> > $$X \ind Y \implies \Var{X + Y} = \Var{X} + \Var{Y}.$$
>
> The ❌ version leaves the reader to reconstruct the formula and its condition. The ✅ version keeps the sentence and adds the relationship in math, with the independence condition inside the formula.

### 1.7.3 Keep the formula when you reword the passage

When you revise a passage, keep every formula that the old version had. If only the notation changed, change the symbols and leave the rest of the formula as it was. Take a formula out only when it is wrong or when it moves to another place, and in the second case link to its new place. Plot labels, figure captions, and code comments follow the same rule.

> **NOTE:**
>
> **Example 11 (Changing a symbol without losing the formula)**  
>
> A code comment denotes the [cumulative hazard](https://morrison-lab.github.io/pds/survival-hazard.html#def-cuhaz) by $\Lambda$, and the rest of the document denotes it by $H$.
>
> > Before: plot the cumulative hazard $\Lambda(t) = -\logf{\survf{t}}$ against time.
> >
> > ❌ After: plot the cumulative hazard against time.
> >
> > ✅ After: plot the cumulative hazard $H(t) = -\logf{\survf{t}}$ against time.
>
> The ❌ revision removes the old letter by removing the whole formula, so the reader no longer learns how the plotted values come from the survival curve. The ✅ revision changes one letter and keeps the relationship.

When you review a revision, look at each formula on the removed lines, and find it again on the added lines or at the place the passage now links to.

### 1.7.4 State an analysis as a formula when you ask for code

When you ask a person or an AI assistant to implement an analysis, give the formula as well as the sentence. A phrase such as “adjusting for sex” fits several models, and each model leads to different code. Whoever writes the code picks one of them, and may not tell you that there was a choice. A formula with every symbol defined makes that choice yours. It also gives you a statement to check the code against.

A request for an analysis gives:

- the outcome and each [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate), with its symbol, its units, and the name of its column in the data;
- the model as a displayed formula;
- each assumption that the formula does not show, such as which [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s are independent;
- the quantity to report, as an [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) in the model’s [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter)s.

> **NOTE:**
>
> **Example 12 (Specifying the model in a request for code)**  
>
> Example 2.2.2 of Dobson and Barnett ([2018](#ref-dobson4e)) gives the birthweight, the estimated gestational age, and the sex of infants born in one hospital. Suppose that you have stored the data with one row per infant, in columns named `weight`, `age`, and `male`.
>
> > ❌ Regress birthweight on gestational age, adjusting for sex, and report the effect of age.
> >
> > ✅ Let $\Outvar$ be the birthweight in grams (column `weight`), let $A$ be the estimated gestational age in weeks (column `age`), and let $M$ be 1 for a male infant and 0 for a female infant (column `male`). Fit this [linear regression model](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) by [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares):
> >
> > $$\condE{\Outvar}{M = m, A = a} = \intcoef + \coef{M} m + \coef{A} a + \coef{MA} \, m a.
> > \tag{6}$$
> >
> > Here $m$ and $a$ are values of $M$ and $A$, and $\intcoef$, $\coef{M}$, $\coef{A}$, and $\coef{MA}$ are the [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter)s to estimate. Treat the infants as independent.
> >
> > Report the estimated [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) in gestational age for each sex, in grams per week: $\hcoef{A}$ for female infants and $\hcoef{A} + \hcoef{MA}$ for male infants.
>
> The ❌ request does not say whether the slope in age may differ between the sexes. A model without the product $m a$ has one slope, and the model in [Equation 6](#eq-math-for-assistants) has two, so “the effect of age” does not say how many numbers to report. The ✅ request answers both questions.

Type the LaTeX directly into the request. GitHub [renders LaTeX math](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions) in issues, discussions, pull requests, wikis, and Markdown files, so a collaborator reads the formula in the same issue that an assistant works from. GitHub does not load the [shared macros](../chapters/notation.llms.md#using-shared-macros) of your notes. Write standard LaTeX there:

``` markdown
$$E[Y \mid M = m, A = a] = \beta_0 + \beta_M m + \beta_A a + \beta_{MA} m a$$
```

When the code comes back, match each part of the formula to the line that computes it. If a part has no line, or a line has no part, find out why before you use the output.

# 2 Introduce a theorem with a sentence

The line before a theorem, lemma or algorithm should be a complete sentence, or end with a colon. Do not let a heading such as “Theorem” finish a sentence that began above it.

> **NOTE:**
>
> **Example 13 (Introducing a theorem)**  
>
> > ❌ This gives the following **Theorem.** $G(x)$ is increasing.
> >
> > ✅ Next we prove a result about monotonicity. **Theorem.** The function $G(x)$ defined in equation (3) is increasing.
>
> The ❌ version breaks a sentence across the theorem and starts the theorem with a symbol. The ✅ version uses a complete sentence, and the theorem names its object.

Introduce each stage or step of a sequence with a complete sentence too, when the stages are paragraphs or divs of running prose (Ezra, 2026-12-04, reviewing the bias-source definitions in lds). A fragment such as “The world the data describe.” reads as a label, so the reader cannot tell what it says about the material after it. A sentence says how the stage fits the sequence.

> ❌ **The world the data describe.**
>
> ✅ **The first stage is the world the data describe.**

A bold case label at the start of a bullet stays a label, as the rule to [put lists in bullet points](../chapters/conciseness.llms.md#put-lists-in-bullet-points) asks for a case analysis: a bullet list already shows that its items are parallel cases.

# 3 Display and number the formulas that matter

Put each important formula on a line by itself. Number the important ones, even if you do not refer to them, because a reader may want to refer to them later. Quarto’s [equation cross-references](https://quarto.org/docs/authoring/cross-references.html#equations) number a display and let you link to it.

A key equation always goes in a display, never inline. A key equation is any of these:

- the conclusion of a theorem, lemma, or proposition;
- an equation that a proof builds toward;
- an equation that a later step refers to.

In a proof, a sentence such as “so $A = B$” or “this gives $A = B$” hides the result in the middle of a line. Put the equation in a display and let the sentence introduce it. Use inline math for symbols and short expressions inside a sentence, not for the equation the reader is meant to remember.

> **NOTE:**
>
> **Example 14 (Displaying the normal equations)**  
>
> > ❌ Setting the gradient to zero yields $\stprod{\design} \vcoef = \tp{\design} \vy$.
> >
> > ✅ Setting the gradient to zero yields the normal equations:
> >
> > $$\stprod{\design} \vcoef = \ccprod{\design}{\vy}. \tag{7}$$
>
> In the ❌ version the result sits in the middle of a line, where the reader can miss it. The ✅ version gives it a line of its own.

## 3.1 Punctuate a displayed formula as part of its sentence

A displayed formula is part of the sentence around it, so it ends with the punctuation that the sentence needs at that point: a comma when the sentence goes on after the display, and a period when the sentence ends with it ([Knuth et al. 1987](#ref-knuth1987mathematical)). Put a colon before a display only where the sentence would take one with the formula written inline, such as after the complete clause “Setting the gradient to zero yields the normal equations” above.

> **NOTE:**
>
> **Example 15 (Punctuating a display)**  
>
> > ❌ The [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) of the outcomes is:
> >
> > $$\smean{\outvar} = \avgin \outvari \tag{8}$$
> >
> > where $\nobs$ is the number of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation).
> >
> > ✅ The sample mean of the outcomes is
> >
> > $$\smean{\outvar} = \avgin \outvari, \tag{9}$$
> >
> > where $\nobs$ is the number of observations.
>
> In the ❌ version the colon splits the verb “is” from what follows it, and the display has no comma before the “where” clause that finishes the sentence. Read aloud, the ✅ version is one sentence.

## 3.2 State in the display where the equation holds

When an equation holds for only some values of a variable, put those values in the display, after the equation (Ezra, 2026-12-25, reviewing the fundamental [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) of calculus in mds). A reader who follows a link to a numbered equation, or copies it, sees the display without the sentence before it. If the display does not name those values, the equation looks as if it always holds.

Leave the values out when the equation holds for every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), or for every member of whatever other set the variable stands for, as $\exp{2\realvar} = \exp{\realvar} \cd \exp{\realvar}$ does.

The other hypotheses stay in the sentence before the display, where the rule to [name every hypothesis in words](../chapters/theorems.llms.md#name-every-hypothesis-in-words) puts them. A condition on a function, such as that it is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), is one of these hypotheses. The values belong in the display because they say which equations the display asserts: one for each value.

In a [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation) of several lines, give the values once, in the sentence that introduces the derivation.

> **NOTE:**
>
> **Example 16 (The derivative of an accumulation function, with the values where it holds)**  
>
> > Let $\genfn$ be a function that is [continuous on the closed interval](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $[\lowend, \highend]$, and let $\antideriv$ be its [accumulation function](https://morrison-lab.github.io/mds/calculus-ftc.html#def-accumulation-function) from $\lowend$. Then the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\antideriv$ is $\genfn$:
> >
> > ❌ $$\antideriv'(\realvar) = \genfnf{\realvar}. \tag{10}$$
> >
> > ✅ $$\antideriv'(\realvar) = \genfnf{\realvar}, \quad \all \realvar \in [\lowend, \highend]. \tag{11}$$
>
> Both displays follow the same sentence. Cited alone, the ❌ display does not say that $\realvar$ must be in $[\lowend, \highend]$. The ✅ display says so itself.

# 4 Write numbers according to how they are used

Spell out a small number when it is an adjective: “the proof uses three lemmas”. Write the numeral when the number is a name or a value: “Lemma 3 is used 12 times”, “the total rose by 4”. Capitalize the name of a numbered result, as in “Theorem 1” and “Lemma 2”.

# 5 Keep subscripts under control

Do not name the elements of a set unless you need to. If you write “Let $X = \{x_1, \dots, x_n\}$”, you will need $x_{i_1}, \dots, x_{i_m}$ as soon as you take a subset of $X$. A subscript on a subscript is hard to read. Write “an element $x$ of $X$” instead, and refer to $x$ and $y$ for two elements. Use $x_1$ and $x_2$ only when you need two specified elements.

# 6 Choose the voice and the person

Use “we” to mean the author and the reader together, as in “we can now prove”. Write “we prove”, not the passive “it can be proved”. Avoid “I” unless the author’s persona is relevant.

Write in the present tense what the text states, defines, and shows: “we show”, “the proof uses”, “the lemma gives”. The Stanford course’s notes recommend one of two consistent choices: the present tense throughout, or, in a long work read in order, a sequence such as “we saw this before” and “we will prove it soon” ([Knuth et al. 1987](#ref-knuth1987mathematical)). Use the present tense in course notes, whose pages a reader may open in any order. A manuscript’s Methods and Results sections are the exception, since they report what was done and found, as the [Prose](../chapters/manuscript-submission.llms.md#prose) section says.

Write “assume that $G$ is finite”, not “assume $G$ is finite”. The word “that” helps the reader parse the sentence. Do not write “we have that $y = z$”; write “we have $y = z$”.

# 7 Rules that other chapters cover

[Table 1](#tbl-knuth-elsewhere) lists the course’s other rules and where this book discusses them.

| Rule | Where it appears |
|----|----|
| Define every variable when you introduce it | The [Define terms at first use](../chapters/defining-terms.llms.md#define-terms-at-first-use) section |
| Use one notation for one quantity, and one quantity for each notation | [Notation for functions and variables](../chapters/functions-variables.llms.md#matching-names-and-notation) |
| Motivate a result before you derive it | [Show why you need a result before you derive it](../chapters/derivations.llms.md#show-why-you-need-a-result-before-you-derive-it) |
| Use a direct proof where one will do, not a proof by contradiction | The [Choose the proof that fits the claim](../chapters/theorems.llms.md#choose-the-proof-that-fits-the-claim) section |
| Avoid strings of nouns used as adjectives | [Rewrite noun strings and hidden verbs](../chapters/inclusive-writing.llms.md#rewrite-noun-strings-and-hidden-verbs) |
| Avoid unnecessary jargon | [Minimize unnecessary jargon](../chapters/word-choice.llms.md#minimize-unnecessary-jargon) |
| Keep “this” and “also” out of consecutive sentences | [Keep “this” and “also” out of consecutive sentences](../chapters/word-choice.llms.md#keep-this-and-also-out-of-consecutive-sentences) |
| Write sentences that can be read from left to right without ambiguity | [Avoid garden-path sentences](../chapters/grammar.llms.md#avoid-garden-path-sentences) |
| Use “that” instead of “which” in a [restrictive clause](../chapters/grammar.llms.md#def-restrictive-clause) | The [Relative pronouns](../chapters/grammar.llms.md#relative-pronouns) section |
| Do not praise your own work | [Tone](../chapters/avoid-cliches.llms.md#tone) |

Table 1: Rules from the course that other chapters of this book cover

Back to top

## References

Clement, John. 1982. “Algebra Word Problem Solutions: Thought Processes Underlying a Common Misconception.” *Journal for Research in Mathematics Education* 13 (1): 16–30. <https://doi.org/10.2307/748434>.

Dobson, Annette J., and Adrian G. Barnett. 2018. *An Introduction to Generalized Linear Models*. 4th ed. CRC Press. <https://doi.org/10.1201/9781315182780>.

Knuth, Donald E., Tracy Larrabee, and Paul M. Roberts. 1987. *Mathematical Writing*. <https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf>.
