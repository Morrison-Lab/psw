# Mathematical notation

Code

Published

Last modified: 2026-12-25 07:07:29 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. Anthropic’s AI model Claude drafted later revisions and additions. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

Notation is part of your prose, and readers parse it the same way they parse a sentence. This chapter collects notational habits that make quantitative writing easier to read.

# 1 Writing relations and derivation steps

## 1.1 Avoiding double inequalities

> **NOTE:**
>
> **Definition 1 (Double inequality (chained inequality))** A **double inequality** (or **chained inequality**) places one quantity between two others, as in $a < x < b$.

Prefer interval notation instead: $x \in (a, b)$.

Interval notation is easier to read for three reasons:

- It states one relation instead of two, so the reader parses a single claim rather than combining a pair of them.
- It names the set you actually mean, so the same expression can be reused as a [domain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-domain), a constraint, or the argument of a quantifier.
- It marks inclusive and exclusive endpoints with brackets and parentheses, which are easier to distinguish at a glance than $\le$ and $<$.

> **NOTE:**
>
> **Example 1 (Rewriting a double inequality)**  
>
> > ❌ Suppose $0 \le p \le 1$ and $0 < \sigma < \infty$.
> >
> > ✅ Suppose $p \in [0, 1]$ and $\sigma \in (0, \infty)$.
>
> The rewrite makes the two constraints look alike, so the reader can compare them directly instead of checking four inequality symbols.

The same guidance applies to prose: write “for $x \in (0, 1)$” rather than “for $x$ between 0 and 1, exclusive”.

## 1.2 Constraining a complicated middle term

Interval notation works best when the quantity being constrained is a single expression. When the middle term is complicated, naming it first keeps the constraint short.

> **NOTE:**
>
> **Example 2 (Naming the middle term)**  
>
> > ❌ $0 < \frac{\hat{\theta} - \theta}{\text{se}(\hat{\theta})} < 1.96$
> >
> > ✅ Let $z = \dfrac{\hat{\theta} - \theta}{\text{se}(\hat{\theta})}$; then $z \in (0, 1.96)$.

Finally, a chain that compares three *different* quantities — for example $\hat{\theta}_1 < \hat{\theta}_2 < \hat{\theta}_3$ — is not a constraint on a single quantity, so interval notation does not apply. Write such comparisons as separate statements ($\hat{\theta}_1 < \hat{\theta}_2$ and $\hat{\theta}_2 < \hat{\theta}_3$) unless the ordering of all three is the point you are making.

## 1.3 Writing a neighborhood as a ball, not an inequality

When a condition says that one point lies near another, write it as membership in a [ball](https://morrison-lab.github.io/vcods/vector-calculus-hessian.html#def-ball): $\vx \in \ball{\vx^*}{\tolin}$, read “$\vx$ is in the ball of radius $\tolin$ around $\vx^*$”. Do not write it as an inequality on the distance between the two points.

Ezra Morrison asked for the rule on 2026-11-20, after rewriting the [local maximizer](https://morrison-lab.github.io/vcods/optimization-optimality.html#def-local-maximizer) definition in vcods:

> should we add a psw principle for writing this type of relationship using balls rather than inequalities?

Ball notation is easier to read for three reasons:

- It says what the condition means, “near $\vx^*$”, instead of a computation that the reader must interpret.
- It names the set, so the same symbol can serve as the set that a [quantifier](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier) runs over, the [domain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-domain) of a function, or a set to compare with another.
- It extends the [double inequality](#def-double-inequality) rule. On the real line, a ball is an open interval, and $x \in \ball{c}{\tolin}$ says the same as $x \in (c - \tolin, c + \tolin)$.

> **NOTE:**
>
> **Example 3 (Rewriting a neighborhood condition)**  
>
> > ❌ $f(\vx^*) \ge f(\vx)$ for every $\vx$ with $\norm{\vx - \vx^*} < \tolin$.
> >
> > ✅ $f(\vx^*) \ge f(\vx)$ for every $\vx \in \ball{\vx^*}{\tolin}$.
>
> The ✅ version quantifies over a set, so the reader sees at once that the condition is about the points near $\vx^*$.

Keep the inequality when the distance itself is the point, as in these cases:

- the [definition of the ball](https://morrison-lab.github.io/vcods/vector-calculus-hessian.html#def-ball);
- the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality);
- a bound on how far an estimate lies from its target;
- a stopping rule for an algorithm.

## 1.4 Writing a minimizer with arg min

Express a minimizer, or a maximizer, with arg min, or arg max. Do not compare it with every other point in an inequality. Then write “$\in$” between the minimizer and the arg min, unless a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) you can cite shows that the minimizer is unique.

The arg min form helps the reader in two ways:

- It names the objective function once, as one [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) the reader can find, and it matches the word “minimizes” in the prose.
- It is a set, so it does not claim that the minimizer exists or is unique. A sentence about “the minimizer” claims both, as the [uniqueness rule](../chapters/referring-to-terms.llms.md#the-claims-uniqueness) says.

> **NOTE:**
>
> **Example 4 (Writing a least squares solution)**  
>
> With [outcome vector](https://morrison-lab.github.io/sds/model-validation.html#def-outcome-vector) $\vy$, [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) $\design$, coefficient estimate $\evcoef$, and coefficient vector $\vcoef$:
>
> > ❌ $\evcoef$ satisfies $\normsq{\vy - \design\evcoef} \le \normsq{\vy - \design\vcoef}$ for every $\vcoef$.
> >
> > ❌ $\evcoef := \amin_{\vcoef} \normsq{\vy - \design\vcoef}$, as if $\design$ had a unique solution.
> >
> > ✅ $\evcoef \in \amin_{\vcoef} \normsq{\vy - \design\vcoef}$, so $\evcoef$ is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the sum of the squares of the entries of $\vy - \design\vcoef$.
>
> The first ❌ version repeats the objective function on both sides of an inequality. The second ❌ version treats a set as a single value, which is wrong when the columns of the design matrix $\design$ are linearly dependent, since then many values of $\vcoef$ give the same minimum.

Put “$:=$” or “$=$” before arg min only where a cited result shows that the arg min has exactly one element, and link that result. Otherwise write “a minimizer”, not “the minimizer”.

Keep the inequality in the definition of a minimizer, and in the definition of arg min itself, as in the definition of a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), since arg min is built from that inequality.

## 1.5 Parenthesizing to show precedence

> **NOTE:**
>
> **Definition 2 (Operator precedence)** **Operator precedence** is the convention that decides which operator in an unparenthesized expression applies first, as when $2 + 3 \cdot 4$ means $2 + (3 \cdot 4)$.

Write parentheses that make [operator precedence](#def-operator-precedence) explicit, rather than leaving the reader to recall the convention. A reader who is still learning the notation may not know whether $\lor$ binds more tightly than $\in$, and a reader who knows the convention still has to stop and apply it. Parentheses answer the question on the page.

Two cases come up most often:

- **A relation beside a connective.** Parenthesize each comparison or membership that is an operand of a [logical connective](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-logical-connective) such as $\land$, $\lor$, $\Rightarrow$, or $\Leftrightarrow$.
- **Two kinds of connective together.** Parenthesize whenever two different connectives share one level. Also parenthesize a repeated [implication](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implies) or a repeated [biconditional](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff), because readers do not share a convention for how a chain of them groups, and the two groupings of a chained implication are different propositions. A repeated $\land$ or a repeated $\lor$ needs no parentheses, because every grouping of it has the same meaning.

> **NOTE:**
>
> **Example 5 (Parenthesizing relations beside a connective)**  
>
> > ❌ $\set{x : x \in A \lor x \in B}$
> >
> > ✅ $\set{x : (x \in A) \lor (x \in B)}$
>
> > ❌ $x > 0 \Rightarrow x^2 > 0$
> >
> > ✅ $(x > 0) \Rightarrow (x^2 > 0)$

> **NOTE:**
>
> **Example 6 (Parenthesizing two kinds of connective)**  
>
> > ❌ $P \land Q \lor R$
> >
> > ✅ $(P \land Q) \lor R$

A separator already ends an operand, so it needs no parentheses of its own. The separators are the colon of a [set builder](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set-builder), the comma that ends a [quantifier](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier), as in $\forall x \in A, P(x)$, and a definition sign.

The `check-precedence-parens` check, which [gha#2118](https://github.com/Morrison-Lab/gha/pull/2118) adds to gha, fails a pull request that adds math breaking either rule. Mark a line that shows an ungrouped form on purpose, such as an exercise that asks which grouping is meant, with `<!-- check-precedence-parens: allow -->`.

## 1.6 One operation per step

Write a derivation so that each displayed line does exactly one thing to the line before it: apply one rule, substitute one result, or simplify one piece. Give each line its own justification.

Combining steps saves the writer a line and costs every reader a calculation. A reader who cannot see how one line follows from the last has to redo the missing work on scratch paper, or take the step on trust. Either way, an error hidden inside a combined step is harder for the reader, or a reviewer, to catch. The advice on [“Trivial” and “trivially”](../chapters/citations-evidence.llms.md#trivial-and-trivially) says to write out a step that takes only a line; this section applies that advice to the layout of a displayed derivation.

> **NOTE:**
>
> **Example 7 (Splitting a combined step)**  
>
> Suppose a derivation has reached $-2 \sumin \paren{\outvari - \intcoef - \coef{\predvar} \predvari}$.
>
> > ❌ $$\begin{aligned}
> > &{-2} \sumin \paren{\outvari
> > - \intcoef - \coef{\predvar} \predvari}\\
> > &= -2 \paren{\nobs \outbar - \nobs \intcoef - \coef{\predvar} \nobs \predbar}
> > \end{aligned}
> > \tag{1}$$
> >
> > ✅ $$\begin{aligned}
> > &{-2} \sumin \paren{\outvari
> > - \intcoef - \coef{\predvar} \predvari}\\
> > &= -2 \paren{\sumin \outvari - \sumin \intcoef - \sumin \coef{\predvar} \predvari}
> > && \text{(distribute the sum over the terms)}\\
> > &= -2 \paren{\sumin \outvari - \nobs \intcoef - \sumin \coef{\predvar} \predvari}
> > && \text{(sum of a constant)}\\
> > &= -2 \paren{\sumin \outvari - \nobs \intcoef - \coef{\predvar} \sumin \predvari}
> > && \text{(factor the constant out of the sum)}\\
> > &= -2 \paren{\nobs \outbar - \nobs \intcoef - \coef{\predvar} \sumin \predvari}
> > && \text{(}\sumin \outvari = \nobs \outbar\text{)}\\
> > &= -2 \paren{\nobs \outbar - \nobs \intcoef - \coef{\predvar} \nobs \predbar}
> > && \text{(}\sumin \predvari = \nobs \predbar\text{)}
> > \end{aligned}
> > \tag{2}$$
>
> The ❌ version does five operations in one line: it distributes the sum over the terms, sums a constant, factors a constant out of a sum, substitutes $\nobs \outbar$, and substitutes $\nobs \predbar$. The ✅ version gives each of the five its own line.

Common ways to combine steps without noticing:

- substituting a definition and then applying a rule to it (see [Applying a definition is a step](#applying-a-definition-is-a-step));
- applying the rule for the derivative of a sum and the chain rule in the same line;
- substituting a result and then simplifying it;
- multiplying constants and factoring them out of a sum;
- expanding a product and collecting like terms;
- canceling $a$ in $a + (b - a)$ removes the parentheses ($a + b - a$), reorders the terms ($b + a - a$), groups the two that cancel ($b + (a - a)$), replaces $a - a$ with $0$ ($b + 0$), and drops the $+ 0$;
- canceling $n$ in $n \cdot \frac{b}{n}$ rewrites the division as multiplication by a reciprocal ($n \cdot (b \cdot \frac{1}{n})$), removes the parentheses ($n \cdot b \cdot \frac{1}{n}$), reorders the factors ($b \cdot n \cdot \frac{1}{n}$), groups the two that cancel ($b \cdot (n \cdot \frac{1}{n})$), replaces $n \cdot \frac{1}{n}$ with $1$ ($b \cdot 1$), and drops the $\cdot 1$;
- writing “setting this to zero and dividing by $-2n$ gives”, which hides two operations in a sentence.

#### Name a step by its standard rule

Justify a line with the standard name of the rule it applies, not an informal description of what it does to the symbols. Write “distribute the sum over the terms” rather than “split the sum”, and “factor the constant out of the sum” rather than “pull out the constant”. A standard name tells the reader which rule to check the line against; an informal one only describes the change.

#### Applying a definition is a step

Replacing a named quantity with its definition is one of the most important steps in a derivation. This replacement applies the general rules to the specific problem, so never skip it or merge it into the next step. Give it its own line, justified as “definition of …”. The same holds for a result from an earlier part of the same problem: substitute it on its own line, and cite the part.

> **NOTE:**
>
> **Example 8 (Applying the definition of a vector before differentiating it)** Suppose the prediction error vector is defined as $\tilde{e} = \Phi \tilde{\beta} - \tilde{y}$, and a derivation needs its derivative with respect to $\tilde{\beta}$.
>
> > ❌ $$\begin{aligned}
> > \frac{\partial}{\partial \tilde{\beta}} \tilde{e}
> > &= \frac{\partial}{\partial \tilde{\beta}} (\Phi \tilde{\beta})
> > - \frac{\partial}{\partial \tilde{\beta}} \tilde{y}
> > && \text{(derivative of a difference)}
> > \end{aligned}$$
> >
> > ✅ $$\begin{aligned}
> > \frac{\partial}{\partial \tilde{\beta}} \tilde{e}
> > &= \frac{\partial}{\partial \tilde{\beta}} (\Phi \tilde{\beta} - \tilde{y})
> > && \text{(definition of } \tilde{e} \text{)}\\
> > &= \frac{\partial}{\partial \tilde{\beta}} (\Phi \tilde{\beta})
> > - \frac{\partial}{\partial \tilde{\beta}} \tilde{y}
> > && \text{(derivative of a difference)}
> > \end{aligned}$$
>
> The ❌ version applies the definition of $\tilde{e}$ and the rule for a difference in one line, and its justification names only the rule. The ✅ version shows the definition on its own line.

#### Link each reason inside the math

When a step’s justification names a definition or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), link the justification itself, inside the math, as in `\href{url}{\text{linearity of expectation}}`. Do not also list the reasons in a sentence before or after the display: the reader then meets each reason once, at the step that uses it, and one list cannot drift out of step with the other.

> **NOTE:**
>
> **Example 9 (Linking a step’s reason in the display)**  
>
> Suppose a [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation) needs $\E{aX + b}$ for a constant $a$ and a constant $b$.
>
> > ❌ The first two steps use linearity of expectation, and the third uses the expectation of a constant. $$\begin{aligned}
> > \E{aX + b}
> > &= \E{aX} + \E{b} && \text{(linearity)}\\
> > &= a \E{X} + \E{b} && \text{(linearity)}\\
> > &= a \E{X} + b && \text{(constant)}
> > \end{aligned}
> > \tag{3}$$
>
> > ✅ $$\begin{aligned}
> > \E{aX + b}
> > &= \E{aX} + \E{b}
> > && \href{https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation}{\text{linearity of expectation}}\\
> > &= a \E{X} + \E{b}
> > && \href{https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation}{\text{linearity of expectation}}\\
> > &= a \E{X} + b
> > && \href{https://en.wikipedia.org/wiki/Expected_value}{\text{expectation of a constant}}
> > \end{aligned}
> > \tag{4}$$
>
> The ❌ version states each reason in the sentence and again in the display. The ✅ version states each reason once, as a link at its step.

A bare `#` in the link target works in HTML output. In PDF output, a target inside a theorem or proof box needs `\#`, so a notes repository with PDF output escapes it in a filter before using a fragment link.

#### Have a checker read every step

In a notes repository, have a machine check every step of a displayed [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation), as well as a reviewer. Write the derivation as an `aligned` chain of `&=` rows. End each row with `&&` and its justification in `\text{...}`, linked with `\href` where the justification names a definition or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result). List the display in a `<subfile>.derivations.yml` file beside its subfile. Then [`check-derivations`](https://morrison-lab.github.io/gha/reference/check-derivations.html) checks that each row follows from the row before it by the rules its justification names and plain algebra alone, and that every row is true under a simulated model. When the check reports a step that does not follow, fix the step or name the rule that the step needs. Never add a rule broader than the step’s citation to make the step pass. A reviewer still confirms that each justification matches the source it cites, because the check trusts the rule that a justification names.

#### Using a fact the reader has not seen

When a step relies on a fact the document has not yet shown, such as deviations from a mean summing to zero, prove that fact first, in its own short derivation or exercise, and cite that proof at the step that uses the fact. Don’t leave the fact as an unexplained justification.

#### Long derivations

Splitting every step makes derivations longer. Keep them readable by breaking them into stages: derive an intermediate result in its own block, then plug that result back into the main derivation. Naming a part of an expression that recurs in every line, such as letting $d_i$ denote $(y_i - \bar{y}) - \beta_x (x_i - \bar{x})$, can also keep each line short.

##### Show why you need a result before you derive it

Derive an intermediate result only after the main derivation has shown that it needs that result. For example, to differentiate a composite [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function):

1.  Start the main derivation, and apply the chain rule. The result is a product of an inner and an outer derivative, not yet known.
2.  Pause the main derivation, and derive the inner derivative in its own block.
3.  Derive the outer derivative in its own block.
4.  Return to the main derivation, and substitute both results.

A reader who encounters the inner derivative first does not yet know what it is for.

##### Color where a result is used

Give each intermediate result a text color, and use the same color wherever that result appears:

- in the line where a later step needs it, as a placeholder;
- in the line of its own derivation where it is found;
- in each line where it is substituted back in.

State the color key in words at the start of the derivation, so the derivation is still readable without color, for example in grayscale print or for readers who do not see color differences. Use `\textcolor{name}{...}`, which renders in HTML (MathJax) and in PDF.

> **NOTE:**
>
> **Example 10 (Coloring the two factors of a chain rule)** Writing the mean squared error as $\frac{1}{n} \tilde{e} \cdot \tilde{e}$, with $\tilde{e} = \Phi \tilde{\beta} - \tilde{y}$, the chain rule gives
>
> $$\frac{\partial}{\partial \tilde{\beta}} \text{MSE}(\tilde{\beta})
> = \textcolor{blue}{\left(\frac{\partial}{\partial \tilde{\beta}} \tilde{e}\right)}
>   \textcolor{red}{\left(\frac{\partial}{\partial \tilde{e}} \frac{1}{n} \tilde{e} \cdot \tilde{e}\right)}.$$
>
> Separate blocks then find $\textcolor{blue}{\frac{\partial}{\partial \tilde{\beta}} \tilde{e}} = \textcolor{blue}{\Phi^\top}$ and $\textcolor{red}{\frac{\partial}{\partial \tilde{e}} \frac{1}{n} \tilde{e} \cdot \tilde{e}} = \textcolor{red}{\frac{2}{n} \tilde{e}}$, and the main derivation resumes with $\textcolor{blue}{\Phi^\top} \textcolor{red}{\left(\frac{2}{n} \tilde{e}\right)}$. The colors show at a glance which block each factor came from.

## 1.7 One equals sign per line

Put at most one equals sign on each line of math. When a result takes two or more equalities, write them as an aligned display, with one equality per row, each row starting with `&=`.

A chain such as $a = b = c$ on one line asks the reader to find where each step starts and ends, and to check every step at once. An aligned display puts each step on its own row, so the reader can check one row at a time, and the left-hand side, written once, stays visible above the rows that rewrite it. The rows also leave room for a justification at the end of each step, as [One operation per step](../chapters/notation.llms.md#one-operation-per-step) asks.

> **NOTE:**
>
> **Example 11 (Splitting a chain into rows)**  
>
> > ❌ $$\hat{B} = \arg\min_B \|Y - X B\|_F^2 = \arg\min_B \sum_{k=1}^C \|Y_{*,k} - X B_{*,k}\|^2$$
> >
> > ✅ $$\begin{aligned}
> > \hat{B}
> > &= \arg\min_B \|Y - X B\|_F^2 \\
> > &= \arg\min_B \sum_{k=1}^C \|Y_{*,k} - X B_{*,k}\|^2
> > \end{aligned}$$
>
> The ❌ version makes the reader find the second equals sign in a long line before they can compare the two expressions. The ✅ version sets the two expressions one above the other, starting at the same place.

The rule applies wherever an equals sign appears:

- **Inside an aligned display.** A row such as `&= b = c` is still a chain; split it into two rows.
- **In running text.** An inline chain such as ❌ $\bar{x} = \frac{6}{3} = 2$ becomes an aligned display, or two statements in the sentence.
- **For a statement that several quantities are equal.** Write ✅ $H_0\colon \beta_j = 0$ for every $j \in \{1, \ldots, p\}$ rather than ❌ $H_0\colon \beta_1 = \beta_2 = \cdots = \beta_p = 0$, so that each claim is a single equality.

Separate equations set side by side, such as $x = 1, \quad y = 2$, each have one equals sign, so they are not chains. They still read more easily as separate rows, or as separate statements in the text. Two of them may stay in a sentence. Three or more listed one after another in a sentence, in math or in code spans, go in a display, one equation on each row. When each equation rewrites the result of the one before, write the run as one aligned chain, so the reader sees the steps and the result together. Use a bullet list instead only when each equation needs words of its own, such as a case label or a reason.

> **NOTE:**
>
> **Example 12 (Setting a run of equations as a display)**  
>
> > ❌ The calls are $\operatorname{p}(3, 4) = 3 \cdot \operatorname{p}(3, 3)$, $\operatorname{p}(3, 3) = 3 \cdot \operatorname{p}(3, 2)$, $\operatorname{p}(3, 2) = 3 \cdot \operatorname{p}(3, 1)$, $\operatorname{p}(3, 1) = 3 \cdot \operatorname{p}(3, 0)$, and $\operatorname{p}(3, 0) = 1$. So $\operatorname{p}(3, 4) = 3 \cdot 3 \cdot 3 \cdot 3 \cdot 1 = 81$.
> >
> > ✅ Each call multiplies by 3, until $\operatorname{p}(3, 0) = 1$:
> >
> > $$\begin{aligned}
> > \operatorname{p}(3, 4)
> > &= 3 \cdot \operatorname{p}(3, 3) \\
> > &= 3 \cdot 3 \cdot \operatorname{p}(3, 2) \\
> > &= 3 \cdot 3 \cdot 3 \cdot \operatorname{p}(3, 1) \\
> > &= 3 \cdot 3 \cdot 3 \cdot 3 \cdot \operatorname{p}(3, 0) \\
> > &= 3 \cdot 3 \cdot 3 \cdot 3 \cdot 1 \\
> > &= 81
> > \end{aligned}
> > \tag{5}$$
>
> The ❌ version makes the reader find where each equation ends, then gathers the factors again in the last sentence to reach 81. The ✅ version lines up the equals signs, so each row can be checked against the row above it, and the last row is the result.

# 2 Writing functions, variables, and their names

## 2.1 Functions and their values

A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) and its value at a point are different objects. In $\mu_i = \mu(x_i)$, $\mu$ is a function, and $\mu(x_i)$ is a number: the value of $\mu$ at $x_i$. Written with its placeholder argument, $\mu(x)$ already denotes a value, so “the value of $\mu(x)$ at $x_i$” names a value of a value. Either drop the placeholder and write “the value of $\mu$ at $x_i$”, or keep the placeholder and name the substitution: “$\mu(x)$ evaluated at $x_i$”.

> **NOTE:**
>
> **Example 13 (Saying where a function is evaluated)**  
>
> > ❌ Each outcome is centered on the value of a mean function $\mu(x)$ at its own covariate values.
> >
> > ✅ Each outcome is centered on a mean function $\mu(x)$ evaluated at that outcome’s covariate values.
>
> > ❌ the value of the density $f(x)$ at 0
> >
> > ✅ the value of $f$ at 0, or $f(0)$
>
> > ❌ the likelihood $L(\theta)$ at $\hat{\theta}$
> >
> > ✅ $L(\theta)$ evaluated at $\hat{\theta}$, or $L(\hat{\theta})$
>
> In each ❌ version, “the value of” or “at” sits next to a placeholder argument, so the reader has to decide whether $\mu(x)$, $f(x)$ or $L(\theta)$ means the function or one of its values. The first ❌ version also has an ambiguous “its”: the nearest candidate is the mean function, not the outcome.

Use the notation to match:

- Denote the function itself by $\mu$, or call it “the mean function”.
- Include a placeholder argument, as in $\mu(x)$, where you introduce or define the function, to show what its argument is, as in “a mean function $\mu(x)$” or $\mu(x) := \beta_0 + \beta_x x$, and say “evaluated at” when you substitute a point into it.
- Denote a value by $\mu(x_i)$, or call it “the value of $\mu$ at $x_i$”.

Show the argument on both sides of an equation between values (Ezra, 2026-12-02, reviewing lds#3538). When one side of an equation depends on an input $\predvar$, write every value on the other side that also depends on $\predvar$ with its argument, so the reader sees that the two sides are about the same input. The same holds in each line of a proof of that equation, and in a sentence that says which input a value is at, such as “the prediction at $\predvar$”. A value whose input nothing in the equation or sentence names may drop its argument.

> **NOTE:**
>
> **Example 14 (Showing the input on both sides)**  
>
> > ❌ $\bias{\predval} = \avgfitf{\predvar} - \truemeanf{\predvar}$
> >
> > ✅ $\bias{\predvalf{\predvar}} = \avgfitf{\predvar} - \truemeanf{\predvar}$
>
> The right side of the ❌ equation depends on $\predvar$, and the left side does not say which input its prediction is at, so the reader cannot tell that both sides are about the same input.

> **NOTE:**
>
> **Definition 3 (Fitted value)** The **fitted value** of observation $i$ is the value that a fitted model predicts at that observation’s input. In machine learning notes, where the fitted prediction [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is $h$, it is $\hat{y}_i = h(x_i)$.

Define the [fitted value](#def-fitted-value) once, then print $\hat{y}_i$, not $h(x_i)$, wherever it appears in a loss, a residual or a risk sum. Keep $h(x)$ where $h$ itself is the subject, as in “the linear function $h(x) = \beta_0 + \beta_x x$”, and where the output is not a prediction of $y_i$, such as the decision score of a support vector machine or a vector of class probabilities.

In the source, a document that uses the shared macros writes the fitted value with the macro for a predicted outcome, `\eoutvar` (see [Using shared macros](#using-shared-macros)), and a document without them may write `\hat{y}`.

## 2.2 Types of functions and procedures

Name the type of every [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) and procedure when you define it:

- the set it takes its argument from (its [domain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-domain))
- the set its values lie in (its [codomain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-codomain))
- for each input and output, what kind of mathematical object it is

Say “function”. Do not say “rule”, and do not use the noun “map” for a function.

Name the domain and codomain twice: in words, with “from” and “to”, and in the arrow notation $f\colon A \to B$, as in “Let $f, g\colon \posints \to \reals$ be functions from the positive integers to the real numbers”. The words tell a reader who does not yet read the arrow notation what the two sets are, and the arrow gives the symbols that later formulas use. Keep the verb “maps” for what the function does to each element, as in “$f$ maps each $a \in A$ to $f(a)$”, because “maps” names the element-to-value step in the [definition of a function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). A phrase that uses “mapping” to name the two sets reads as a statement about elements, so the reader must work out that it names two sets. The textbook *Mathematics for Computer Science* ([Lehman et al. 2015](#ref-lehman2015mathematics)) uses the same split: it writes “function from $A$ to $B$” for the two sets, and “the function mapping each ear to its owner” for the elements.

A procedure that takes several inputs is a function of all of them, so list each input with its type. When an output is itself a function, say so and give its domain and codomain too.

A function’s argument is not part of what specifies the function. Give the argument in the definition, as the domain, and list only the other inputs as what specifies the function.

> **NOTE:**
>
> **Example 15 (Typing a procedure)**  
>
> > ❌ A fitting procedure is a rule that takes data and produces a prediction.
> >
> > ✅ A fitting procedure is a function from data sets to fitted models. A fitted model is a function from covariate values to predicted outcomes.
>
> The ❌ version leaves four types unsaid. “Rule” does not say that the procedure is a function. “Data” does not say that the input is a data set. “A prediction” is a single predicted outcome, so it does not say that the output is a fitted model. Nor does it say that a fitted model is itself a function, which makes a prediction only when given a covariate value. The ✅ version states each type, so a reader can check that the output of one is an acceptable input to the next.
>
> > ❌ A fitting procedure is specified by the data set it is fitted to, its model family and its objective function.
> >
> > ✅ A fitting procedure is specified by its model family and its objective function. It takes a data set as its argument.
>
> The data set is the argument of the fitting procedure, so it is not one of the inputs that specify the procedure.
>
> > ❌ Let $f$ and $g$ be functions mapping positive integers to real numbers.
> >
> > ✅ Let $f, g\colon \posints \to \reals$ be functions from the positive integers to the real numbers.
>
> The ❌ version uses “mapping”, the verb for elements, to name the two sets. The ✅ version names the [domain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-domain) and [codomain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-codomain) in words, with “from” and “to”, and in arrow notation.

Check each use against the stated types: a function applied to something outside its domain, or a value described with the wrong type, is an error even when the notation looks right.

## 2.3 Random variables and their values

A random variable and a value that it takes are different objects. Before the data are collected, the outcome is a random variable; after, it is a number. Statements about the two have different meanings. Write them with different symbols.

Use a capital letter for the random variable and the matching lowercase letter for a value that it takes:

- $Y$ is the random variable, such as the outcome of a coin flip before the flip;
- $y$ is one value of $Y$, such as 1 after the flip lands heads;
- $Y_i$ is the random variable for the $i$-th observation;
- $y_i$ is that observation’s observed value.

State the convention where you first use the symbols. Keep it in every later section. Do not switch between $Y_i$ and $y_i$ for the same quantity unless the meaning changes from “before the data” to “after the data”.

> **NOTE:**
>
> **Example 16 (Writing a random variable and its value)**  
>
> > ❌ The probability that $y_i$ exceeds 3 is $0.2$.
> >
> > ✅ The probability that $Y_i$ exceeds 3 is $0.2$.
>
> > ❌ The sample mean of the $Y_i$ is 2.4.
> >
> > ✅ The sample mean of the $y_i$ is 2.4.
>
> A probability is a statement about a random variable. The ❌ version of the first pair puts a fixed number where a quantity that can vary belongs. An observed number has no probability of exceeding 3. The second pair has the reverse mistake. A sample mean of 2.4 is a number computed from observed values. The ❌ version attributes it to the random variables. The sample mean of the random variables, $\bar{Y}$, is itself a random variable.

Match the notation to the claim:

- Denote a probability by $\Pr(Y \le y)$, with the random variable on the left of the inequality and the value on the right.
- Denote the mean of a random variable by $\E{Y}$. Never write the mean as $\E{y}$ for an observed value.
- Denote the [variance](../chapters/defining-terms.llms.md#def-variance-expression-and-prose) of a random variable by $\Var{Y}$. Never write the variance as $\Var{y}$ for an observed value.
- Write a statistic computed from observed values with lowercase letters, as in $\bar{y} = \frac{1}{n}\sum_{i=1}^n y_i$, and the same statistic as a random variable with capitals, $\bar{Y} = \frac{1}{n}\sum_{i=1}^n Y_i$. The first is a number, such as 2.4. The second has a sampling distribution.

Name the kind of object in the words, too, not only in the symbol. Call a random variable a “variable”, such as “the output variable $\Outvar$”, and call a number a “value”, such as “the input value $\predvar$” or “the observed value $\outvar$”. Do not say “fix $\predvar$” or “let $\predvar$ be fixed”. It does not say whether $\predvar$ is a variable held constant or a value you chose. Say “choose an input value $\predvar$”, or “take the observed value $\outvar$ as given”.

> **NOTE:**
>
> **Example 17 (Naming a variable and its value in the words)**  
>
> > ❌ Fix an input $\predvar$, and let $\Outvar = \truemeanf{\predvar} + \noise$.
> >
> > ✅ Choose an input value $\predvar$. By the definition of the noise $\noise \eqdef \Outvar - \truemeanf{\predvar}$, the output variable $\Outvar$ equals $\truemeanf{\predvar} + \noise$.
>
> The ❌ version leaves the reader to work out that $\predvar$ is a number you choose and $\Outvar$ is random. The ✅ version names the input as a value and the output as a variable, which is what the symbols say.

Some fields reserve capital letters for matrices, or use the same letter for a random variable and its value. In that case, say so where you introduce the symbols. Add a word that tells the reader which meaning applies, such as “the random variable $Y_i$” or “the observed value $y_i$”.

Say where the randomness comes from. Do not call a dataset or a training set “random” on its own. The word leaves open what is random: the selection of the observations, or the process that produced their values. Say that the data were “[randomly sampled](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-random-sample)” from a [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) or a [data-generating process](https://morrison-lab.github.io/sds/simulation-studies.html#def-data-generating-process), and link each of them to its definition.

> **NOTE:**
>
> **Example 18 (Naming the source of the randomness)**  
>
> > ❌ The model is fit to a random training set.
> >
> > ✅ The model is fit to a training set [randomly sampled](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-random-sample) from a [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population).
>
> > ❌ The simulated dataset is random.
> >
> > ✅ The simulated dataset is randomly sampled from a [data-generating process](https://morrison-lab.github.io/sds/simulation-studies.html#def-data-generating-process).
>
> The ❌ versions do not say what varies from one dataset to the next. The ✅ versions name the source of that variation.

## 2.4 Matching names and notation

A name and its notation must describe the same object. When you name a quantity in words and also show it in symbols, use the symbols that go with that name. A reader who sees the name “dot product” expects to see the notation for a dot product. If the symbols look like a different operation, the reader has to work out whether the name or the symbols is wrong.

When a [term](../chapters/defining-terms.llms.md#def-term)’s name describes a quantity, such as [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) or [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse), show that quantity in the definition’s display, even where a different [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) has the same [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer)s or the same value. When that other expression is the useful one, state the equivalence as a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) after the definition.

Keep the pairing the same everywhere the quantity appears. Notes, assignments, solutions and slides in one course should use one name and one notation for each quantity. When two fields call one idea by different names, choose one name, list the other names where you define the idea, and use only the chosen name afterward (see [Name the synonyms](../chapters/defining-terms.llms.md#guidelines-for-defining-terms)).

> **NOTE:**
>
> **Example 19 (Matching a name to its notation)**  
>
> > ❌ Compute the dot product $\tilde{a}' \tilde{b}$.
> >
> > ✅ Compute the dot product $\tilde{a} \cdot \tilde{b}$.
>
> The ❌ version names a dot product but writes a matrix product with a transpose. The two are equal for column vectors, but the reader sees two names for one quantity. If you want to show that they are equal, say so in a sentence, as in “the dot product $\tilde{a} \cdot \tilde{b}$ equals the matrix product $\tilde{a}' \tilde{b}$”. [Writing dot products](#writing-dot-products) says when to use each form.
>
> In a course that writes regression in statistical notation:
>
> > ❌ Consider the model $h(x) = w x + b$.
> >
> > ✅ Consider the mean function $\mu(x) = \beta_0 + \beta_x x$.
>
> The ❌ version names the same quantity as the rest of the course with a different word and different symbols. A student then has to learn that $h$, $w$ and $b$ are $\mu$, $\beta_x$ and $\beta_0$.
>
> In a definition of the [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) solution, with [outcome vector](https://morrison-lab.github.io/sds/model-validation.html#def-outcome-vector) $\vy$, [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) $\design$, coefficient estimate $\evcoef$, and coefficient vector $\vcoef$:
>
> > ❌ $\evcoef \in \amin_{\vcoef} \norm{\vy - \design\vcoef}$.
> >
> > ✅ $\evcoef \in \amin_{\vcoef} \normsq{\vy - \design\vcoef}$, where $\normsq{\vy - \design\vcoef}$ is the sum of the squares of the entries of $\vy - \design\vcoef$.
>
> The ❌ version has the same [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer)s, but its formula has no square, so the reader cannot see where the name comes from.

Before you release a document that reuses a quantity from another one, search both for its name and its symbols, and make them agree.

## 2.5 Give each quantity its own symbol

Write two different quantities with two different symbols, in every document that uses both (Ezra, on macros#465). When one glyph stands for two quantities, the reader has to work out from the context which one each use means, and a formula that holds for one of them reads as a claim about the other. Choose the second symbol where you define the second quantity, and change the shared macro that prints it, so every page that uses the macro changes at once.

> **NOTE:**
>
> **Example 20 (Writing the noise and an error with different glyphs)**  
>
> > ❌ Let $\varepsilon$ be the noise in the outcome, and let $\varepsilon_i$ be the error of the prediction for observation $i$.
>
> The noise is a property of the [population](../chapters/defining-terms.llms.md#def-population), while a [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) error depends on the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model), but the ❌ version writes both with the same letter. The lab’s macros name the two quantities separately, as `\noise` and `\prederr`, so one edit to the definition of `\prederr` gives every error on every page its own glyph (macros#465 makes that edit).

## 2.6 Label every inline symbol

In prose, write a text label next to every inline math symbol. The label tells the reader what the symbol stands for without making them search for its definition. Put the label before the symbol, as in “the population noise variance, $\sigma^2$”.

> **NOTE:**
>
> **Example 21 (Labeling a symbol in a list of quantities)**  
>
> > ❌ Which of the three quantities (squared bias, variance of $\hat{y}$, $\sigma^2$) can a better prediction method reduce?
> >
> > ✅ Which of the three quantities (the squared bias, the variance of the prediction $\hat{y}$, and the population noise variance $\sigma^2$) can a better prediction method reduce?
>
> In the ❌ version, the reader sees $\sigma^2$ with no word for it. In the ✅ version, each quantity has a label, and the symbol that follows the label confirms which quantity is meant.

## 2.7 Writing a quantity’s argument as what it depends on

Write a quantity’s argument as the object that the quantity is computed from. A property of a [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value), an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator), or a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) takes that object as its argument, even when the object itself depends on a simpler index, such as an input value. The argument then tells the reader what the quantity measures, and the same notation works for any other object of the same kind. The shared macros already follow this rule for an estimator: $\Bias{\hparam}$ denotes its [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias), and $\Var{\hparam}$ denotes its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance). The notation names the estimator, not the sample size, although both quantities can change with the sample size.

> **NOTE:**
>
> **Example 22 (Writing the expected squared error of a prediction)**  
>
> > ❌ The expected squared error at the input value $\predvar$ is $\ESE{\predvar}$.
> >
> > ✅ The expected squared error of the [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) $\predvalf{\predvar}$ at the input value $\predvar$ is $\ESE{\predvalf{\predvar}}$.
>
> The expected squared error averages the squared difference between a new outcome at the input value $\predvar$ and the prediction $\predvalf{\predvar}$. It depends on the prediction, and on the input value through the distribution of the new outcome there. The ❌ notation names only the input value, so it has no way to write the expected squared error of another prediction at the same input value. The ✅ argument $\predvalf{\predvar}$ names both the prediction and the input value, so the same symbol gives the expected squared error of the [population](../chapters/defining-terms.llms.md#def-population) mean at $\predvar$ as $\ESE{\truemeanf{\predvar}}$. As of 2026-12-01, the [bias-variance decomposition theorem](https://morrison-lab.github.io/lds/chapters/bias-variance.html#thm-bias-variance-split-noise) in the machine learning notes writes the ❌ form, while the decomposition’s own split of $\ESE{\predvar}$ already writes the expected squared estimation error with the prediction as its argument, $\ESEE{\predval}$.

# 3 Writing about groups and classes

## 3.1 Defining a group variable from several attributes

“The group of an individual” says that each individual has exactly one group. That reading holds only when the groups partition the [population](../chapters/defining-terms.llms.md#def-population), so that every individual belongs to one group and no individual belongs to two. People belong to several groups at once, such as a race, a sex, and an age band. Some attributes also let one individual have several categories, such as a survey item that lets a respondent mark more than one race. So say which attributes define the groups, and say how the attributes combine:

- **Several attributes**: define the group variable as the combination of the attributes. For race $R$ and sex $S$, let $A = (R, S)$. Each value of $A$ is one cell of the cross-classification of race by sex, and each individual is in exactly one cell. Call each cell a group.
- **An attribute with several categories per individual**: either take the set of categories that an individual has as the value, so that “Black and White” is a cell of its own and the cells stay disjoint, or say that the groups overlap. With overlapping groups, write “a group that the individual belongs to”, not “the group of the individual”, and say that a condition stated for every group compares groups that share members.

A comparison of single attributes can hide a gap between cells. The error rate of a classifier on all women is a weighted average of its error rates on the cells of women, with each cell weighted by its share of the women, so a high error rate in one cell is averaged with lower rates in the other cells. Buolamwini and Gebru ([2018](#ref-buolamwini2018gender)) audited three commercial gender classifiers on faces grouped by skin type and gender. Error rates reached 34.7% for darker-skinned women, and were at most 0.8% for lighter-skinned men.

> **NOTE:**
>
> **Example 23 (Defining the group variable in a fairness criterion)** On 2026-12-03, the definition of [demographic parity](https://morrison-lab.github.io/lds/chapters/fairness.html#def-demographic-parity) in the DATA 571 notes opened with the ❌ line.
>
> > ❌ Let $A$ be the group of a randomly chosen individual, such as the individual’s race.
> >
> > ✅ Let $A$ be the cell of a randomly chosen individual in the cross-classification of race by sex, where the race of an individual who marks several races is the set of races that they mark.
>
> The ❌ version suggests that race alone defines the groups, and that each individual has one race. The ✅ version says what $A$ is a value of, and its “where” clause turns a multi-select race item into one value per individual, so a reader knows that each individual has exactly one value of $A$. A criterion stated for every value of $A$ then compares cells, such as “Black women”, with one another.

## 3.2 Naming covariate groups and outcome classes

A classification problem can have categories in two places: the categories of a [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate), such as the group attribute $A$ of a fairness criterion, and the categories of the outcome $\Outvar$ or of the [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) $\est{\Outvar}$. Name them with different words, and say which word goes with which variable where both first appear. Call a category of the covariate a *group*, and a category of the outcome or the prediction a [*class*](https://morrison-lab.github.io/sds/classification.html#def-class). A sentence that calls both “categories” or both “groups” makes the reader work out which variable each one belongs to.

One attribute can supply both. In the audit of gender classifiers by Buolamwini and Gebru ([2018](#ref-buolamwini2018gender)), gender is the outcome that each classifier predicts, and gender is also half of each skin-type-by-gender group. Then name the variable as well as the word, as in “the group of women” for a value of $A$ and “the predicted class *female*” for a value of $\est{\Outvar}$.

> **NOTE:**
>
> **Example 24 (Naming the categories in demographic parity)** A classifier satisfies [demographic parity](https://morrison-lab.github.io/lds/chapters/fairness.html#def-demographic-parity) when the probability that it predicts $\est{\Outvar} = 1$ is the same for every value of $A$.
>
> > ❌ The classifier predicts category $1$ for the same fraction of every category.
> >
> > ✅ The classifier predicts class $1$ for the same fraction of every group, where a group is a value of $A$ and a class is a value of $\est{\Outvar}$.
>
> In the ❌ version, “category” names a value of $\est{\Outvar}$ the first time and a value of $A$ the second time. The ✅ version gives each its own word, and its “where” clause says which variable each word belongs to. The condition in symbols is
>
> $$\condPr{\est{\Outvar} = 1}{A = a} = \condPr{\est{\Outvar} = 1}{A = b}
> \quad \text{for all groups } a \text{ and } b,
> \tag{6}$$
>
> where $a$ and $b$ are groups, and $1$ is a class.

# 4 Keeping expressions readable

## 4.1 Using shared macros

Write each symbol through a shared macro file, and write the macro everywhere the symbol appears. A group that writes the same quantity in raw LaTeX in one document and with a macro in another ends up with two notations for one quantity. Changing a convention then means editing every document by hand.

Before you write any symbol, search the group’s shared macro file for the concept it names. If a macro names the concept, use it. If none does, add one to the shared file before you use the symbol, so the next document finds it.

> **NOTE:**
>
> **Example 25 (Using a shared macro)** This example compares the source you type, so both versions appear as code.
>
> > ❌ Source: `Let $\beta_1$ be the slope and write the sum as $\sum_{i=1}^n$.`
> >
> > ✅ Source: `Let $\coef{1}$ be the slope and write the sum as $\sumin$.`
>
> The ❌ version writes the slope and the sum in raw LaTeX. The ✅ version names each concept once, in the shared file. When the group changes how it prints a coefficient or a sum, every document that uses the macro changes with it.

The same rule covers these quantities:

- transposes
- hats on estimates
- expectations
- variances
- probabilities
- vectors

A quantity that has a macro keeps the same symbol in every document.

Name a macro for what the symbol means, not for the letter it prints. A macro such as `\vdelta` or `\hbeta` only spells a Greek letter, so it names no concept, and changing the symbol for that concept still means editing every use. Outside a passage that discusses the notation itself, do not write a Greek letter in a math expression, either as a raw command such as `\delta` or inside a letter-named macro such as `\vdelta`. The only exception is a one-off symbol that fits no semantic category, and the rule for Latin letters below says when that applies.

> **NOTE:**
>
> **Example 26 (Naming a macro for its meaning)**  
>
> > ❌ Source: `The error at layer $\ell$ is $\vdelta^{(\ell)}$, and the step size is $\eta$.`
> >
> > ✅ Source: `The error at layer $\ell$ is $\backerr^{(\ell)}$, and the step size is $\learnrate$.`
>
> Both versions print the same symbols. In the ✅ version, a reader of the source sees what each symbol stands for, and a group that changes the symbol for the step size changes one line in the shared file.

A passage about the notation itself, such as a table that lists each symbol and what it means, may write the letters directly.

The same reasoning applies to decorators. A hat, a tilde or a bar says how a symbol is drawn, not what it means. A hat can mark an estimate, a [fitted value](#def-fitted-value) or a Fourier transform, so `\hat` names no concept either. Write the macro that names the role instead, such as `\est{}` for an estimate, and keep `\hat` for passages that discuss the notation itself. New math follows this now; existing hats are converted in separate sweeps.

> **NOTE:**
>
> **Example 27 (Naming a decorator for its meaning)**  
>
> > ❌ Source: `The estimate $\hat{\mean}$ is close to $\mean$.`
> >
> > ✅ Source: `The estimate $\est{\mean}$ is close to $\mean$.`
>
> Both versions print the same hat. If the group later marks estimates some other way, only the definition of `\est` changes.

Font commands follow the same rule. `\mathscr`, `\mathcal`, `\mathbb` and `\mathbf` say how a letter is drawn, not what it stands for, so a raw `\mathbb{R}` or `\mathscr{A}` leaves the reader of the source guessing at the concept and leaves the group editing every use to change the symbol. Write the macro that names the concept. Name the macro for the set, such as `\reals` for the real numbers, not for the font, as `\bbR` would be. A document that reaches for a font command directly has found a concept with no macro yet: add the macro to the shared file, then use it. As with Greek letters, a passage that discusses the notation itself may write the font command directly.

> **NOTE:**
>
> **Example 28 (Naming a set for its meaning)**  
>
> > ❌ Source: `The function maps $\mathbb{R}$ to $\mathbb{R}$.`
> >
> > ✅ Source: `The function maps $\reals$ to $\reals$.`
>
> Both versions print the same symbol. If the group changes how it writes the real numbers, only the definition of `\reals` changes.

The macro for a set picks its font by what the set holds:

- A standard number set, such as the real numbers or the natural numbers, prints in blackboard bold: `\reals` prints $\reals$, and `\Nat` prints $\Nat$.
- Any other named set, such as a data set, a model family, or the [range](https://morrison-lab.github.io/mcs/chapters/functions.html#def-range) of a random variable, prints as a calligraphic capital: `\dataset` prints $\dataset$, `\modelfam` prints $\modelfam$, and `\range` prints $\range$.

Neither font is reserved for sets. Blackboard bold also prints the expectation operator $\Expp$ and the probability operator $\P$, and a calligraphic capital also prints named functions such as the likelihood, $\Lik$. The shared macros’ [notation choices](https://morrison-lab.github.io/macros/notation-choices.html) explain several of these choices. When you add a macro for a new set, give its definition the font that this rule picks.

Latin letters follow the semantic-macro rule too, with the same single exception for letters of either alphabet. Outside a passage that discusses the notation itself, do not write a literal Latin or Greek letter in a math expression. The exception is a one-off symbol that fits no semantic category. The shared macros already name outcome variables, covariates and generic parameters, so a one-off should almost never be needed. When a symbol has a category but no macro, add the macro to the shared file first. New macros always go in the group’s shared macros repository, never in a repository that applies them, unless that repository explicitly overrides the default meaning of one specific macro.

Latin letters with a fixed role show the rule. In a regression or prediction model, use these macros:

- `\outvar` for the outcome variable, instead of a bare `y`;
- `\eoutvar` for a predicted outcome;
- `\predvar` for a predictor, instead of a bare `x`;
- `\resid` for a residual, the observed minus the predicted outcome;
- `\prederr` for a prediction error, the predicted minus the observed outcome.

For an observation used to fit the model, the residual is the negative of the prediction error. Write `\resid` for the observed minus the predicted outcome and `\prederr` for the predicted minus the observed outcome, never one for the other. For an estimate of a parameter, `\erf{\eparam}` is the estimation error, the estimate minus the true value; it prints $\varepsilon$, the symbol the shared macros use for an error. These macros need a version of the shared macros that includes them, so update a repository’s copy before using them there. The outcome, predictor and residual macros also have random-variable and vector forms, such as `\Outvar`, `\voutvar` and `\vresid`.

> **NOTE:**
>
> **Example 29 (Naming a variable for its role)**  
>
> > ❌ Source: `The residual is $e_i = y_i - \hat{y}_i$.`
> >
> > ✅ Source: `The residual is $\resid_i = \outvar_i - \eoutvar_i$.`
>
> The ✅ version prints the residual as $r$, the symbol the shared macros use for it; the other letters are the same in both. In the ✅ version, a reader of the source can tell which letter is the outcome and which is the residual.

Once a quantity has a name and a macro, write the macro instead of the expression that defines it. Each equation then stays short, and a reader sees which quantity it is about.

> **NOTE:**
>
> **Example 30 (Writing a named quantity by its name)**  
>
> > ❌ Source: `The gradient of the mean squared error is $\frac{2}{n} \tp{\design} \paren{\design\vcoef - \vy}$.`
> >
> > ✅ Source: `The gradient of the mean squared error is $\frac{2}{n} \tp{\design} \vprederr$.`
>
> The macro `\vprederr` prints the vector of prediction errors. The document defines it once, where the model is introduced, as `\vprederr = \design\vcoef - \vy`. The ✅ version has one fewer level of brackets, and it names the quantity the gradient depends on.

Delimiters follow the same rule. Manual sizing commands, such as `\big` and `\left` with `\right`, say how a bracket is drawn, not what it groups. The shared macros `\paren{}`, `\sb{}`, `\cb{}`, `\set{}` and `\abs{}` size themselves to their contents, so write them instead of a hand-sized pair. Arrows such as `\leftarrow` are not delimiters.

> **NOTE:**
>
> **Example 31 (Letting the macro size the bracket)**  
>
> > ❌ Source: `The mean is $\E{\left( X - \mu \right)^2}$.`
> >
> > ✅ Source: `The mean is $\E{\paren{X - \mu}^2}$.`
>
> Both versions print the same expression. In the ✅ version, the macro sizes the bracket, and a group that changes how brackets are drawn edits one definition in the shared file.

Macros are for the author, not the reader. Reader-facing text, such as a lecture, a handout or a notation section, describes the symbols that a macro prints and what they mean, and never names the macro that produced them. List every symbol that the reader encounters in the document’s notation table, with its meaning.

> **NOTE:**
>
> **Example 32 (Describing the symbol, not the macro)**  
>
> > ❌ Source: `The macro \avgfitf prints the average fit, so write $\avgfitf{x}$ for it.`
> >
> > ✅ Source: `The average fit at $x$ is written $\avgfitf{x}$.`
>
> The ✅ version tells the reader what the symbol means. The reader never sees the macro name, and the symbol has its own row in the notation table.

## 4.2 Making expressions concise

Make each expression as concise as possible. The less clutter an expression has, the easier it is to read. This is one case of [building every unit from smaller atomic units](../chapters/note-units.llms.md#build-every-unit-from-smaller-atomic-units).

Before you finish a definition, theorem or proof, scan it for a sub-expression that is written out in full more than once, or that is a conceptually coherent chunk even if it appears only once, such as the prediction error (the [fitted value](#def-fitted-value) minus the outcome) or the loss of a prediction on one observation. Give the chunk a name and a macro, and write the macro everywhere the chunk appears.

> **NOTE:**
>
> **Example 33 (Naming a repeated chunk)**  
>
> > ❌ Source: `The loss function is $\frac{1}{n} \sum_{i=1}^n \paren{\eoutvar_i - \outvar_i}^2$, and its derivative is $\frac{2}{n} \sum_{i=1}^n \paren{\eoutvar_i - \outvar_i} \predvar_i$.`
> >
> > ✅ Source: `The loss function is $\frac{1}{n} \sum_{i=1}^n \prederri{i}^2$, and its derivative is $\frac{2}{n} \sum_{i=1}^n \prederri{i} \predvar_i$.`
>
> Both versions print the same quantities. The ❌ version writes the difference `\eoutvar_i - \outvar_i` out twice. The ✅ version names it once, as the prediction error, and each formula shows at a glance what it is built from.

Write each expression in its most compact form, built from named sub-pieces that are defined separately. Use one form per expression, and keep it simple. For example, write the expected squared prediction error as the squared bias plus the variance plus the residual variance, and define each of the three pieces on its own, instead of expanding them inside the formula.

Search the shared macros for the chunk before you write it by hand. A macro often exists already, and any expression spelled out in full that a macro or a shorter form could say is the sign that nobody looked. A difference is only the commonest case. For example, an exercise wrote the left side of the bias–variance decomposition as `\E{\paren{\newoutvar - \predvalf{\newpredval}}^2}`, when `\prederrf{\predvalf{\newpredval}}` names the same prediction error, and the squared bias, written out the same way, has `\biassymf`. When you find one such chunk, sweep the other notes repositories for it, in small batches of one repository each.

Add the macro to the shared macro file before you use it, never as a local macro in one document (see [Using shared macros](#using-shared-macros)), and record its meaning in that file’s `interpretations.tsv`.

## 4.3 Abstracting sub-expressions you are not manipulating

Replace each sub-expression that you are not manipulating with a symbol that stands for it. Keep a sub-expression written out only on the line where you are about to apply its definition, a rule or a theorem to it. Every other line shows the symbol.

This is one case of [making each expression as concise as possible](#making-expressions-concise). It also asks for the habit behind that advice: split a long expression into short named pieces, and give each piece the symbol or [shared macro](#using-shared-macros) that names its concept.

Choose the symbol to match the thing it names. Denote the [population](../chapters/defining-terms.llms.md#def-population) mean $\E{X}$ by $\mu$. Add a subscript, such as $\mu_X$, only when the context holds a second mean and the reader could confuse the two. State the abstraction once, in a sentence such as “Let $\mu = \E{X}$”, before the first line that uses the symbol.

> **NOTE:**
>
> **Example 34 (Abstracting the population mean)** Suppose a derivation expands the [variance](../chapters/defining-terms.llms.md#def-variance-expression-and-prose) of a random variable $X$.
>
> > ❌ $$\begin{aligned}
> > \E{\paren{X - \E{X}}^2}
> > &= \E{X^2 - 2 X \E{X} + \E{X}^2}\\
> > &= \E{X^2} - 2 \E{X} \E{X} + \E{X}^2
> > \end{aligned}$$
> >
> > ✅ Let $\mu = \E{X}$. $$\begin{aligned}
> > \E{\paren{X - \mu}^2}
> > &= \E{X^2 - 2 \mu X + \mu^2}
> > && \text{(expand the square)}\\
> > &= \E{X^2} - 2 \mu \E{X} + \mu^2
> > && \text{(linearity of expectation)}\\
> > &= \E{X^2} - 2 \mu \mu + \mu^2
> > && \text{(definition of } \mu \text{)}\\
> > &= \E{X^2} - \mu^2
> > && \text{(combine like terms)}
> > \end{aligned}$$
>
> In the ❌ version, $\E{X}$ is a constant that no step manipulates until the last one, yet it clutters every line. In the ✅ version, only the line that uses the definition of $\mu$ needs to know what $\mu$ stands for.

## 4.4 Color-coding recurring terms

When a long expression or derivation repeats a few terms many times, give each of those terms a color, and keep that color for it everywhere it appears. The reader can then follow each term from line to line, and can see the structure around it, such as which parts cancel and which factor out.

Follow these guidelines:

- **Color only the recurring terms.** Leave the [operators](https://morrison-lab.github.io/mcs/chapters/functions.html#def-operator), and the terms that appear once, in the text color.
- **Use at most three colors in one display.** Past three, the colors are harder to tell apart than the structure they are meant to show.
- **Use the shared macros, in order.** Write the first recurring term as `\colorterma{...}`, the second as `\colortermb{...}`, and the third as `\colortermc{...}`. Their colors stay legible on light and dark pages, and stay distinct for most color-blind readers, as the macros’ [notes on recurring-term colors](https://morrison-lab.github.io/macros/notation-choices.html#sec-recurring-term-colors) explain. Raw `\textcolor{blue}{...}` and the named-color macros, such as `\blue`, nearly vanish on a dark page.
- **Keep each term’s color across the passage.** A term printed in vermillion in one display stays vermillion in the next display.
- **State the color key in words before the display**, so the [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) still reads without color: in grayscale print, in Word output, and for readers who do not see the difference.

Coloring does not replace [abstracting sub-expressions you are not manipulating](#abstract-unused-subexpressions). Abstract a long sub-expression into a symbol first, then color the symbol if it still recurs. To color an intermediate [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) where a [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation) uses it, see the [Color where a result is used](#color-where-a-result-is-used) section.

> **NOTE:**
>
> **Example 35 (Coloring a matrix and two vectors that recur)** A [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of two [bilinear forms](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-bilinear-form) and two [quadratic forms](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) repeats the [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\inv{\covmat}$ four times and each of the vectors $\vm_1$ and $\vm_0$ twice.
>
> > ❌ $$\bform{\inv{\covmat}}{\vx}{\vm_1} - \bform{\inv{\covmat}}{\vx}{\vm_0}
> > - \frac12 \paren{\qform{\inv{\covmat}}{\vm_1} - \qform{\inv{\covmat}}{\vm_0}}
> > \tag{7}$$
> >
> > ✅ Write $\inv{\covmat}$ in vermillion, $\vm_1$ in blue, and $\vm_0$ in violet: $$\bform{\colorterma{\inv{\covmat}}}{\vx}{\colortermb{\vm_1}}
> > - \bform{\colorterma{\inv{\covmat}}}{\vx}{\colortermc{\vm_0}}
> > - \frac12 \paren{\qform{\colorterma{\inv{\covmat}}}{\colortermb{\vm_1}} - \qform{\colorterma{\inv{\covmat}}}{\colortermc{\vm_0}}}
> > \tag{8}$$
>
> In the ✅ version, the eye finds the four copies of $\inv{\covmat}$ at once, and sees that each of the four terms pairs $\inv{\covmat}$ with one blue vector or one violet vector.

## 4.5 Using the notation that best represents the concept

Use the notation that best represents the concept being depicted. Choose the symbol, the macro and the name by asking what the object is, not by asking what is quicker to type or what the nearby text used. A symbol that fits a different concept sends the reader to the wrong idea.

Two tests settle most choices:

- **Be as specific as possible.** When a more specific symbol names the object, write that symbol rather than a generic one. A mean function is $\truemean$, through `\truemeanf{x}`, not a generic function $f$. A predicted value is $\predval$, through `\predval`, not a generic $f$, and the predicted value at an input $x$ is $\predvalf{x}$, through `\predvalf{x}`, not $f(x)$.
- **Be as consistent as feasible.** Write one object with one symbol on every page, and on every site of a course sequence. When a page’s symbol differs from the one an earlier site uses for the same object, change the page to match the earlier site, unless the change would break an established convention of the field.

The rules that follow are cases of this principle:

- The predictor matrix and the design matrix are different objects, so they get different symbols.
- The mean [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is a mean, so it is $\truemean$, not $\predfn$.
- A predicted value is an estimated outcome, so it is $\predval$, not a value of a generic function.
- The fitted prediction function is a prediction function, so it is named as one, not as a fitted mean function.
- A reference formula is a general statement, so it is written in its general form, not for one example.

When no rule covers a case, ask the same question: which symbol, name and form best represents the concept here? Then record the answer as a rule, with this principle as its reason.

## 4.6 Writing parameters with Greek letters

Write each [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) with a Greek letter, through the shared macro that names its role (see the [Using shared macros](#using-shared-macros) section). A parameter is a constant that picks out one member of a family: the [coefficients](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) of a regression model, the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of a [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable), or a [hyperplane](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-hyperplane)’s [normal vector](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-normal-vector) and [offset](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-affine-offset). The values it can take form the [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space). Keep Latin letters for variables and their values, such as $\predvar$ and $\Outvar$, for indices and counts, such as $i$, $n$, and $p$, and for [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), such as $f$. A reader can then tell from the alphabet which symbols pick out the member and which ones vary within it.

> **NOTE:**
>
> **Example 36 (The parameters of a hyperplane)**  
>
> > ❌ A [hyperplane](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-hyperplane) in $\reals^p$ is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\vx$ with $\dprod{\vec{w}}{\vx} + b = 0$, for some vector $\vec{w} \ne \vzero$ and number $b$.
> >
> > ✅ A hyperplane in $\reals^p$ is the set of points $\vx$ with $\dprod{\vcoef}{\vx} + \intcoef = 0$, for some vector $\vcoef \ne \vzero$ and number $\intcoef$.
>
> The [normal vector](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-normal-vector) and the [offset](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-affine-offset) pick out one hyperplane, while $\vx$ ranges over its points. In the ❌ version, $\vec{w}$ and $b$ look like $\vx$, so the letters do not show which symbols are [parameters](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter). The ✅ version writes the parameters as $\vcoef$ and $\intcoef$, as the lads definition does.

A [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) that picks out one map from a family is a parameter too, such as the matrix of an [affine map](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-affine-map). Write it with a capital Greek letter, even one that looks like a Latin letter: the matrix of an affine map is a capital Alpha (`\mapmat`), which prints as a bold upright A. For example, a linear map sends $\vx$ to $\mapmat \vx$, where $\mapmat$ prints the same as $\matr{A}$.

The shared macros’ [notation choices](https://morrison-lab.github.io/macros/notation-choices.html) record the few exceptions and their reasons, such as the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) $\noise$, a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) written with a Greek letter to match the textbooks. Follow the macro there.

# 5 Writing vectors, matrices, and model formulas

## 5.1 Writing dot products

When two vectors multiply to give a number, write the product as a dot product, $\tilde{x} \cdot \tilde{\beta}$. Do not write it as a transpose product, $\tilde{x}' \tilde{\beta}$, or with inner-product brackets, $\langle \tilde{x}, \tilde{\beta} \rangle$. The dot shows one operation on two vectors. A transpose product asks the reader to picture a row vector times a column vector and to work out that the result is a single number.

> **NOTE:**
>
> **Example 37 (Writing a dot product)**  
>
> > ❌ The model is $f(\tilde{x}) = \tilde{x}' \tilde{\beta}$.
> >
> > ✅ The model is $f(\tilde{x}) = \tilde{x} \cdot \tilde{\beta}$.
>
> Both versions give the same number. The ✅ version shows it as one product of two vectors. In a group that uses shared macros (see [Using shared macros](#using-shared-macros)), write the ✅ version with the dot-product macro, for example `$\dprod{\vx}{\vbeta}$`.

Keep the transpose where the product is not a dot product of two vectors:

- a product of matrices, such as $X'X$
- an outer product, such as $\tilde{x}\tilde{x}'$
- a quadratic form, such as $\tilde{x}' A \tilde{x}$

Keep the inner-product brackets where the text means any inner product, such as a definition of an inner product space.

## 5.2 Writing the predictor and design matrices

Write a matrix in matrix styling, not in the plain italic of a scalar. This holds for the predictor matrix $\mX$ in every file you edit: notes, assignments, solutions, slides and note sheets. A plain italic $X$ suggests a random variable or a single number. In a group that uses shared macros (see [Using shared macros](#using-shared-macros)), write the predictor matrix with the matrix macro `\mX`.

Keep two objects apart, because they are not the same matrix:

- The *predictor matrix* holds the raw inputs. Its rows are the predictor vectors $\vx_i$ of the $n$ observations. Write it `\mX`.
- The *design matrix* holds the inputs after any feature map and the column of ones for the [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term). Its rows are the design vectors $\vfeatmap(\vx_i)$. Write it `\design(\mX)`, or `\design` for short.

The same split holds for one observation: the predictor vector is `\vx`, and the design vector is `\vfeatmap(\vx)`. Without a feature map or a column of ones for the intercept term, the design matrix equals the predictor matrix, but say so rather than reuse one symbol for both.

> **NOTE:**
>
> **Example 38 (Predictor matrix and design matrix)**  
>
> > ❌ Let $X$ be the design matrix, and fit $\hat{\beta} = (X'X)^{-1}X'y$.
> >
> > ✅ Let $\mX$ be the predictor matrix and $\design(\mX)$ the design matrix. The fitted coefficients solve the normal equations for $\design(\mX)$.
>
> The ✅ version shows which matrix holds the raw inputs and which holds the columns the model uses.

## 5.3 Writing matrix elements

Write an element of a matrix in bold, with the matrix’s own letter and its subscripts: $\matr{W}_{ij}$, not $W_{ij}$. The bold letter then marks every symbol that stands for a matrix or a part of one, so the reader never has to look up whether a letter names a matrix or a number.

This bold form is the lab’s convention. Some textbooks write the elements of a bold matrix in plain italics, for example $x_{ij}$ for an element of $\mX$ ([James et al. 2021, chap. 1](#ref-james2021islr2)), so a reader who knows those books will see a difference here. Keep the bold form in every file you edit: notes, assignments, solutions, slides, and note sheets.

In a group that uses shared macros (see [Using shared macros](#using-shared-macros)), write the element with the matrix macro: `\matr{W}_{ij}`. Write a row or a column of a matrix, or a slice of it, the same way, as in `\matr{U}_{1:L,\,:}`.

> **NOTE:**
>
> **Example 39 (Writing a matrix element)**  
>
> > ❌ The hidden-layer weight $W_{ij}$ connects input $i$ to hidden unit $j$.
> >
> > ✅ The hidden-layer weight $\matr{W}_{ij}$ connects input $i$ to hidden unit $j$.
>
> The ✅ version uses the same bold letter as the weight matrix $\matr{W}$, so the element is visibly a part of that matrix.

## 5.4 Stating formulas in their general form

On a reference sheet, a formula sheet or a summary, state each formula in its general form. Do not state it only for a specific example. A reader looks a formula up to apply it to a new case, and an example shows only one case.

> **NOTE:**
>
> **Example 40 (Stating the chain rule)**  
>
> > ❌ $\frac{d(u^2)}{dw} = 2u \frac{du}{dw}$
> >
> > ✅ $\dif{f(u)}{w} = f'(u) \dif{u}{w}$
>
> The ❌ line is the chain rule for squaring only. The ✅ line holds for every differentiable $f$, and the squaring case follows by taking $f(u) = u^2$.

Put a specific case on the sheet only as a labeled example next to the general formula.

## 5.5 Writing the mean function and the prediction function

Write the mean [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) as $\truemean$, not as $\predfn$. The mean function is the [population](../chapters/defining-terms.llms.md#def-population) mean of the outcome given the inputs, $\truemeanf{x}$. In a group that uses shared macros (see [Using shared macros](#using-shared-macros)), write it `\truemeanf{x}`.

Name the object you mean. When the text refers to the fitted prediction function as a concept, the rule that turns an input into a predicted outcome, write the fitted prediction function, not the fitted mean function. Write it `\epredfnf{x}` (symbol $\epredfn$) for an estimated one, or `\predfnf{x}` (symbol $\predfn$) for any prediction function. Use the fitted or estimated mean function only where the text is about estimating the mean function $\truemean$ itself.

> **NOTE:**
>
> **Example 41 (Mean function and fitted prediction function)**  
>
> > ❌ The expected squared error of the fitted mean function at $x$ is $\E{(y - \hat{f}(x))^2}$.
> >
> > ✅ The expected squared error of the fitted prediction function at $x$ is $\E{\paren{\outvar - \epredfnf{x}}^2}$, and its bias is $\E{\epredfnf{x}} - \truemeanf{x}$.
>
> The ✅ version names the fitted prediction function where the concept is a prediction, and keeps $\truemean$ for the mean it is compared with.

## 5.6 Naming covariates and their coefficients

Give each named [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate) a letter that suggests what it measures, and subscript its regression coefficient with that same letter. A reader then knows which covariate a coefficient multiplies without looking it up. In a group that uses shared macros (see [Using shared macros](#using-shared-macros)), write the coefficient of a covariate $A$ as `\coef{A}`, which prints $\coef{A}$.

Keep the numbered covariate $x_j$, with coefficient $\coef{x_j}$, for statements that hold for any covariate in a model with $p$ of them, where no particular covariate is meant, as in the [linear regression model](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression). Do not number the covariates of a worked example. A numbered coefficient such as $\coef{1}$ makes the reader count positions in the model, and the count changes when a covariate is added or dropped.

> **NOTE:**
>
> **Example 42 (Coefficients named by their covariates)** Consider the birthweight data of Dobson and Barnett ([2018](#ref-dobson4e), Example 2.2.2): the birthweight in grams and the estimated gestational age in weeks of male and female infants born in one hospital. Let $Y$ be birthweight, let the [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate) $M$ indicate a male infant, and let the covariate $A$ be gestational age.
>
> > ❌ $\condE{Y}{X_1 = x_1, X_2 = x_2} = \intcoef + \coef{1} x_1 + \coef{2} x_2$, where $X_1$ is the male indicator and $X_2$ is gestational age.
> >
> > ✅ $\condE{Y}{M = m, A = a} = \intcoef + \coef{M} m + \coef{A} a$.
>
> In the ✅ version, the coefficient $\coef{A}$ multiplies the gestational age $a$, so a reader sees at once that $\coef{A}$ is the difference in mean birthweight per week of gestational age, holding sex fixed.

The same letters label the fitted coefficients and the coefficient of an [interaction term](https://morrison-lab.github.io/lds/chapters/linear-regression-interactions.html#def-interaction). Write the estimate of $\coef{a}$ as `\hcoef{a}`, which prints $\hcoef{a}$, not as $\hcoef{1}$. Subscript the coefficient of a product of covariates with the letters of its factors, as $\coef{wa}$ for the product $w a$.

> **NOTE:**
>
> **Example 43 (Coefficients of an interaction model named by their covariates)** Consider the `Auto` data of James et al. ([2021, sec. 2.3.4](#ref-james2021islr2)): the fuel economy, the weight, and the region of origin of a set of cars. Let $w$ be a car’s weight, and let $a$ indicate a car built in America. A model with an [interaction term](https://morrison-lab.github.io/lds/chapters/linear-regression-interactions.html#def-interaction) gives American cars their own slope in weight.
>
> > ❌ $\predvalf{w, a} = \hintcoef + \hcoef{1} w + \hcoef{2} a + \hcoef{3} \, w a$.
> >
> > ✅ $\predvalf{w, a} = \hintcoef + \hcoef{w} w + \hcoef{a} a + \hcoef{wa} \, w a$.
>
> In the ✅ version, a reader sees that the slope in weight for American cars is $\hcoef{w} + \hcoef{wa}$ without counting which coefficient multiplies which column.

## 5.7 Writing the log-odds

Use $\logodds$ (the Greek letter eta) for the log-odds, not $z$ or another letter. In a group that uses shared macros (see [Using shared macros](#using-shared-macros)), write it `\logodds`. Use it wherever the quantity is the log-odds, including the argument of the logistic [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), so that the same quantity has one symbol in every chapter and figure. Label a figure axis that shows it “Log-odds, $\logodds$” (see [Scientific figures](../chapters/slides-posters-figures.llms.md#sec-scientific-figures)).

> **NOTE:**
>
> **Example 44 (Argument of the logistic function)**  
>
> > ❌ The logistic [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is $\sigma(z) = 1 / (1 + e^{-z})$, evaluated at the log-odds $z$.
> >
> > ✅ The logistic function is $\sigmoidf{\logodds} \eqdef \frac{1}{1 + \e{-\logodds}}$, evaluated at the log-odds $\logodds$.
>
> The ✅ version uses the lab’s symbol for the log-odds, so a reader who has seen $\logodds$ elsewhere recognizes it here.

# 6 Introducing notation and stating assumptions

## 6.1 Developing the notation for one analysis

Choose the notation for an analysis before you write its Methods section or its code. Start from the data and the question, not from the formula of a model that you already know. Work in this order:

1.  **Rows.** Say what one row of the data is, and give an index to each level of the data. Repeated measurements need two indices: one for the person or animal, and one for the measurement.
2.  **Outcome.** Name what you measured and its units, and choose its symbol.
3.  **[Covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate)s.** Give each one a letter that suggests what it measures, as the [Naming covariates and their coefficients](#naming-covariates-and-their-coefficients) section asks. Give it only the indices that it depends on.
4.  **Question.** Express in symbols the quantity that answers the question, before you choose a model.
5.  **Model.** State the model with those symbols, and give each [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) a [Greek letter](#writing-parameters-with-greek-letters) and a meaning in words, with its units.
6.  **Answer.** Express the quantity from step 4 again, now with the model’s parameters.

Then list the symbols in a table, with the meaning, the units, and the data column of each, and delete any symbol that the text uses only where it is defined.

> **NOTE:**
>
> **Example 45 (Notation for the growth of chicks on four diets)**  
>
> R’s [`ChickWeight` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ChickWeight.html) have 578 rows. Each row is one weighing of one of 50 chicks. Each chick ate one of four diets. The weighings were at birth, every second day until day 20, and on day 21. Five chicks have fewer than the full 12 weighings. The question is whether chicks grow faster on some diets than on others.
>
> > ❌ Let $y_i$ be the outcome and let $x_{i1}$ and $x_{i2}$ be the [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate)s, for $i = 1, \ldots, 578$.
> >
> > ✅ Let $i = 1, \ldots, 50$ index the chicks (column `Chick`), and let $j = 1, \ldots, 12$ index the scheduled weighings. Let $t$ be a value of age, and let $d$ be a value of diet. [Table 1](#tbl-notation-for-an-analysis) defines the other symbols.
>
> | Symbol | Meaning | Units or values | Column |
> |----|----|----|----|
> | $\Outvar_{ij}$ | weight of chick $i$ at weighing $j$ | grams | `weight` |
> | $T_j$ | age of the chicks at weighing $j$ | days since birth | `Time` |
> | $D_i$ | diet of chick $i$ | 1, 2, 3, or 4 | `Diet` |
>
> Table 1: Symbols for the analysis of chick growth, with the column of the data that holds each variable
>
> The question asks how fast the mean weight grows on each diet, so the quantity of interest is the mean weight gained in the day after age $t$, for each diet $d$:
>
> $$\condE{\Outvar_{ij}}{T_j = t + 1, D_i = d} - \condE{\Outvar_{ij}}{T_j = t, D_i = d}.
> \tag{9}$$
>
> One simple model gives each diet its own line:
>
> $$\condE{\Outvar_{ij}}{T_j = t, D_i = d} = \coef{0,d} + \coef{T,d} \, t.
> \tag{10}$$
>
> Here $\coef{0,d}$ is the mean weight at age 0, or birth, on diet $d$, in grams, and $\coef{T,d}$ is the mean weight gained per day on diet $d$, in grams per day. Under this model, the quantity in [Equation 9](#eq-notation-for-an-analysis-question) is $\coef{T,d}$ at every age $t$. Diets 3 and 1 then differ in growth rate by $\coef{T,3} - \coef{T,1}$, in grams per day.
>
> The ❌ version numbers the rows from 1 to 578, so nothing in it shows that 12 of those rows can come from one chick. In the ✅ version, two weights with the same $i$ come from the same chick, which warns the analyst not to treat them as independent. The symbol $D_i$ has no $j$, which says that a chick’s diet does not change between weighings. The symbol $T_j$ has no $i$, which says that every chick was weighed on the same schedule.

Use the indices to check the code too. The column that identifies the person or animal, such as `Chick`, matches the first index in the notation. A variable whose symbol has only that index, such as the diet in [Table 1](#tbl-notation-for-an-analysis), has one value for each person or animal.

## 6.2 Writing out notational shorthands

A notational shorthand drops part of an expression that the writer expects the reader to fill in. The commonest case is leaving the limits off a sum, product, or integral, as in $\sum_x f(x)$. In permanent writing (notes, papers, and published slides), write the full form instead: $\sum_{x \in \rangef{X}} f(x)$, where $\rangef{X}$ is the set of values that $X$ can take.

The full form costs the writer a few characters and saves every reader a guess. A reader who sees $\sum_x$ has to work out which values of $x$ the sum runs over, and readers who work out different answers will disagree about what the expression means. The full form also exposes mistakes. If a count variable takes only non-negative values, a sum written as $\sum_{x \in \bbZ}$ shows the wrong set at a glance, while $\sum_x$ hides the same mistake.

Give the limits of every sum, product, and integral, and state the set that any other index runs over. Board work during a lecture is often less complete, but it should still aim for the full form. The [notation page of the *Math for Data Science* notes](https://morrison-lab.github.io/mds/algebra-sums.html#sec-notational-shorthands) catalogs common shorthands and their full forms.

> **NOTE:**
>
> **Example 46 (Writing out the limits of a sum and the range of an index)**  
>
> For a discrete random variable $X$:
>
> > ❌ $\text{E}[X] = \sum_x x \Pr(X = x)$
> >
> > ✅ $\text{E}[X] = \sum_{x \in \rangef{X}} x \Pr(X = x)$
>
> For the likelihood [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $n$ independent observations $x_1, \ldots, x_n$:
>
> > ❌ $L(\theta) = \prod_i f(x_i; \theta)$
> >
> > ✅ $L(\theta) = \prod_{i = 1}^{n} f(x_i; \theta)$
>
> Each full form tells the reader the set the operator runs over: the values $X$ can take, and the indices of the $n$ observations.

## 6.3 Stating assumptions before using them

State each assumption before the step that uses it. A reader processes a derivation line by line, and a condition that arrives after the line it governs forces them to go back and reread that line with the condition in mind. A first-time reader may not realize the line was incomplete, and may conclude that the step is wrong or unjustified.

This covers every kind of condition:

- a restriction on a variable (“for $x \neq 2$”);
- a hypothesis of a theorem;
- a case split;
- a fact that a step relies on.

Introduce the variable and its constraint together, as in “let $x \neq 2$”, then write the steps that need the constraint. When a step uses a fact proved earlier, cite it in the justification on that line.

An assumptions list and a notation list are different lists:

- An assumptions list states conditions that the result depends on. Write it as a bullet list under “Assume:”.
- A notation list names objects. Write it as a bullet list under “Let:”.

A condition that can fail is an assumption. A parametrization is not: it writes a quantity in terms of named parameters or pieces, so it holds by definition and goes under “Let:”. Do not label a parametrization as an assumption, because that tells the reader a condition is being imposed when none is.

Write the lead-in word once, before the list, and make each bullet complete the lead-in sentence. Do not repeat the word in every bullet, and do not mix the two kinds of list in one list. When both are needed, write the notation list first, because the assumptions use the names it introduces.

> **NOTE:**
>
> **Example 47 (Stating the restriction on** $x$ before using it) To show that $x = 2$ is a strict local minimizer of $f(x) = (x - 2)^2$, we show that $f(x) > f(2)$ for every $x$ near 2 other than 2 itself.
>
> > ❌ $$\begin{aligned}
> > f(x) - f(2)
> > &= (x - 2)^2 - 0 \\
> > &> 0
> > && \text{(for every } x \neq 2\text{)}
> > \end{aligned}$$
> >
> > ✅ Let $x \neq 2$. Then $$\begin{aligned}
> > f(x) - f(2)
> > &= (x - 2)^2 - 0
> > && \text{(definition of } f\text{)}\\
> > &> 0
> > && \text{(} x - 2 \neq 0 \text{, so its square is positive)}
> > \end{aligned}$$
>
> In the ❌ version, the second line is false for $x = 2$, and the reader learns this only from the note at its end. In the ✅ version, “let $x \neq 2$” comes first, so the reader reads each line already knowing which values of $x$ it covers, and the justification says exactly where the condition is used.

> **NOTE:**
>
> **Example 48 (Writing several assumptions as one list)**  
>
> > ❌ Assume the sample size $n$ is larger than $30$. Assume the observations are independent. Assume the population variance $\sigma^2$ is finite.
> >
> > ✅ Assume:
> >
> > - the sample size $n$ is larger than $30$,
> > - the observations are independent, and
> > - the population variance $\sigma^2$ is finite.
>
> The ✅ version writes “Assume” once, and the bullets show that the three assumptions are parallel and separate.

> **NOTE:**
>
> **Example 49 (Writing several names as one list)**  
>
> > ❌ Let $n$ be the sample size. Let $\bar{y}$ be the sample mean. Let $s$ be the sample standard deviation.
> >
> > ✅ Let:
> >
> > - $n$ be the sample size,
> > - $\bar{y}$ be the sample mean, and
> > - $s$ be the sample standard deviation.
>
> These bullets name objects and assume nothing about them, so this is a notation list. If the result also needed a condition such as a sample size $n$ larger than $30$, a separate assumptions list after this one would state it.

> **NOTE:**
>
> **Example 50 (Defining the noise is a parametrization, not an assumption)**  
>
> > ❌ Assume:
> >
> > - the outcome variable is $\Outvar = \truemeanf{\predvar} + \noise$, and
> > - the noise variable $\noise$ has population mean $0$.
> >
> > ✅ Let:
> >
> > - $\truemeanf{\predvar}$ be the population mean of the outcome variable $\Outvar$ given the input value $\predvar$, and
> > - $\noise = \Outvar - \truemeanf{\predvar}$ be the noise variable.
> >
> > Then $\Outvar = \truemeanf{\predvar} + \noise$, and the population mean of $\noise$ given $\predvar$ is $0$.
>
> In the ❌ version, the reader is told that the decomposition and the zero mean are conditions on the data. They are not. Defining $\noise = \Outvar - \truemeanf{\predvar}$ makes both statements true for every distribution of $\Outvar$ that has a finite population mean. The ✅ version puts the definitions under “Let:” and derives the zero mean. A real assumption, such as the noise variable being independent of the input value, can fail, so it belongs under “Assume:”.

## 6.4 Choosing the verb for each step: let, suppose, by, and denote

Each verb that opens a mathematical statement tells the reader what kind of statement follows. Use each verb only for its own job:

- “Let” introduces a new object, as in “let $\predvar$ be an input value”. It can carry a constraint on that new object, as in “let $x \neq 2$”.
- “Suppose” or “assume” states a condition on objects already introduced, a condition that could fail and that the result depends on, as in “assume that $\Sigma$ is positive definite”.
- “By”, followed by its source, states a consequence of what is already established, as in “by [linearity of expectation](https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation), $\E{X + Y} = \E{X} + \E{Y}$”.
- “Denote” names notation for an object described in words, as in “let $\predval$ denote the prediction” or “$\predval$ denotes the prediction”.

A “let” in front of a consequence presents a fact as a choice. The reader then has to work out whether the equation is a definition, a new assumption, or a result that follows from earlier definitions. Name the source with “by” instead, so the reader can check the step.

> **NOTE:**
>
> **Example 51 (Stating a consequence with “by”)**  
>
> > ❌ Choose an input value $\predvar$, and let the output variable $\Outvar = \truemeanf{\predvar} + \noise$.
> >
> > ✅ Choose an input value $\predvar$. By the definition of the noise $\noise \eqdef \Outvar - \truemeanf{\predvar}$, the output variable $\Outvar$ equals $\truemeanf{\predvar} + \noise$.
>
> The “let” in the ❌ sentence suggests that the equation is an assumption about the output variable. The noise is defined as the output variable minus its mean, so the equation follows from that definition. The [Guidelines for defining terms](../chapters/defining-terms.llms.md#guidelines-for-defining-terms) section asks for the same order: define a model by the distribution of its outcome, then derive the sum of the mean and the noise as a result. The ✅ sentence names the definition of the noise as the source.

Use “denote”, not “write”, to name notation. “Write” names the physical act of putting marks on a page, and “write $X$ in terms of $Y$” already means “express”, as the [Use literal language](../chapters/inclusive-writing.llms.md#use-literal-language) section explains. “Denote” names the relation between a symbol and the object that the symbol stands for.

> **NOTE:**
>
> **Example 52 (Naming notation with “denote”)**  
>
> > ❌ Choose the number of features before fitting the network. Write $L$ for that number.
> >
> > ✅ Choose the number of features before fitting the network. Let $L$ denote that number.
>
> The ❌ sentence adapts a passage of the lab’s notes on neural networks. The “write” in the ❌ sentence reads as an instruction to the reader, although the sentence only names a symbol.

The [`check-avoided-words` workflow](https://morrison-lab.github.io/gha/reference/check-avoided-words.html) in Morrison-Lab/gha flags “write $X$ for”, “writing $X$ for”, and “is written $X$” on the lines that a pull request adds. No check can tell a consequence from an assumption, because the answer depends on what the text has already defined, so a reviewer reads for the “let” and “suppose” rules.

## 6.5 Separating the framing from the conclusions

Put the framing in one paragraph and the conclusions drawn from it in the next. The framing is the setup that the conclusions rest on:

- the definitions,
- the given data,
- the given [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), and
- the quantities computed from them, such as a gradient.

A conclusion is a statement that the framing implies.

A reader who meets a conclusion in the middle of the setup cannot tell which sentences define the problem and which ones report a result. A separate paragraph for each lets the reader take in the setup first, then see what follows from it.

> **NOTE:**
>
> **Example 53 (Separating the function and its gradient from the stationary point)**  
>
> > ❌ Let $f(\vx) = x_1^2 - x_2^2$. Its gradient is $\gradf{f}(\vx) = \tp{(2 x_1,\ -2 x_2)}$, which is $\vzero_{2 \times 1}$ only at $\vx = \vzero_{2 \times 1}$, so $\vzero_{2 \times 1}$ is a stationary point.
> >
> > ✅ Let $f(\vx) = x_1^2 - x_2^2$. Its gradient is
> >
> > $$\gradf{f}(\vx) = \tp{\paren{2 x_1,\ -2 x_2}}.$$
> >
> > The gradient $\gradf{f}(\vx)$ is $\vzero_{2 \times 1}$ only at $\vx = \vzero_{2 \times 1}$, so $\vzero_{2 \times 1}$ is a stationary point.
>
> In the ❌ version, one sentence defines $f$, computes its gradient, locates its zero, and concludes. In the ✅ version, the first paragraph holds the framing, which is $f$ and its gradient, and the second holds the conclusion.

## 6.6 Writing a quantity’s symbol on the left

When you state the value of a quantity, write the quantity’s symbol as the left-hand side of the expression. A sentence such as “its value is” followed by an expression gives the expression a name in words only, so the reader has no symbol to cite in the steps that follow. Writing the symbol, an equals sign, and the expression names the quantity and gives its value together. Give the equation its own display when later steps refer to it.

The rule holds for any quantity that later steps use:

- a gradient,
- a Hessian,
- a derivative, and
- a mean [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function).

> **NOTE:**
>
> **Example 54 (Writing the gradient with its symbol)**  
>
> > ❌ The gradient of $f(\vx) = x_1^2 - x_2^2$ is $\tp{(2 x_1,\ -2 x_2)}$.
> >
> > ✅ The gradient of $f(\vx) = x_1^2 - x_2^2$ is
> >
> > $$\gradf{f}(\vx) = \tp{\paren{2 x_1,\ -2 x_2}}.$$
>
> The ✅ version supplies $\gradf{f}(\vx)$, which a later line can set equal to $\vzero_{2 \times 1}$.

## 6.7 Choosing delimiters and scripts

Choose each delimiter and each script by what it says, so a reader can tell the argument of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from a group of [term](../chapters/defining-terms.llms.md#def-term)s, and an index from a power.

Delimiters:

- Parentheses group [term](../chapters/defining-terms.llms.md#def-term)s and hold the argument of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function): $\pf{x}$, $\Var{X}$, $\Prf{A}$, and $(a, b)$ for an open interval.
- Square brackets hold the argument of an [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation), $\E{X}$, and the closed end of an interval, $[a, b]$.
- Curly braces hold the members of a set, $\set{x : x > 0}$, and an event inside an indicator.
- Write no more than two levels of one kind of delimiter. Past that, name the sub-expression with a macro.

The international standard for mathematical notation, ISO 80000-2:2019 ([International Organization for Standardization 2019](#ref-iso80000_2_2019)), agrees on these delimiters. It writes the argument of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in parentheses (clause 4), the members of a set in curly braces (Table 2), and an interval with a square bracket at a closed end and a parenthesis at an open end (Table 3). Its clauses on variables, functions, sets, and intervals say nothing about square brackets for an [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) or about subscripts and superscripts, so the rules for those rest on the lab’s convention.

Scripts:

- A subscript says which one. It is an index, as in $x_i$, or it names the random variable or variable that a quantity belongs to, as in $\mu_X$ and $\precision_X$. Drop it when only one is in play.
- When a quantity belongs to one observation and is a function of a model, the observation’s index is the subscript and the model is the argument: the error of observation $i$ under a fitted model $h$ is $e_i(h)$, not $e_h(i)$, just as the loss of observation $i$ at a parameter $\theta$ is $\obsloss{i}\paren{\theta}$.
- Write an observation index bare in its subscript, as in $\outvari$. Parentheses there change the symbol: `y_{(i)}` prints the $i$th [order statistic](https://morrison-lab.github.io/sds/nonparametric-models.html#def-order-statistics), and `y(i)` reads as $y$ applied to the number $i$. gha’s [`check-index-parens` workflow](https://morrison-lab.github.io/gha/reference/check-index-parens.html) fails a pull request that adds either form.
- A superscript is a power, as in $x^2$. Wrap an iteration or sample index in parentheses, as in $\vx^{(t)}$, so that it is not mistaken for an exponent.
- Write a transpose with the macro `\tp{}` and an inverse with the macro `\inv{}`. Never type a $\top$ or a $-1$ as a superscript.
- Do not put a subscript on a subscript, or a superscript on a superscript. Name the sub-expression with a macro instead.

Give the characteristic of a random variable a subscript when it has its own symbol, as in $\precision_X$, and keep the argument when it is an operator, as in $\Var{X}$. A letter followed by a parenthesis, such as $\precision(X)$, reads as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) applied to $X$, and so as a new random variable.

> **NOTE:**
>
> **Example 55 (A characteristic with its own symbol)**  
>
> > ❌ The [precision](https://morrison-lab.github.io/pds/variance-covariance.html#def-precision) of $X$ is $\tau(X) = 1 / \operatorname{Var}[X]$.
> >
> > ✅ The precision of $X$ is $\precision_X = 1 / \Var{X}$.
>
> The ✅ version writes the precision as a number with the random variable as a subscript, and writes the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) with its parenthesized argument.

Back to top

## References

Buolamwini, Joy, and Timnit Gebru. 2018. “Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification.” *Proceedings of the 1st Conference on Fairness, Accountability and Transparency*, Proceedings of machine learning research, vol. 81: 77–91. <https://proceedings.mlr.press/v81/buolamwini18a.html>.

Dobson, Annette J., and Adrian G. Barnett. 2018. *An Introduction to Generalized Linear Models*. 4th ed. CRC Press. <https://doi.org/10.1201/9781315182780>.

International Organization for Standardization. 2019. *ISO 80000-2:2019 — Quantities and Units — Part 2: Mathematics*.

James, Gareth, Daniela Witten, Trevor Hastie, and Robert Tibshirani. 2021. *An Introduction to Statistical Learning: With Applications in r*. 2nd ed. Springer. <https://doi.org/10.1007/978-1-0716-1418-1>.

Lehman, Eric, F. Tom Leighton, and Albert R. Meyer. 2015. *Mathematics for Computer Science*. MIT OpenCourseWare. <https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf>.
