# Writing theorems and proofs

Code

Published

Last modified: 2026-12-31 10:56:29 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A reader uses a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) in two ways: to learn what is true and when, and to support a later step without repeating the argument. This chapter gives the rules for stating a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) so that it stands alone, and for writing a proof that cites the results it needs. The same rules hold for a lemma, a corollary, and a proposition. The [Writing mathematics in sentences](../chapters/mathematical-writing.llms.md) chapter gives the rules for each formula and the sentence around it, and the [Writing derivations](../chapters/derivations.llms.md) chapter gives the rules for the steps.

# 1 Stating a result

These rules cover the title and the statement of a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result).

## 1.1 State a theorem in one short sentence

Halmos advises that “the statement of the theorem should consist of one sentence whenever possible”, and that the sentence be a short one ([Halmos 1970, sec. 10](#ref-halmos1970write)). Put the introductory comments, preliminary definitions and motivation before the statement, and the proof after it. Leave asides out of the statement itself. Halmos says that phrases such as “without loss of generality we may assume …” and “moreover it follows from Theorem 1 that …” do not belong in the statement of a theorem ([Halmos 1970, sec. 10](#ref-halmos1970write)). A reasoning word in a statement (“so”, “because”) is a separate fault, and [Build every unit from smaller atomic units](../chapters/note-units.llms.md#build-every-unit-from-smaller-atomic-units) covers it.

> **NOTE:**
>
> **Example 1 (Moving an aside out of a statement)**  
>
> > ❌ Without loss of generality, let $x > 0$. Moreover, the sequence converges.
> >
> > ✅ If $x > 0$, then the sequence converges.
>
> The ❌ statement is two sentences, and the first one is an aside. The ✅ statement is one implication. If the case $x < 0$ needs the same argument, say so in the proof.

Write the statement of a theorem so that it stands alone. A reader who jumps to the theorem should not need the assumptions in the paragraph before it, so repeat them in the statement.

A statement that lists many hypotheses and many conclusions is too long for one sentence. Halmos says that “a list of eight hypotheses … and a list of six conclusions do not a theorem make; they are a badly expounded theory”, and that the hypotheses “probably describe a general concept that deserves to be isolated, named, and studied” ([Halmos 1970, sec. 10](#ref-halmos1970write)). Name the shared concept in its own definition, and state each conclusion as its own result.

A warn-only check ([gha#1368](https://github.com/Morrison-Lab/gha/pull/1368)) flags “without loss of generality”, “moreover” and “furthermore” on a line that a pull request adds to a theorem statement. No check can measure whether a statement is short or whether its hypotheses form a concept, so the length rule stays a writing rule that review enforces.

## 1.2 Title a result with the sentence it states

The title of a theorem, lemma, proposition, corollary, or conjecture is a declarative sentence that states the result. A reader who scans titles, in a table of contents, a list of results, or a cross-reference, then learns what each result says without opening it. A noun phrase such as “Derivative of the logistic function” names a topic and leaves the reader to look up what the result says about it.

When a result has a customary name, such as “Hoeffding’s inequality” or “the bias-variance decomposition”, put the name first, then a colon, then the sentence. The name lets a reader find the result under the name other sources use, and the sentence says what the result states.

The title may leave out hypotheses that the statement gives, such as “if the step size is small enough”. The statement itself still stands alone, as the [State a theorem in one short sentence](#make-the-statement-stand-alone) section asks. This rule covers results only: a definition’s title names the [term](../chapters/defining-terms.llms.md#def-term) it defines, and an example’s title names what the example does.

> **NOTE:**
>
> **Example 2 (Turning result titles into sentences)**  
>
> These titles come from the [machine learning notes](https://morrison-lab.github.io/lds/).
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

## 1.3 State the title’s sentence again in the statement, in words and in symbols

The statement of a result says what its title says twice more: once in words, as a sentence close to the title’s, and once in full mathematical notation. The sentence in words lets a reader check that the statement is the result the title promises, and the formula is what a reader uses in a calculation or a proof. Put the sentence first, then the formula in a display. The sentence adds the hypotheses the title leaves out, in words and in math. It also names its symbols, so that the formula after it needs no further explanation.

> **NOTE:**
>
> **Example 3 (The logistic derivative in words, then in symbols)**  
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

## 1.4 Name every hypothesis in words

Name every hypothesis of a result in words, and write the condition in math beside the words. The same holds for every condition in a definition. Write “a nonnegative random variable $X$ ($X \ge 0$)” and “a positive number $a$ ($a > 0$)”, not “a random variable $X$ with $X \ge 0$” and “for every $a > 0$”. A reader who meets a result first asks when it applies. A condition written only as an inequality answers that question in symbols, which the reader has to translate before reading on. The word (“nonnegative”, “finite”, “nonzero”) also names a property that the reader can recognize in other results, and look up when it is new. The formula for a condition must follow its words, because it states the condition exactly and gives a proof or a later step the inequality it uses.

> **NOTE:**
>
> **Example 4 (Markov’s inequality with its hypotheses in words)**  
>
> > ❌ Let $X$ be a random variable with $X \ge 0$ and $\E{X} < \infty$. Then for every $a > 0$:
> >
> > $$\Prf{X \ge a} \le \frac{\E{X}}{a}.
> > \tag{1}$$
> >
> > ✅ Let $X$ be a nonnegative random variable ($X \ge 0$) with a finite expected value ($\E{X} < \infty$), and let $a$ be a positive number ($a > 0$). Then the probability that $X$ is at least $a$ is at most $\E{X}$ divided by $a$:
> >
> > $$\Prf{X \ge a} \le \frac{\E{X}}{a}.
> > \tag{2}$$
>
> The ❌ statement gives all three hypotheses as inequalities, so the reader has to translate each one to learn what the result needs: a nonnegative random variable, a finite expected value, and a positive threshold. The ✅ statement names each condition in words, writes the same condition in math beside the words, and says the conclusion in words before the formula.

The check [`check-result-titles`](https://github.com/Morrison-Lab/gha/blob/main/website/reference/check-result-titles.qmd) flags a result statement that gives a hypothesis as an inline inequality right after a word such as “with”, “where”, “if”, “let”, or “for every”. It cannot tell whether a condition is named in words elsewhere in the sentence, and it does not read definitions, so those parts of the rule are applied in review.

## 1.5 State every hypothesis that the result needs

A [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) holds only under its hypotheses. A statement that leaves one out is false, even when every case that its author had in mind meets the missing hypothesis. Before you state a result, look for a counterexample that meets every hypothesis that you wrote. If you find one, a hypothesis is missing: add it to the statement, and give the counterexample in a remark after the result, so the reader sees why the hypothesis is there. Title that remark with a sentence that says what can happen without the hypothesis. A title that says only that the hypothesis is needed does not say [what it is needed for](../chapters/grammar.llms.md#state-what-a-necessity-word-is-for). When an argument applies the result, check that its case meets every hypothesis, and say so where the argument cites the result. A definition is the mirror case: a condition that only a later result needs belongs in that result’s hypotheses, as the [State only the conditions a definition uses](../chapters/defining-terms.llms.md#state-only-the-conditions-a-definition-uses) section says.

> **NOTE:**
>
> **Example 5 (Adding convexity to the one-sided derivative test)**  
>
> > ❌ Let $c$ be a point where both [one-sided derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative)s of $f$ exist. If the [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) is nonpositive ($f'_-(c) \le 0$) and the [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative) is nonnegative ($f'_+(c) \ge 0$), then $c$ is a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $f$.
> >
> > ✅ Let $f$ be a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), and let $c$ be a point where both one-sided derivatives of $f$ exist. If the left-hand derivative is nonpositive ($f'_-(c) \le 0$) and the right-hand derivative is nonnegative ($f'_+(c) \ge 0$), then $c$ is a global minimizer of $f$.
>
> The cube function, $f(x) = x^3$, meets every hypothesis of the ❌ statement at $c = 0$, because both of its one-sided derivatives there are $0$. Yet $f(x) < f(0)$ for every negative $x$, so $0$ is not even a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer). The cube function is not convex, so the ✅ statement does not apply to it. The two statements differ only in the convexity hypothesis. [mds#950](https://github.com/Morrison-Lab/mds/pull/950) adds the ✅ version to the [mathematics prerequisites site](https://morrison-lab.github.io/mds/), with this counterexample in a remark after it. The symbols $f$, $c$, and $x$ are generic, because no shared macro names an arbitrary function or point.

> **NOTE:**
>
> **Example 6 (Titling a remark about graphs with loops)**  
>
> The [theorem on tree paths](https://morrison-lab.github.io/dsc/chapters/trees.html#thm-tree-paths) covers only graphs with no loops. [A remark after it](https://morrison-lab.github.io/dsc/chapters/trees.html#rem-tree-paths-loops) gives the counterexample: a graph with one vertex and one loop.
>
> > ❌ The condition of no loops is needed
> >
> > ✅ A graph with a loop can have unique paths without being a tree
>
> The ❌ title leaves the reader to ask what the condition is needed for. The ✅ title states what the counterexample shows, so it makes sense in a list of titles.

No check can tell that a statement is missing a hypothesis, or that a title leaves out what the hypothesis is for, so these stay writing rules that review enforces.

## 1.6 Use no symbol that the statement does not need

Halmos advises “avoid the use of irrelevant symbols” and states the rule in its showy form as “use no letter only once” ([Halmos 1970, sec. 15](#ref-halmos1970write)). A symbol that appears once, in the sentence that introduces it, adds a name for the reader to hold and nothing to use it for. Delete the symbol, or use it in the statement that needs it.

> **NOTE:**
>
> **Example 7 (Deleting a symbol that nothing refers to)**  
>
> > ❌ Every continuous real-valued [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f$ on a compact space is bounded.
> >
> > ✅ Every continuous real-valued function on a compact space is bounded.
>
> Nothing in the sentence refers to $f$ again, so the symbol contributes nothing to the statement. Halmos gives this sentence as his example ([Halmos 1970, sec. 15](#ref-halmos1970write)).

When you apply a displayed relation to a second object, name the relation or restate it, rather than citing its tag. Halmos calls “$g$ also satisfies (\*)” “logical and alphabetical nonsense” and advises “(\*) remains satisfied if $f$ is replaced by $g$”, or, better, giving the relation a name ([Halmos 1970, sec. 15](#ref-halmos1970write)). A named relation also lets the reader find it without hunting for a tag.

> **NOTE:**
>
> **Example 8 (Naming the relation instead of tagging it)**  
>
> > ❌ The [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) satisfies Equation 3, which says that the [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator)’s expected value equals the parameter. The sample [variance](../chapters/defining-terms.llms.md#def-variance-expression-and-prose) also satisfies Equation 3.
> >
> > ✅ The sample mean is an unbiased estimator of the [population](../chapters/defining-terms.llms.md#def-population) mean. The sample variance is an unbiased estimator of the population variance.
>
> In the ❌ version, “also satisfies Equation 3” is a statement about a different parameter, and the equation says nothing about which parameter. The ✅ version names the property, “unbiased”, and states each parameter.

Halmos also says this rule “is sometimes better to break than to obey”: a symbol that you introduce so that a later sentence in the same paragraph can use it is not superfluous. No check can tell a symbol that a later sentence uses from one that it never uses, because “later” can span pages, so this stays a writing rule that review enforces.

## 1.7 Repeat the wording of parallel results, then point out the difference

When a later result treats a parallel or more general case, Halmos advises that “it is a big help to the reader if you use the same words in the same order for as long as possible, and then, with a proper roll of drums, emphasize the difference” ([Halmos 1970, sec. 11](#ref-halmos1970write)). He adds that listing the shared conditions and dropping one is not enough; say which condition changed ([Halmos 1970, sec. 11](#ref-halmos1970write)).

> **NOTE:**
>
> **Example 9 (Defining the lasso in the words of the ridge definition)**  
>
> > ❌ The ridge estimate minimizes the [residual sum of squares](../chapters/defining-terms.llms.md#def-rss) plus a penalty on the size of the coefficients, which is the sum of their squares. The lasso estimate is the vector of coefficients with the smallest penalized fit, where the penalty adds up the absolute values.
> >
> > ✅ The ridge estimate minimizes the residual sum of squares plus a penalty equal to the sum of the squared coefficients. The lasso estimate minimizes the residual sum of squares plus a penalty equal to the sum of the absolute values of the coefficients. The two definitions differ only in the penalty.
>
> The ❌ pair varies every phrase, so the reader must compare them clause by clause to find that only the penalty differs. The ✅ pair repeats the shared words and ends by naming the one change.

Rewording is for the places where the meaning differs. Do not repeat a result for the sake of repetition; [reuse one written version of each result](../chapters/note-units.llms.md#reuse-one-written-version-of-each-result) covers that case.

No check can decide that two results are parallel, so this stays a writing rule that review enforces.

# 2 Proving and citing results

These rules cover how to choose, open, and repair a proof, and what the proof may cite.

## 2.1 Choose the proof that fits the claim

Do not use proof by contradiction where a direct proof will do. A worked example in the notes of a Stanford course on mathematical writing proves a lemma both ways ([Knuth et al. 1987](#ref-knuth1987mathematical)). The direct proof is shorter, and it does not assume that the entries are integers or restate their ordering.

## 2.2 State a proof’s main idea first

Before you write a [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof), write its main idea in one sentence: the fact from which the rest of the proof follows by standard steps. Then open the proof with that sentence, so that the reader learns why the [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) is true as well as that it is true. Lamport puts a sketch of the steps before his example proof for a similar reason: the sketch “serves as a ‘road map’ to the proof, helping the reader understand intuitively why the proof works” ([Lamport 1993, 3](#ref-lamport1993proof)).

- **State the fact itself.** Write “If a variable equals a number, then the variable is also at least that number”, not “The idea of this proof is to simplify the [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression)”.
- **Build the shortest complete proof from the idea.** Ask whether that sentence and one display already prove the result. Add another step only when you can name the reader’s question that the step answers. Knuth gave his students a similar goal when he asked them to simplify a proof: “Try to recast the proof so that the idea of the proof remains the same, but the proof gets shorter” ([Knuth et al. 1987, 42](#ref-knuth1987mathematical)). A short proof still shows each operation that it does, as the [One operation per step](../chapters/derivations.llms.md#one-operation-per-step) section asks.
- **Give each idea its own place.** When a proof needs two ideas, open each part of the proof with the idea that the part uses. If another argument could use one of the parts, [state that part as a result of its own](#cite-each-reusable-step-as-its-own-result).
- **Keep the idea when you repair the proof.** Before you repair a proof, write the main idea of the old version in one sentence. Then change only the step that fails. If the idea itself fails, tell your coauthors why before you replace it. After you replace it, compare the whole old proof with the new one, and tell your coauthors what you left out, such as the name of a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem).

A proof that only cites a solution or another result needs no such sentence. When a proof cites the solution of its own exercise, open that solution with the main idea instead.

> **NOTE:**
>
> **Example 10 (Opening a proof with the fact that makes it work)**  
>
> Let $\Rvar$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), such as the number of the visit at which a patient leaves a study. Let $\rvar$ be a value that $\Rvar$ takes with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). The [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) to prove is that the [discrete-time hazard](https://morrison-lab.github.io/pds/survival-hazard.html#def-discrete-hazard) of $\Rvar$ at $\rvar$, $\condPr{\Rvar = \rvar}{\Rvar \ge \rvar}$, equals $\Prf{\Rvar = \rvar}$ divided by $\Prf{\Rvar \ge \rvar}$.
>
> > ❌ **Proof.** By the definition of [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob), the discrete-time hazard is $\Prf{\Rvar = \rvar, \Rvar \ge \rvar}$ divided by $\Prf{\Rvar \ge \rvar}$. The numerator is a sum over the values $\rvar'$ of $\Rvar$ that are at least $\rvar$:
> >
> > $$\begin{aligned}
> > &\Prf{\Rvar = \rvar, \Rvar \ge \rvar}\\
> > &= \sum_{\rvar' \ge \rvar} \Prf{\Rvar = \rvar, \Rvar = \rvar'}
> > && \text{(additivity)}\\
> > &= \Prf{\Rvar = \rvar, \Rvar = \rvar}\\
> > &\quad + \sum_{\rvar' > \rvar} \Prf{\Rvar = \rvar, \Rvar = \rvar'}
> > && \text{(separate a term)}\\
> > &= \Prf{\Rvar = \rvar, \Rvar = \rvar} + 0
> > && \text{(disjoint events)}\\
> > &= \Prf{\Rvar = \rvar, \Rvar = \rvar}
> > && \text{(adding zero)}\\
> > &= \Prf{\Rvar = \rvar}.
> > && \text{(repeated event)}
> > \end{aligned}
> > \tag{3}$$
> >
> > ✅ **Proof.** If $\Rvar$ equals $\rvar$, then $\Rvar$ is also at least $\rvar$, so the [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) “$\Rvar = \rvar$ and $\Rvar \ge \rvar$” is the event “$\Rvar = \rvar$”. Apply the definition of [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob), and then replace the joint event with the single one:
> >
> > $$\begin{aligned}
> > \condPr{\Rvar = \rvar}{\Rvar \ge \rvar}
> > &= \frac{\Prf{\Rvar = \rvar, \Rvar \ge \rvar}}{\Prf{\Rvar \ge \rvar}}\\
> > &= \frac{\Prf{\Rvar = \rvar}}{\Prf{\Rvar \ge \rvar}}.
> > \end{aligned}
> > \tag{4}$$
>
> Both proofs are correct. The ❌ proof takes five steps to simplify the numerator, and it never says why the numerator is so simple. The ✅ proof says why in its first sentence, and one display finishes it.

> **NOTE:**
>
> **Example 11 (Repairing a proof without replacing its idea)**  
>
> Let $\Rvar$ now be a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv). Suppose that its [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) at $\rvar$, and that the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\Prf{\Rvar \ge \rvar}$ is positive. The [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) to prove is that the [hazard](https://morrison-lab.github.io/pds/survival-hazard.html#def-hazard) of $\Rvar$ at $\rvar$ equals the density at $\rvar$ divided by $\Prf{\Rvar \ge \rvar}$. The hazard is defined with a [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit): take the probability that $\Rvar$ falls in a short [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) that starts at $\rvar$, given $\Rvar \ge \rvar$, divide that probability by the length of the interval, and let that length shrink to zero.
>
> A draft copies the ✅ proof of [Example 10](#exm-proof-main-idea). The display does not give the hazard here, because the [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) “$\Rvar = \rvar$” has probability zero for a continuous random variable.
>
> > ❌ Find the [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) that $\Rvar$ lies beyond the interval, and subtract it from 1. Divide by the length of the interval, and take the limit. The limit is minus the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the [survival function](https://morrison-lab.github.io/pds/survival-hazard.html#def-surv-fn), divided by $\Prf{\Rvar \ge \rvar}$. Minus that derivative is the density.
> >
> > ✅ If $\Rvar$ falls in an interval that starts at $\rvar$, then $\Rvar$ is also at least $\rvar$, so the condition $\Rvar \ge \rvar$ drops out of the numerator of the [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob). Divide by the length of the interval, and take the limit. The probability of the interval, divided by its length, tends to the density. The denominator $\Prf{\Rvar \ge \rvar}$ does not change.
>
> Both revisions prove the result. The ❌ revision no longer says why the numerator is simple, and it adds a subtraction and a derivative that the proof does not need. The ✅ revision keeps the idea and applies it to a new event. It adds only the division and the limit that the definition of the hazard requires.

No check can tell what the main idea of a proof is, so this rule stays a writing rule that review enforces.

## 2.3 Cite results, not solutions

A proof, or any derivation that supports a result, never cites a solution to an exercise. A solution answers an exercise for the reader who attempted the exercise, so the solution is not a result that other arguments can build on. Follow each solution that contains a reusable result with a result div (a theorem, lemma, corollary or proposition) that states the claim. The test is whether the solution contains a result that other arguments could use, not whether any later argument currently relies on it. Cite that result div in every argument that uses the claim.

> **NOTE:**
>
> **Example 12 (Citing a result div)**  
>
> > ❌ **Proof.** By Solution 9 and Solution 10, the claim holds.
> >
> > ✅ **Proof.** By Lemma 4 and Lemma 5, the claim holds.
>
> The ❌ version sends the reader to answers that the notes may reorder, hide or drop. The ✅ version cites claims that the notes state, number and keep.

Add an exercise and its solution just before every result div that you add or edit. The exercise does not state the result. It asks the student to find the result, such as “find an expression for the spread of a random variable using its first two moments”, so that the reader discovers the result, and the result div then states what the solution showed. Every later argument cites the result div.

The one exception to the citation rule follows from that pairing: the proof of the result itself may cite the solution of the exercise that asks for that same result. Such a proof does no derivation of its own: it is the one line `By @sol-x.`, with one citation. This is the one place where a proof cites a solution. The [Presenting a derivation](../chapters/defining-terms.llms.md#presenting-a-derivation-exercise-solution-theorem-proof) section describes the exercise, solution, theorem, and proof pattern. When the exercise has several parts, the line may cite each part, as in the line `By @sol-x and @sol-x-part2.`, which ends in a period. A proof with its own steps or display math cites result divs instead.

The `check-solution-citations` workflow in [`Morrison-Lab/gha`](https://github.com/Morrison-Lab/gha) flags a `@sol-` cross-reference inside a proof or result div. It lets a one-line proof with one citation pass. For a one-line proof that cites several parts of the paired solution, the HTML comment `<!-- check-solution-citations: allow -->` on that line tells the workflow to skip that line. Quarto removes the comment from the rendered page. The workflow does not check prose outside proof and result divs, but the rule still applies there.

## 2.4 Cite each reusable step as its own result

Every result div states one result and every solution div answers one exercise, and each does no more. When a proof or a solution needs a step that a reader could use elsewhere, state that step as its own result div, preceded by its exercise and solution, and cite that result div. Never derive the step inline. A solution decomposes the same way: each solution is the smallest argument that answers its exercise, and it cites result divs for the steps that other arguments also use.

> **NOTE:**
>
> **Example 13 (Citing a step instead of deriving it)**  
>
> > ❌ **Proof.** By the chain rule, $\gradwrt{\vcoef}{\resid_i^2} = 2 \resid_i \vfeatmap(\vx_i)$, where $\resid_i$ is the residual and $\vfeatmap(\vx_i)$ the design vector, and summing over $i$ gives the claim.
> >
> > ✅ **Proof.** Lemma 4 gives the gradient of each summand, and Lemma 5 says that the gradient of a sum is the sum of the gradients, so the gradient of the total is the sum of $2 \resid_i \vfeatmap(\vx_i)$ over $i$.
>
> The ❌ proof derives inline the result that Lemma 4 states, so a reader who needs that step elsewhere has nowhere to cite.

No div repeats reasoning that it could cite instead. Two arguments that share a step cite one result div, so a correction to the step is made once.

No check can decide whether a step is reusable, so this rule stays a writing rule that review enforces. The `check-solution-citations` workflow covers only the citation of solutions.

## 2.5 Frame a result as a case of a standard result, and cite it

When a new [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) is a case of a standard one, state it in the standard result’s own words and symbols, and cite that result instead of deriving it again. Name the object that the standard result is about, show that the new object is one, and cite. A reader who knows the standard result recognizes the new one at once, and a step that cites a checked result does not need checking again. The cited result may live on a prerequisite site: a course on prediction can cite the statistics notes for a fact about [estimators](https://morrison-lab.github.io/sds/estimation.html#def-estimator).

> **NOTE:**
>
> **Example 14 (Splitting a prediction’s expected squared estimation error through an estimator’s mean squared error)**  
>
> > ❌ The proof adds and subtracts the average fit inside the square, expands it, and shows that each cross term has expected value zero.
> >
> > ✅ The prediction $\predvalf{\predvar}$ is a one-dimensional [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) of the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) mean $\truemeanf{\predvar}$, and its expected squared estimation error $\ESEE{\predvalf{\predvar}}$ is its [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) as that estimator. So the [mean squared error decomposition](https://morrison-lab.github.io/sds/estimation.html#thm-mse-bias-variance) splits that estimation error into the squared [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias) plus the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the prediction.
>
> The ❌ proof derives a second time what the statistics notes already prove for every estimator. The ✅ proof frames the prediction as an estimator, so the split is one citation. As of 2026-12-01, the machine learning notes take each route once. The proof of their [theorem that splits off the noise variance](https://morrison-lab.github.io/lds/chapters/bias-variance.html#thm-bias-variance-split-noise) is one citation of the statistics notes, the ✅ route. The proof of their [theorem that splits the expected squared estimation error](https://morrison-lab.github.io/lds/chapters/bias-variance.html#thm-bias-variance-split-bias) derives the split again, the ❌ route that this rule replaces.

Deciding that two results are cases of one takes the meaning of both, so no check can enforce this rule, and review does.

Back to top

## References

Halmos, Paul R. 1970. “How to Write Mathematics.” *L’Enseignement Mathématique* 16. <https://doi.org/10.5169/seals-43857>.

Knuth, Donald E., Tracy Larrabee, and Paul M. Roberts. 1987. *Mathematical Writing*. <https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf>.

Lamport, Leslie. 1993. *How to Write a Proof*. Research Report No. 94. Digital Equipment Corporation, Systems Research Center. <https://www.microsoft.com/en-us/research/publication/how-to-write-a-proof/>.
