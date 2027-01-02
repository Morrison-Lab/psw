# Writing derivations

Code

Published

Last modified: 2027-01-01 22:58:51 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation) convinces a reader one step at a time, so the reader needs to see what each step assumes, what it does, and why it holds. So state the assumptions and name the quantities first, and then do one operation in each step. The [Notation for functions and variables](../chapters/functions-variables.llms.md) chapter and the [Mathematical notation](../chapters/notation.llms.md) chapter give the rules for the symbols in a derivation, and the [Presenting a derivation](../chapters/defining-terms.llms.md#presenting-a-derivation-exercise-solution-theorem-proof) section says how to present one in teaching materials.

# 1 Setting up a derivation

## 1.1 Stating assumptions before using them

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
> **Example 1 (Stating the restriction on** $x$ before using it) To show that $x = 2$ is a strict local minimizer of $f(x) = (x - 2)^2$, we show that $f(x) > f(2)$ for every $x$ near 2 other than 2 itself.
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
> **Example 2 (Writing several assumptions as one list)**  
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
> **Example 3 (Writing several names as one list)**  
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
> **Example 4 (Defining the noise is a parametrization, not an assumption)**  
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

## 1.2 Choosing the verb for each step: let, suppose, by, and denote

Each verb that opens a mathematical statement tells the reader what kind of statement follows. Use each verb only for its own job:

- “Let” introduces a new object, as in “let $\predvar$ be an input value”. It can carry a constraint on that new object, as in “let $x \neq 2$”.
- “Suppose” or “assume” states a condition on objects already introduced, a condition that could fail and that the result depends on, as in “assume that $\Sigma$ is positive definite”.
- “By”, followed by its source, states a consequence of what is already established, as in “by [linearity of expectation](https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation), $\E{X + Y} = \E{X} + \E{Y}$”.
- “Denote” names notation for an object described in words, as in “let $\predval$ denote the prediction” or “$\predval$ denotes the prediction”.

A “let” in front of a consequence presents a fact as a choice. The reader then has to work out whether the equation is a definition, a new assumption, or a result that follows from earlier definitions. Name the source with “by” instead, so the reader can check the step.

> **NOTE:**
>
> **Example 5 (Stating a consequence with “by”)**  
>
> > ❌ Choose an input value $\predvar$, and let the output variable $\Outvar = \truemeanf{\predvar} + \noise$.
> >
> > ✅ Choose an input value $\predvar$. By the definition of the noise $\noise \eqdef \Outvar - \truemeanf{\predvar}$, the output variable $\Outvar$ equals $\truemeanf{\predvar} + \noise$.
>
> The “let” in the ❌ sentence suggests that the equation is an assumption about the output variable. The noise is defined as the output variable minus its mean, so the equation follows from that definition. The [Define a statistical model by its distribution](../chapters/defining-terms.llms.md#define-a-model-by-its-distribution) section asks for the same order: define a model by the distribution of its outcome, then derive the sum of the mean and the noise as a result. The ✅ sentence names the definition of the noise as the source.

Use “denote”, not “write”, to name notation. “Write” names the physical act of putting marks on a page, and “write $X$ in terms of $Y$” already means “express”, as the [Use literal language](../chapters/inclusive-writing.llms.md#use-literal-language) section explains. “Denote” names the relation between a symbol and the object that the symbol stands for.

> **NOTE:**
>
> **Example 6 (Naming notation with “denote”)**  
>
> > ❌ Choose the number of features before fitting the network. Write $L$ for that number.
> >
> > ✅ Choose the number of features before fitting the network. Let $L$ denote that number.
>
> The ❌ sentence adapts a passage of the lab’s notes on neural networks. The “write” in the ❌ sentence reads as an instruction to the reader, although the sentence only names a symbol.

The [`check-avoided-words` workflow](https://morrison-lab.github.io/gha/reference/check-avoided-words.html) in Morrison-Lab/gha flags “write $X$ for”, “writing $X$ for”, and “is written $X$” on the lines that a pull request adds. No check can tell a consequence from an assumption, because the answer depends on what the text has already defined, so a reviewer reads for the “let” and “suppose” rules.

## 1.3 Introducing a symbol in its own sentence

Give each new symbol a sentence of its own with its own verb, usually “let”, and use the symbol only in later sentences. When a formula needs several new symbols, introduce them all first, one sentence each. Do not introduce a symbol in an opening phrase that has no verb, such as “With $\matr{\covmat}$ the [covariance matrix](https://morrison-lab.github.io/pds/covariance-matrix.html#def-cov-vec-x) of the [random vector](https://morrison-lab.github.io/pds/random-vectors.html#def-random-vector) $\vX$” (Ezra, 2026-12-30).

In that phrase, “with” can mean “having”, “using”, or “given that”, and nothing says that the words after the symbol define it. The reader has to supply the missing verb before the main [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) makes sense, and that statement is often a displayed equation. In “Let $\matr{\covmat}$ be the covariance matrix of the random vector $\vX$”, the verb states the relation.

> **NOTE:**
>
> **Example 7 (Introducing a matrix before a formula)**  
>
> Let $\vX$ be a [random vector](https://morrison-lab.github.io/pds/random-vectors.html#def-random-vector). Let $\va$ be a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of constants with as many entries as $\vX$.
>
> > ❌ With $\matr{\covmat}$ the [covariance matrix](https://morrison-lab.github.io/pds/covariance-matrix.html#def-cov-vec-x) of $\vX$, the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the linear combination $\tprod{\va}{\vX}$ is $\qform{\matr{\covmat}}{\va}$.
> >
> > ✅ Let $\matr{\covmat}$ be the covariance matrix of $\vX$. Then the variance of the linear combination $\tprod{\va}{\vX}$ is $\qform{\matr{\covmat}}{\va}$.
>
> The ❌ version defines $\matr{\covmat}$ and uses it in one sentence, and the definition has no verb. The ✅ version defines $\matr{\covmat}$ in one sentence and uses it in the next.

The rule covers “with” only where it introduces a symbol without a verb. “With” keeps its ordinary uses, such as “a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with $\nobs$ rows” and “with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\prob$”.

## 1.4 Separating the framing from the conclusions

Put the framing in one paragraph and the conclusions drawn from it in the next. The framing is the setup that the conclusions rest on:

- the definitions,
- the given data,
- the given [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), and
- the quantities computed from them, such as a gradient.

A conclusion is a statement that the framing implies.

A reader who meets a conclusion in the middle of the setup cannot tell which sentences define the problem and which ones report a result. A separate paragraph for each lets the reader take in the setup first, then see what follows from it.

> **NOTE:**
>
> **Example 8 (Separating the function and its gradient from the stationary point)**  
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

## 1.5 Writing a quantity’s symbol on the left

When you state the value of a quantity, write the quantity’s symbol as the left-hand side of the expression. A sentence such as “its value is” followed by an expression gives the expression a name in words only, so the reader has no symbol to cite in the steps that follow. Writing the symbol, an equals sign, and the expression names the quantity and gives its value together. Give the equation its own display when later steps refer to it.

The rule holds for any quantity that later steps use:

- a gradient,
- a Hessian,
- a derivative, and
- a mean [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function).

> **NOTE:**
>
> **Example 9 (Writing the gradient with its symbol)**  
>
> > ❌ The gradient of $f(\vx) = x_1^2 - x_2^2$ is $\tp{(2 x_1,\ -2 x_2)}$.
> >
> > ✅ The gradient of $f(\vx) = x_1^2 - x_2^2$ is
> >
> > $$\gradf{f}(\vx) = \tp{\paren{2 x_1,\ -2 x_2}}.$$
>
> The ✅ version supplies $\gradf{f}(\vx)$, which a later line can set equal to $\vzero_{2 \times 1}$.

# 2 Writing the steps

## 2.1 One operation per step

Write a derivation so that each displayed line does exactly one thing to the line before it: apply one rule, substitute one [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), simplify one piece, or change the notation. Give each line its own justification, written beside it. Two kinds of line need no justification beside them:

- a line that only does arithmetic on numbers;
- a line of a display with one or two steps, when the sentence that introduces the display gives the reason, with a link in that sentence if the reason names a definition or a result.

Combining steps saves the writer a line and costs every reader a calculation. A reader who cannot see how one line follows from the last has to redo the missing work on scratch paper, or take the step on trust. Either way, an error hidden inside a combined step is harder for the reader, or a reviewer, to catch. The advice on [“Trivial” and “trivially”](../chapters/supporting-claims.llms.md#trivial-and-trivially) says to write out a step that takes only a line; this section applies that advice to the layout of a displayed derivation.

> **NOTE:**
>
> **Example 10 (Splitting a combined step)**  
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
- changing the notation while applying a rule;
- multiplying constants and factoring them out of a sum;
- expanding a product and collecting like terms;
- canceling $a$ in $a + (b - a)$ removes the parentheses ($a + b - a$), reorders the terms ($b + a - a$), groups the two that cancel ($b + (a - a)$), replaces $a - a$ with $0$ ($b + 0$), and drops the $+ 0$;
- canceling $n$ in $n \cdot \frac{b}{n}$ rewrites the division as multiplication by a reciprocal ($n \cdot (b \cdot \frac{1}{n})$), removes the parentheses ($n \cdot b \cdot \frac{1}{n}$), reorders the factors ($b \cdot n \cdot \frac{1}{n}$), groups the two that cancel ($b \cdot (n \cdot \frac{1}{n})$), replaces $n \cdot \frac{1}{n}$ with $1$ ($b \cdot 1$), and drops the $\cdot 1$;
- writing “setting this to zero and dividing by $-2n$ gives”, which hides two operations in a sentence.

#### Name a step by its standard rule

Justify a line with the standard name of the rule it applies, not an informal description of what it does to the symbols. Write “distribute the sum over the terms” rather than “split the sum”, and “factor the constant out of the sum” rather than “pull out the constant”. A standard name tells the reader which rule to check the line against; an informal one only describes the change.

#### Applying a definition is a step

Replacing a named quantity with its definition is one of the most important steps in a derivation. This replacement applies the general rules to the specific problem, so never skip it or merge it into the next step. Give it its own line, justified as “definition of …”. The same holds for a result from an earlier part of the same problem: substitute it on its own line, and cite the part.

Say which definition the step applies (Ezra, 2026-12-25). A reason that cites a definition and names no quantity sends the reader to search for it, because the text before the step usually holds several definitions. Name the defined quantity, or link its definition, in prose as well as in a display. The [`check-step-reasons` check](https://morrison-lab.github.io/gha/reference/check-step-reasons.html) in Morrison-Lab/gha flags a step that cites a definition without naming it.

> **NOTE:**
>
> **Example 11 (Naming the definition that a step applies)**  
>
> A page of calculus notes gave the value of an [accumulation function](https://morrison-lab.github.io/mds/calculus-ftc.html#def-accumulation-function) at $0$.
>
> > ❌ By definition, $\antiderivf{0} = 0$.
> >
> > ✅ The first case in the definition of the accumulation function $\antideriv$ gives $\antiderivf{0} = 0$.
>
> The notes define the integral as well as the accumulation function, so the reader of the ❌ sentence has to work out which definition gives the value. The ✅ sentence names the definition, and the case of it that applies.

> **NOTE:**
>
> **Example 12 (Applying the definition of a vector before differentiating it)** Suppose the prediction error vector is defined as $\tilde{e} = \Phi \tilde{\beta} - \tilde{y}$, and a derivation needs its derivative with respect to $\tilde{\beta}$.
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

When a step’s justification in the display names a definition or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), link the justification itself, inside the math, as in `\href{url}{\text{linearity of expectation}}`. Do not also list the reasons in a sentence before or after the display: the reader then meets each reason once, at the step that uses it, and one list cannot drift out of step with the other.

> **NOTE:**
>
> **Example 13 (Linking a step’s reason in the display)**  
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

In a notes repository, have a machine check every step of a displayed [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation), as well as a reviewer. Write the derivation as an `aligned` chain of `&=` rows. End each row with `&&` and its justification in `\text{...}`, linked with `\href` where the justification names a definition or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result). Justify every row here, even one that would need no justification elsewhere, because the check works from the rule that each row names. List the display in a `<subfile>.derivations.yml` file beside its subfile. Then [`check-derivations`](https://morrison-lab.github.io/gha/reference/check-derivations.html) checks that each row follows from the row before it by the rules its justification names and plain algebra alone, and that every row is true under a simulated model. When the check reports a step that does not follow, fix the step or name the rule that the step needs. Never add a rule broader than the step’s citation to make the step pass. A reviewer still confirms that each justification matches the source it cites, because the check trusts the rule that a justification names.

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
> **Example 14 (Coloring the two factors of a chain rule)** Writing the mean squared error as $\frac{1}{n} \tilde{e} \cdot \tilde{e}$, with $\tilde{e} = \Phi \tilde{\beta} - \tilde{y}$, the chain rule gives
>
> $$\frac{\partial}{\partial \tilde{\beta}} \text{MSE}(\tilde{\beta})
> = \textcolor{blue}{\left(\frac{\partial}{\partial \tilde{\beta}} \tilde{e}\right)}
>   \textcolor{red}{\left(\frac{\partial}{\partial \tilde{e}} \frac{1}{n} \tilde{e} \cdot \tilde{e}\right)}.$$
>
> Separate blocks then find $\textcolor{blue}{\frac{\partial}{\partial \tilde{\beta}} \tilde{e}} = \textcolor{blue}{\Phi^\top}$ and $\textcolor{red}{\frac{\partial}{\partial \tilde{e}} \frac{1}{n} \tilde{e} \cdot \tilde{e}} = \textcolor{red}{\frac{2}{n} \tilde{e}}$, and the main derivation resumes with $\textcolor{blue}{\Phi^\top} \textcolor{red}{\left(\frac{2}{n} \tilde{e}\right)}$. The colors show at a glance which block each factor came from.

## 2.2 One equals sign per line

Put at most one equals sign on each line of math. When a result takes two or more equalities, write them as an aligned display, with one equality per row, each row starting with `&=`.

A chain such as $a = b = c$ on one line asks the reader to find where each step starts and ends, and to check every step at once. An aligned display puts each step on its own row, so the reader can check one row at a time, and the left-hand side, written once, stays visible above the rows that rewrite it. The rows also leave room for a justification at the end of each step, as the [One operation per step](#one-operation-per-step) section asks.

> **NOTE:**
>
> **Example 15 (Splitting a chain into rows)**  
>
> Consider a [linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) of $\noutvars$ outcomes, with a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\moutvar$ of outcomes, a matrix $\mcoef$ of coefficients, and a [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) $\design$ of [full column rank](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-full-column-rank), so that the [least squares solution](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) for each outcome is [unique](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#thm-qr-least-squares):
>
> > ❌ $$\est{\mcoef} = \amin_{\mcoef} \normFsq{\moutvar - \design \mcoef} = \amin_{\mcoef} \sumto{\colidx}{\noutvars} \normsq{\moutvar_{*,\colidx} - \design \mcoef_{*,\colidx}}
> > \tag{5}$$
> >
> > ✅ $$\begin{aligned}
> > \est{\mcoef}
> > &= \amin_{\mcoef} \normFsq{\moutvar - \design \mcoef} \\
> > &= \amin_{\mcoef} \sumto{\colidx}{\noutvars} \normsq{\moutvar_{*,\colidx} - \design \mcoef_{*,\colidx}}
> > \end{aligned}
> > \tag{6}$$
>
> The ❌ version makes the reader find the second equals sign in a long line before they can compare the two expressions. The ✅ version sets the two expressions one above the other, starting at the same place.

The rule applies wherever an equals sign appears:

- **Inside an aligned display.** A row such as `&= b = c` is still a chain; split it into two rows.
- **In running text.** An inline chain such as ❌ $\bar{x} = \frac{6}{3} = 2$ becomes an aligned display, or two statements in the sentence.
- **For a statement that several quantities are equal.** Write ✅ $H_0\colon \beta_j = 0$ for every $j \in \{1, \ldots, p\}$ rather than ❌ $H_0\colon \beta_1 = \beta_2 = \cdots = \beta_p = 0$, so that each claim is a single equality.

Separate equations set side by side, such as $x = 1, \quad y = 2$, each have one equals sign, so they are not chains. They still read more easily as separate rows, or as separate statements in the text. Two of them may stay in a sentence. Three or more listed one after another in a sentence, in math or in code spans, go in a display, one equation on each row. When each equation rewrites the result of the one before, write the run as one aligned chain, so the reader sees the steps and the result together. Use a bullet list instead only when each equation needs words of its own, such as a case label or a reason.

> **NOTE:**
>
> **Example 16 (Setting a run of equations as a display)**  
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
> > \tag{7}$$
>
> The ❌ version makes the reader find where each equation ends, then gathers the factors again in the last sentence to reach 81. The ✅ version lines up the equals signs, so each row can be checked against the row above it, and the last row is the result.

Back to top
