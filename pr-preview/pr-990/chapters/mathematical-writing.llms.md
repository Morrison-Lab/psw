# Writing mathematics in sentences

Code

Published

Last modified: 2026-12-25 12:31:52 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. Anthropic’s AI model Claude drafted later revisions and additions. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

A mathematical paper is made of sentences, and the formulas are part of the sentences. This chapter collects rules for fitting formulas into prose. It draws on the lecture notes of a Stanford course on mathematical writing ([Knuth et al. 1987](#ref-knuth1987mathematical)). This chapter selects the rules that bear most on formulas. Several of the course’s other rules appear in other chapters, and [Table 1](#tbl-knuth-elsewhere) points to them. The notes also cover spelling, punctuation and refereeing, which this book does not.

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

## 1.3 Write logical symbols as words

In prose, write “implies”, “for every” and “there exists”, not $\Rightarrow$, $\forall$ and $\exists$. The same goes for the symbols for “therefore” and “such that”. Keep the symbols in a work on logic.

Put each [quantifier](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier) before the statement it governs when the statement has a second quantifier, or when a trailing “for every” could attach to more than one clause. The order of the quantifiers decides the meaning: “for every $\vx$ there is a $\vy$” lets $\vy$ depend on $\vx$, while “there is a $\vy$ such that for every $\vx$” asks for one $\vy$ that serves every $\vx$. A single trailing quantifier after a short formula is clear, as in “$\norm{\vx} \ge 0$ for every vector $\vx$”.

> **NOTE:**
>
> **Example 3 (Putting the quantifiers first)**  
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
> **Example 4 (Reading a sum by its meaning)**  
>
> Let $\covmat$ be a $p \times p$ [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) covariance [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) whose [eigendecomposition](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigendecomposition) has the [orthonormal](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-orthonormal-vectors) [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector)s $\vq_1, \ldots, \vq_p$ and the [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue)s $\eigval_1, \ldots, \eigval_p$. Let $\mahal(\vx, \vecf{\mean})$ be the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) from $\vx$ to $\vecf{\mean}$ under $\covmat$. The formula to translate gives the [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared):
>
> $$\mahal(\vx, \vecf{\mean})^2 = \sumip \frac{\sqf{\tprod{\vq_i}{\devof{\vx}{\vecf{\mean}}}}}{\eigval_i}.
> \tag{1}$$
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
> **Example 5 (Turning a sampling ratio into an equation)**  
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
> **Example 6 (A sentence that names the wrong average)** Suppose the formula is $\E{\paren{\newoutvar - \predvalf{\predvar}}^2}$, a [population](../chapters/defining-terms.llms.md#def-population) mean at one covariate value $\predvar$. The sentence “the average squared error over the training set” does not describe it. It names a sample average over many observations. Write “the expected squared prediction error at $\predvar$” instead.

The relation the sentence names must be the relation the formula shows. A sentence that runs into a display introduces the symbol its relation words name:

- “is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to” introduces $\propto$;
- “approximately” introduces $\approx$;
- “at most” introduces $\le$, and “at least” introduces $\ge$;
- “less than” introduces $<$, and “greater than” introduces $>$;
- “equals” introduces $=$.

A [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result)’s title names a relation in the same way, so the result’s math shows it. When the formula shows a stronger relation than the sentence names, such as an equality the sentence calls a proportionality, either display the relation the sentence names, or reword the sentence to name the one the formula shows.

> **NOTE:**
>
> **Example 7 (A sentence that names the wrong relation)**  
>
> > ❌ The posterior probability of class $k$ is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to its [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) $\pi_k$ times its class density $f_k(\vx)$:
> >
> > $$\Prf{Y = k \mid \vX = \vx} = \frac{\pi_k f_k(\vx)}{\sum_{l} \pi_l f_l(\vx)}. \tag{2}$$
> >
> > ✅ The posterior probability of class $k$ is proportional to its prior $\pi_k$ times its class density $f_k(\vx)$:
> >
> > $$\Prf{Y = k \mid \vX = \vx} \propto \pi_k f_k(\vx). \tag{3}$$
>
> The ❌ marks the pair of sentence and display, not the display alone. The ❌ display is true, and it implies the proportionality, because its denominator does not depend on $k$. It still shows an equality, so the reader has to find that step alone. Keeping the equality is also fine, if the sentence says what the equality states: “equals its prior times its class density, divided by their sum over the classes”.

When you review a document, read each sentence that introduces a display, and each result title, against the math it describes. Flag a relation word whose symbol the math does not show. Also check what no pattern can: that the sentence’s two sides are the formula’s two sides, that “increases” and “decreases” match the sign of the change, and that “for every” and “for some” match the [quantifiers](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier). The [`check-prose-math-relations`](https://morrison-lab.github.io/gha/reference/check-prose-math-relations.html) check in gha flags the relation words above on the lines a pull request adds, and it leaves the other cases to review.

Before you submit, reread each formula next to the sentence that describes it. Do the same after every edit to either one. Related rules cover [using one notation for one quantity](../chapters/functions-variables.llms.md#matching-names-and-notation) and [defining every variable when you introduce it](../chapters/defining-terms.llms.md#guidelines-for-defining-terms).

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
> **Example 8 (Splitting a hybrid sentence)**  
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
> **Example 9 (Adding the formula to a prose relationship)**  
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
> **Example 10 (Changing a symbol without losing the formula)**  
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
> **Example 11 (Specifying the model in a request for code)**  
>
> Example 2.2.2 of Dobson and Barnett ([2018](#ref-dobson4e)) gives the birthweight, the estimated gestational age, and the sex of infants born in one hospital. Suppose that you have stored the data with one row per infant, in columns named `weight`, `age`, and `male`.
>
> > ❌ Regress birthweight on gestational age, adjusting for sex, and report the effect of age.
> >
> > ✅ Let $\Outvar$ be the birthweight in grams (column `weight`), let $A$ be the estimated gestational age in weeks (column `age`), and let $M$ be 1 for a male infant and 0 for a female infant (column `male`). Fit this [linear regression model](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) by [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares):
> >
> > $$\condE{\Outvar}{M = m, A = a} = \intcoef + \coef{M} m + \coef{A} a + \coef{MA} \, m a.
> > \tag{4}$$
> >
> > Here $m$ and $a$ are values of $M$ and $A$, and $\intcoef$, $\coef{M}$, $\coef{A}$, and $\coef{MA}$ are the [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter)s to estimate. Treat the infants as independent.
> >
> > Report the estimated [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) in gestational age for each sex, in grams per week: $\hcoef{A}$ for female infants and $\hcoef{A} + \hcoef{MA}$ for male infants.
>
> The ❌ request does not say whether the slope in age may differ between the sexes. A model without the product $m a$ has one slope, and the model in [Equation 4](#eq-math-for-assistants) has two, so “the effect of age” does not say how many numbers to report. The ✅ request answers both questions.

Type the LaTeX directly into the request. GitHub [renders LaTeX math](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions) in issues, discussions, pull requests, wikis, and Markdown files, so a collaborator reads the formula in the same issue that an assistant works from. GitHub does not load the [shared macros](../chapters/notation.llms.md#using-shared-macros) of your notes. Write standard LaTeX there:

``` markdown
$$E[Y \mid M = m, A = a] = \beta_0 + \beta_M m + \beta_A a + \beta_{MA} m a$$
```

When the code comes back, match each part of the formula to the line that computes it. If a part has no line, or a line has no part, find out why before you use the output.

# 2 Introduce a theorem with a sentence

The line before a theorem, lemma or algorithm should be a complete sentence, or end with a colon. Do not let a heading such as “Theorem” finish a sentence that began above it.

> **NOTE:**
>
> **Example 12 (Introducing a theorem)**  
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

Write the statement of a theorem so that it stands alone. A reader who jumps to the theorem should not need the assumptions in the paragraph before it, so repeat them in the statement.

# 3 Display and number the formulas that matter

Put each important formula on a line by itself. Number the important ones, even if you do not refer to them, because a reader may want to refer to them later. Quarto’s [equation cross-references](https://quarto.org/docs/authoring/cross-references.html#equations) number a display and let you link to it.

A key equation always goes in a display, never inline. A key equation is any of these:

- the conclusion of a theorem, lemma, or proposition;
- an equation that a proof builds toward;
- an equation that a later step refers to.

In a proof, a sentence such as “so $A = B$” or “this gives $A = B$” hides the result in the middle of a line. Put the equation in a display and let the sentence introduce it. Use inline math for symbols and short expressions inside a sentence, not for the equation the reader is meant to remember.

> **NOTE:**
>
> **Example 13 (Displaying the normal equations)**  
>
> > ❌ Setting the gradient to zero yields $\stprod{\design} \vcoef = \tp{\design} \vy$.
> >
> > ✅ Setting the gradient to zero yields the normal equations:
> >
> > $$\stprod{\design} \vcoef = \ccprod{\design}{\vy}. \tag{5}$$
>
> In the ❌ version the result sits in the middle of a line, where the reader can miss it. The ✅ version gives it a line of its own.

A displayed formula is part of the sentence around it, so it ends with the punctuation that the sentence needs at that point: a comma when the sentence goes on after the display, and a period when the sentence ends with it ([Knuth et al. 1987](#ref-knuth1987mathematical)). Put a colon before a display only where the sentence would take one with the formula written inline, such as after the complete clause “Setting the gradient to zero yields the normal equations” above.

> **NOTE:**
>
> **Example 14 (Punctuating a display)**  
>
> > ❌ The [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) of the outcomes is:
> >
> > $$\smean{\outvar} = \avgin \outvari \tag{6}$$
> >
> > where $\nobs$ is the number of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation).
> >
> > ✅ The sample mean of the outcomes is
> >
> > $$\smean{\outvar} = \avgin \outvari, \tag{7}$$
> >
> > where $\nobs$ is the number of observations.
>
> In the ❌ version the colon splits the verb “is” from what follows it, and the display has no comma before the “where” clause that finishes the sentence. Read aloud, the ✅ version is one sentence.

# 4 Write numbers according to how they are used

Spell out a small number when it is an adjective: “the proof uses three lemmas”. Write the numeral when the number is a name or a value: “Lemma 3 is used 12 times”, “the total rose by 4”. Capitalize the name of a numbered result, as in “Theorem 1” and “Lemma 2”.

# 5 Keep subscripts under control

Do not name the elements of a set unless you need to. If you write “Let $X = \{x_1, \dots, x_n\}$”, you will need $x_{i_1}, \dots, x_{i_m}$ as soon as you take a subset of $X$. A subscript on a subscript is hard to read. Write “an element $x$ of $X$” instead, and refer to $x$ and $y$ for two elements. Use $x_1$ and $x_2$ only when you need two specified elements.

# 6 Choose the voice and the person

Use “we” to mean the author and the reader together, as in “we can now prove”. Write “we prove”, not the passive “it can be proved”. Avoid “I” unless the author’s persona is relevant.

Write in the present tense what the text states, defines, and shows: “we show”, “the proof uses”, “the lemma gives”. The Stanford course’s notes recommend one of two consistent choices: the present tense throughout, or, in a long work read in order, a sequence such as “we saw this before” and “we will prove it soon” ([Knuth et al. 1987](#ref-knuth1987mathematical)). Use the present tense in course notes, whose pages a reader may open in any order. A manuscript’s Methods and Results sections are the exception, since they report what was done and found, as the [Prose](../chapters/manuscript-submission.llms.md#prose) section says.

Write “assume that $G$ is finite”, not “assume $G$ is finite”. The word “that” helps the reader parse the sentence. Do not write “we have that $y = z$”; write “we have $y = z$”.

# 7 Choose the proof that fits the claim

Do not use proof by contradiction where a direct proof will do. The course’s worked example proves a lemma both ways. The direct proof is shorter, and it does not assume that the entries are integers or restate their ordering.

# 8 Cite results, not solutions

A proof, or any derivation that supports a result, never cites a solution to an exercise. A solution answers an exercise for the reader who attempted the exercise, so the solution is not a result that other arguments can build on. Follow each solution that contains a reusable result with a result div (a theorem, lemma, corollary or proposition) that states the claim. The test is whether the solution contains a result that other arguments could use, not whether any later argument currently relies on it. Cite that result div in every argument that uses the claim.

> **NOTE:**
>
> **Example 15 (Citing a result div)**  
>
> > ❌ **Proof.** By Solution 9 and Solution 10, the claim holds.
> >
> > ✅ **Proof.** By Lemma 4 and Lemma 5, the claim holds.
>
> The ❌ version sends the reader to answers that the notes may reorder, hide or drop. The ✅ version cites claims that the notes state, number and keep.

Add an exercise and its solution just before every result div that you add or edit. The exercise does not state the result. It asks the student to find the result, such as “find an expression for the spread of a random variable using its first two moments”, so that the reader discovers the result, and the result div then states what the solution showed. Every later argument cites the result div.

The one exception to the citation rule follows from that pairing: the proof of the result itself may cite the solution of the exercise that asks for that same result. Such a proof does no derivation of its own: it is the one line `By @sol-x.`, with one citation. This is the one place where a proof cites a solution. [Derivation format](defining-terms/derivation-format.qmd) describes the exercise, solution, theorem and proof pattern. When the exercise has several parts, the line may cite each part, as in the line `By @sol-x and @sol-x-part2.`, which ends in a period. A proof with its own steps or display math cites result divs instead.

The `check-solution-citations` workflow in [`Morrison-Lab/gha`](https://github.com/Morrison-Lab/gha) flags a `@sol-` cross-reference inside a proof or result div. It lets a one-line proof with one citation pass. For a one-line proof that cites several parts of the paired solution, the HTML comment `<!-- check-solution-citations: allow -->` on that line tells the workflow to skip that line. Quarto removes the comment from the rendered page. The workflow does not check prose outside proof and result divs, but the rule still applies there.

# 9 Keep each div minimal: cite, never inline

## 9.1 Cite each reusable step as its own result

Every result div states one result and every solution div answers one exercise, and each does no more. When a proof or a solution needs a step that a reader could use elsewhere, state that step as its own result div, preceded by its exercise and solution, and cite that result div. Never derive the step inline. A solution decomposes the same way: each solution is the smallest argument that answers its exercise, and it cites result divs for the steps that other arguments also use.

> **NOTE:**
>
> **Example 16 (Citing a step instead of deriving it)**  
>
> > ❌ **Proof.** By the chain rule, $\gradwrt{\vcoef}{\resid_i^2} = 2 \resid_i \vfeatmap(\vx_i)$, where $\resid_i$ is the residual and $\vfeatmap(\vx_i)$ the design vector, and summing over $i$ gives the claim.
> >
> > ✅ **Proof.** Lemma 4 gives the gradient of each summand, and Lemma 5 says that the gradient of a sum is the sum of the gradients, so the gradient of the total is the sum of $2 \resid_i \vfeatmap(\vx_i)$ over $i$.
>
> The ❌ proof derives inline the result that Lemma 4 states, so a reader who needs that step elsewhere has nowhere to cite.

No div repeats reasoning that it could cite instead. Two arguments that share a step cite one result div, so a correction to the step is made once.

No check can decide whether a step is reusable, so this rule stays a writing rule that review enforces. The `check-solution-citations` workflow covers only the citation of solutions.

## 9.2 Frame a result as a case of a standard result, and cite it

When a new [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) is a case of a standard one, state it in the standard result’s own words and symbols, and cite that result instead of deriving it again. Name the object that the standard result is about, show that the new object is one, and cite. A reader who knows the standard result recognizes the new one at once, and a step that cites a checked result does not need checking again. The cited result may live on a prerequisite site: a course on prediction can cite the statistics notes for a fact about [estimators](https://morrison-lab.github.io/sds/estimation.html#def-estimator).

> **NOTE:**
>
> **Example 17 (Splitting a prediction’s expected squared estimation error through an estimator’s mean squared error)**  
>
> > ❌ The proof adds and subtracts the average fit inside the square, expands it, and shows that each cross term has expected value zero.
> >
> > ✅ The prediction $\predvalf{\predvar}$ is a one-dimensional [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) of the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) mean $\truemeanf{\predvar}$, and its expected squared estimation error $\ESEE{\predvalf{\predvar}}$ is its [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) as that estimator. So the [mean squared error decomposition](https://morrison-lab.github.io/sds/estimation.html#thm-mse-bias-variance) splits that estimation error into the squared [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias) plus the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the prediction.
>
> The ❌ proof derives a second time what the statistics notes already prove for every estimator. The ✅ proof frames the prediction as an estimator, so the split is one citation. As of 2026-12-01, the machine learning notes take each route once. The proof of their [theorem that splits off the noise variance](https://morrison-lab.github.io/lds/chapters/bias-variance.html#thm-bias-variance-split-noise) is one citation of the statistics notes, the ✅ route. The proof of their [theorem that splits the expected squared estimation error](https://morrison-lab.github.io/lds/chapters/bias-variance.html#thm-bias-variance-split-bias) derives the split again, the ❌ route that this rule replaces.

Deciding that two results are cases of one takes the meaning of both, so no check can enforce this rule, and review does.

# 10 Use no symbol that the statement does not need

Halmos advises “avoid the use of irrelevant symbols” and states the rule in its showy form as “use no letter only once” ([Halmos 1970, sec. 15](#ref-halmos1970write)). A symbol that appears once, in the sentence that introduces it, adds a name for the reader to hold and nothing to use it for. Delete the symbol, or use it in the statement that needs it.

> **NOTE:**
>
> **Example 18 (Deleting a symbol that is named and never used)**  
>
> > ❌ Every continuous real-valued [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f$ on a compact space is bounded.
> >
> > ✅ Every continuous real-valued function on a compact space is bounded.
>
> Nothing in the sentence refers to $f$ again, so the symbol contributes nothing to the statement. Halmos gives this sentence as his example ([Halmos 1970, sec. 15](#ref-halmos1970write)).

When you apply a displayed relation to a second object, name the relation or restate it, rather than citing its tag. Halmos calls “$g$ also satisfies (*)” ”logical and alphabetical nonsense” and advises ”(*) remains satisfied if $f$ is replaced by $g$”, or, better, giving the relation a name ([Halmos 1970, sec. 15](#ref-halmos1970write)). A named relation also lets the reader find it without hunting for a tag.

> **NOTE:**
>
> **Example 19 (Naming the relation instead of tagging it)**  
>
> > ❌ The [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) satisfies Equation 3, which says that the estimator’s expected value equals the parameter. The sample [variance](../chapters/defining-terms.llms.md#def-variance-expression-and-prose) also satisfies Equation 3.
> >
> > ✅ The sample mean is an unbiased estimator of the [population](../chapters/defining-terms.llms.md#def-population) mean. The sample variance is an unbiased estimator of the population variance.
>
> In the ❌ version, “also satisfies Equation 3” is a statement about a different parameter, and the equation says nothing about which parameter. The ✅ version names the property, “unbiased”, and states each parameter.

Halmos also says this rule “is sometimes better to break than to obey”: a symbol that you introduce so that a later sentence in the same paragraph can use it is not superfluous. No check can tell a symbol that a later sentence uses from one that it never uses, because “later” can span pages, so this stays a writing rule that review enforces.

# 11 Repeat the wording of parallel results, then point out the difference

When a later result treats a parallel or more general case, Halmos advises that “it is a big help to the reader if you use the same words in the same order for as long as possible, and then, with a proper roll of drums, emphasize the difference” ([Halmos 1970, sec. 11](#ref-halmos1970write)). He adds that listing the shared conditions and dropping one is not enough; say which condition changed ([Halmos 1970, sec. 11](#ref-halmos1970write)).

> **NOTE:**
>
> **Example 20 (Defining the lasso in the words of the ridge definition)**  
>
> > ❌ The ridge estimate minimizes the [residual sum of squares](../chapters/defining-terms.llms.md#def-rss) plus a penalty on the size of the coefficients, which is the sum of their squares. The lasso estimate is the vector of coefficients with the smallest penalized fit, where the penalty adds up the absolute values.
> >
> > ✅ The ridge estimate minimizes the residual sum of squares plus a penalty equal to the sum of the squared coefficients. The lasso estimate minimizes the residual sum of squares plus a penalty equal to the sum of the absolute values of the coefficients. The two definitions differ only in the penalty.
>
> The ❌ pair varies every phrase, so the reader must compare them clause by clause to find that only the penalty differs. The ✅ pair repeats the shared words and ends by naming the one change.

Rewording is for the places where the meaning differs. Do not repeat a result for the sake of repetition; [reuse one written version of each result](../chapters/note-units.llms.md#reuse-one-written-version-of-each-result) covers that case.

No check can decide that two results are parallel, so this stays a writing rule that review enforces.

# 12 State a theorem in one short sentence

Halmos advises that “the statement of the theorem should consist of one sentence whenever possible”, and that the sentence be a short one ([Halmos 1970, sec. 10](#ref-halmos1970write)). Put the introductory comments, preliminary definitions and motivation before the statement, and the proof after it. Leave asides out of the statement itself. Halmos says that phrases such as “without loss of generality we may assume …” and “moreover it follows from Theorem 1 that …” do not belong in the statement of a theorem ([Halmos 1970, sec. 10](#ref-halmos1970write)). A reasoning word in a statement (“so”, “because”) is a separate fault, and [Build every unit from smaller atomic units](../chapters/note-units.llms.md#build-every-unit-from-smaller-atomic-units) covers it.

> **NOTE:**
>
> **Example 21 (Moving an aside out of a statement)**  
>
> > ❌ Without loss of generality, let $x > 0$. Moreover, the sequence converges.
> >
> > ✅ If $x > 0$, then the sequence converges.
>
> The ❌ statement is two sentences, and the first one is an aside. The ✅ statement is one implication. If the case $x < 0$ needs the same argument, say so in the proof.

A statement that lists many hypotheses and many conclusions is too long for one sentence. Halmos says that “a list of eight hypotheses … and a list of six conclusions do not a theorem make; they are a badly expounded theory”, and that the hypotheses “probably describe a general concept that deserves to be isolated, named, and studied” ([Halmos 1970, sec. 10](#ref-halmos1970write)). Name the shared concept in its own definition, and state each conclusion as its own result.

A warn-only check ([gha#1368](https://github.com/Morrison-Lab/gha/pull/1368)) flags “without loss of generality”, “moreover” and “furthermore” on a line that a pull request adds to a theorem statement. No check can measure whether a statement is short or whether its hypotheses form a concept, so the length rule stays a writing rule that review enforces.

# 13 Title a result with the sentence it states

The title of a theorem, lemma, proposition, corollary, or conjecture is a declarative sentence that states the result. A reader who scans titles, in a table of contents, a list of results, or a cross-reference, then learns what each result says without opening it. A noun phrase such as “Derivative of the logistic function” names a topic and leaves the reader to look up what the result says about it.

When a result has a customary name, such as “Hoeffding’s inequality” or “the bias-variance decomposition”, put the name first, then a colon, then the sentence. The name lets a reader find the result under the name other sources use, and the sentence says what the result states.

The title may leave out hypotheses that the statement gives, such as “if the step size is small enough”. The statement itself still stands alone, as the [State a theorem in one short sentence](#state-a-theorem-in-one-short-sentence) section asks. This rule covers results only: a definition’s title names the [term](../chapters/defining-terms.llms.md#def-term) it defines, and an example’s title names what the example does.

> **NOTE:**
>
> **Example 22 (Turning result titles into sentences)** These titles come from the [machine learning notes](https://morrison-lab.github.io/lds/).
>
> > ❌ Derivative of the logistic function
> >
> > ✅ The derivative of the logistic function is its value times one minus its value
> >
> > ❌ Bias-variance decomposition
> >
> > ✅ Bias-variance decomposition: the expected squared error of a prediction at an input is its squared bias plus its variance plus the noise variance
>
> Each ❌ title names what the result is about. Each ✅ title says what the result states, and the second keeps the customary name in front of the sentence.

A failing check, [`check-result-titles`](https://github.com/Morrison-Lab/gha/pull/2168), flags a result title on a line that a pull request adds when the title holds no verb and no math relation. It tests for verbs with a word list, so it can flag a sentence whose verb is missing from that list; such a line takes `<!-- check-result-titles: allow: <reason> -->`, or the verb goes into the list.

# 14 State the title’s sentence again in the statement, in words and in symbols

The statement of a result says what its title says twice more: once in words, as a sentence close to the title’s, and once in full mathematical notation. The sentence in words lets a reader check that the statement is the result the title promises, and the formula is what a reader uses in a calculation or a proof. Put the sentence first, then the formula in a display. The sentence adds the hypotheses the title leaves out, in words and in math. It also names its symbols, so that the formula after it needs no further explanation.

> **NOTE:**
>
> **Example 23 (The logistic derivative in words and in symbols)**  
>
> > ❌ **The derivative of the logistic function is its value times one minus its value**
> >
> > For every $\predvar$, $\dexpitf{\predvar} = \expitf{\predvar}\paren{1 - \expitf{\predvar}}$.
> >
> > ✅ **The derivative of the logistic function is its value times one minus its value**
> >
> > At every input $\predvar$, the derivative of the logistic function $\expit$ is the value of $\expit$ at $\predvar$ times one minus that value:
> >
> > $$\dexpitf{\predvar} = \expitf{\predvar}\paren{1 - \expitf{\predvar}}.$$
>
> The ❌ statement gives only the formula, so the reader has to translate it back into the title’s words to see that the two agree. The ✅ statement says the title’s sentence again with its symbols named, then gives the same claim as a displayed formula.

The check [`check-result-titles`](https://github.com/Morrison-Lab/gha/pull/2168) also flags a result whose statement, the text of the div before its proof, has no display formula or no sentence in words. It cannot tell whether the sentence says what the title says, since that needs the meaning of both, not their words, so that part of the rule is applied in review.

## 14.1 Name every hypothesis in words

Name every hypothesis of a result in words, and write the condition in math beside the words. The same holds for every condition in a definition. Write “a nonnegative random variable $X$ ($X \ge 0$)” and “a positive number $a$ ($a > 0$)”, not “a random variable $X$ with $X \ge 0$” and “for every $a > 0$”. A reader who meets a result first asks when it applies. A condition written only as an inequality answers that question in symbols, which the reader has to translate before reading on. The word (“nonnegative”, “finite”, “nonzero”) also names a property that the reader can recognize in other results, and look up when it is new. The formula for a condition must follow its words, because it states the condition exactly and gives a proof or a later step the inequality it uses.

> **NOTE:**
>
> **Example 24 (Markov’s inequality with its hypotheses in words)**  
>
> > ❌ Let $X$ be a random variable with $X \ge 0$ and $\E{X} < \infty$. Then for every $a > 0$:
> >
> > $$\Prf{X \ge a} \le \frac{\E{X}}{a}.
> > \tag{8}$$
> >
> > ✅ Let $X$ be a nonnegative random variable ($X \ge 0$) with a finite expected value ($\E{X} < \infty$), and let $a$ be a positive number ($a > 0$). Then the probability that $X$ is at least $a$ is at most $\E{X}$ divided by $a$:
> >
> > $$\Prf{X \ge a} \le \frac{\E{X}}{a}.
> > \tag{9}$$
>
> The ❌ statement gives all three hypotheses as inequalities, so the reader has to translate each one to learn what the result needs: a nonnegative random variable, a finite expected value, and a positive threshold. The ✅ statement names each condition in words, writes the same condition in math beside the words, and says the conclusion in words before the formula.

The check [`check-result-titles`](https://github.com/Morrison-Lab/gha/blob/main/website/reference/check-result-titles.qmd) flags a result statement that gives a hypothesis as an inline inequality right after a word such as “with”, “where”, “if”, “let”, or “for every”. It cannot tell whether a condition is named in words elsewhere in the sentence, and it does not read definitions, so those parts of the rule are applied in review.

## 14.2 State every hypothesis that the result needs

A [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) holds only under its hypotheses. A statement that leaves one out is false, even when every case that its author had in mind meets the missing hypothesis. Before you state a result, look for a counterexample that meets every hypothesis that you wrote. If you find one, a hypothesis is missing: add it to the statement, and give the counterexample in a remark after the result, so the reader sees why the hypothesis is there. Title that remark with a sentence that says what can happen without the hypothesis. A title that says only that the hypothesis is needed does not say [what it is needed for](../chapters/grammar.llms.md#state-what-a-necessity-word-is-for). When an argument applies the result, check that its case meets every hypothesis, and say so where the argument cites the result. A definition is the mirror case: a condition that only a later result needs belongs in that result’s hypotheses, as the [Guidelines for defining terms](../chapters/defining-terms.llms.md#guidelines-for-defining-terms) section says.

> **NOTE:**
>
> **Example 25 (Adding convexity to the one-sided derivative test)**  
>
> > ❌ Let $c$ be a point where both [one-sided derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative)s of $f$ exist. If the [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) is nonpositive ($f'_-(c) \le 0$) and the [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative) is nonnegative ($f'_+(c) \ge 0$), then $c$ is a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $f$.
> >
> > ✅ Let $f$ be a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), and let $c$ be a point where both one-sided derivatives of $f$ exist. If the left-hand derivative is nonpositive ($f'_-(c) \le 0$) and the right-hand derivative is nonnegative ($f'_+(c) \ge 0$), then $c$ is a global minimizer of $f$.
>
> The cube function, $f(x) = x^3$, meets every hypothesis of the ❌ statement at $c = 0$, because both of its one-sided derivatives there are $0$. Yet $f(x) < f(0)$ for every negative $x$, so $0$ is not even a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer). The cube function is not convex, so the ✅ statement does not apply to it. The two statements differ only in the convexity hypothesis. [mds#950](https://github.com/Morrison-Lab/mds/pull/950) adds the ✅ version to the [mathematics prerequisites site](https://morrison-lab.github.io/mds/), with this counterexample in a remark after it. The symbols $f$, $c$, and $x$ are generic, because no shared macro names an arbitrary function or point.

> **NOTE:**
>
> **Example 26 (Titling a remark about graphs with loops)**  
>
> The [theorem on tree paths](https://morrison-lab.github.io/dsc/chapters/trees.html#thm-tree-paths) covers only graphs with no loops. [A remark after it](https://morrison-lab.github.io/dsc/chapters/trees.html#rem-tree-paths-loops) gives the counterexample: a graph with one vertex and one loop.
>
> > ❌ The condition of no loops is needed
> >
> > ✅ A graph with a loop can have unique paths without being a tree
>
> The ❌ title leaves the reader to ask what the condition is needed for. The ✅ title states what the counterexample shows, so it makes sense in a list of titles.

No check can tell that a statement is missing a hypothesis, or that a title leaves out what the hypothesis is for, so these stay writing rules that review enforces.

# 15 Rules that other chapters cover

[Table 1](#tbl-knuth-elsewhere) lists the course’s other rules and where this book discusses them.

| Rule | Where it appears |
|----|----|
| Define every variable when you introduce it | [Defining terms](../chapters/defining-terms.llms.md#guidelines-for-defining-terms) |
| Use one notation for one quantity, and one quantity for each notation | [Notation for functions and variables](../chapters/functions-variables.llms.md#matching-names-and-notation) |
| Motivate a result before you derive it | [Show why you need a result before you derive it](../chapters/derivations.llms.md#show-why-you-need-a-result-before-you-derive-it) |
| Avoid strings of nouns used as adjectives | [Rewrite noun strings and hidden verbs](../chapters/inclusive-writing.llms.md#rewrite-noun-strings-and-hidden-verbs) |
| Avoid unnecessary jargon | [Minimize unnecessary jargon](../chapters/word-choice.llms.md#minimize-unnecessary-jargon) |
| Keep “this” and “also” out of consecutive sentences | [Keep “this” and “also” out of consecutive sentences](../chapters/word-choice.llms.md#keep-this-and-also-out-of-consecutive-sentences) |
| Write sentences that can be read from left to right without ambiguity | [Avoid garden-path sentences](../chapters/grammar.llms.md#avoid-garden-path-sentences) |
| Use “that” instead of “which” in a [restrictive clause](../chapters/grammar.llms.md#def-restrictive-clause) | [Relative pronouns](../chapters/grammar.llms.md#relative-pronouns) |
| Do not praise your own work | [Tone](../chapters/avoid-cliches.llms.md#tone) |

Table 1: Rules from the course that other chapters of this book cover

Back to top

## References

Clement, John. 1982. “Algebra Word Problem Solutions: Thought Processes Underlying a Common Misconception.” *Journal for Research in Mathematics Education* 13 (1): 16–30. <https://doi.org/10.2307/748434>.

Dobson, Annette J., and Adrian G. Barnett. 2018. *An Introduction to Generalized Linear Models*. 4th ed. CRC Press. <https://doi.org/10.1201/9781315182780>.

Halmos, Paul R. 1970. “How to Write Mathematics.” *L’Enseignement Mathématique* 16. <https://doi.org/10.5169/seals-43857>.

Knuth, Donald E., Tracy Larrabee, and Paul M. Roberts. 1987. *Mathematical Writing*. <https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf>.
