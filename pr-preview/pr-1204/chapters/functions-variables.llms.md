# Notation for functions and variables

Code

Published

Last modified: 2027-01-01 06:53:24 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A symbol can stand for a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) or for one of its values, and for a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) or for one of its values. This chapter gives the rules for telling the reader which one you mean, for matching a symbol to its name, and for giving each quantity its own symbol. The [Mathematical notation](../chapters/notation.llms.md) chapter gives the other rules for symbols.

# 1 Symbols for functions

These rules cover a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), its value at an input, its [domain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-domain), and the inputs that a quantity depends on.

## 1.1 Functions and their values

A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) and its value at a point are different objects. In $\mu_i = \mu(x_i)$, $\mu$ is a function, and $\mu(x_i)$ is a number: the value of $\mu$ at $x_i$. Written with its placeholder argument, $\mu(x)$ already denotes a value, so “the value of $\mu(x)$ at $x_i$” names a value of a value. Either drop the placeholder and write “the value of $\mu$ at $x_i$”, or keep the placeholder and name the substitution: “$\mu(x)$ evaluated at $x_i$”.

> **NOTE:**
>
> **Example 1 (Saying where a function is evaluated)**  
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
> **Example 2 (Showing the input on both sides)**  
>
> > ❌ $\bias{\predval} = \avgfitf{\predvar} - \truemeanf{\predvar}$
> >
> > ✅ $\bias{\predvalf{\predvar}} = \avgfitf{\predvar} - \truemeanf{\predvar}$
>
> The right side of the ❌ equation depends on $\predvar$, and the left side does not say which input its prediction is at, so the reader cannot tell that both sides are about the same input.

> **NOTE:**
>
> **Definition 1 (Fitted value)** The **fitted value** of observation $i$ is the value that a fitted model predicts at that observation’s input. In machine learning notes, where the fitted prediction [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is $h$, it is $\hat{y}_i = h(x_i)$.

Define the [fitted value](#def-fitted-value) once, then print $\hat{y}_i$, not $h(x_i)$, wherever it appears in a loss, a residual or a risk sum. Keep $h(x)$ where $h$ itself is the subject, as in “the linear function $h(x) = \beta_0 + \beta_x x$”, and where the output is not a prediction of $y_i$, such as the decision score of a support vector machine or a vector of class probabilities.

In the source, a document that uses the shared macros writes the fitted value with the macro for a predicted outcome, `\eoutvar` (see [Using shared macros](../chapters/notation.llms.md#using-shared-macros)), and a document without them may write `\hat{y}`.

## 1.2 Types of functions and procedures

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
> **Example 3 (Typing a procedure)**  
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

## 1.3 Writing a quantity’s argument as what it depends on

Write a quantity’s argument as the object that the quantity is computed from. A property of a [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value), an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator), or a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) takes that object as its argument, even when the object itself depends on a simpler index, such as an input value. The argument then tells the reader what the quantity measures, and the same notation works for any other object of the same kind. The shared macros already follow this rule for an estimator: $\Bias{\hparam}$ denotes its [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias), and $\Var{\hparam}$ denotes its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance). The notation names the estimator, not the sample size, although both quantities can change with the sample size.

> **NOTE:**
>
> **Example 4 (Writing the expected squared error of a prediction)**  
>
> > ❌ The expected squared error at the input value $\predvar$ is $\ESE{\predvar}$.
> >
> > ✅ The expected squared error of the [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) $\predvalf{\predvar}$ at the input value $\predvar$ is $\ESE{\predvalf{\predvar}}$.
>
> The expected squared error averages the squared difference between a new outcome at the input value $\predvar$ and the prediction $\predvalf{\predvar}$. It depends on the prediction, and on the input value through the distribution of the new outcome there. The ❌ notation names only the input value, so it has no way to write the expected squared error of another prediction at the same input value. The ✅ argument $\predvalf{\predvar}$ names both the prediction and the input value, so the same symbol gives the expected squared error of the [population](../chapters/defining-terms.llms.md#def-population) mean at $\predvar$ as $\ESE{\truemeanf{\predvar}}$. As of 2026-12-01, the [bias-variance decomposition theorem](https://morrison-lab.github.io/lds/chapters/bias-variance.html#thm-bias-variance-split-noise) in the machine learning notes writes the ❌ form, while the decomposition’s own split of $\ESE{\predvar}$ already writes the expected squared estimation error with the prediction as its argument, $\ESEE{\predval}$.

# 2 Symbols for quantities

These rules cover [random variables](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable), their values, and the names that go with symbols.

## 2.1 Random variables and their values

A random variable and a value that it takes are different objects. Before the data are collected, the outcome is a random variable; after, it is a number. Statements about the two have different meanings. Write them with different symbols.

Use a capital letter for the random variable and the matching lowercase letter for a value that it takes:

- $Y$ is the random variable, such as the outcome of a coin flip before the flip;
- $y$ is one value of $Y$, such as 1 after the flip lands heads;
- $Y_i$ is the random variable for the $i$-th observation;
- $y_i$ is that observation’s observed value.

State the convention where you first use the symbols. Keep it in every later section. Do not switch between $Y_i$ and $y_i$ for the same quantity unless the meaning changes from “before the data” to “after the data”.

> **NOTE:**
>
> **Example 5 (Writing a random variable and its value)**  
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
> **Example 6 (Naming a variable and its value in the words)**  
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
> **Example 7 (Naming the source of the randomness)**  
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

## 2.2 Matching names and notation

A name and its notation must describe the same object. When you name a quantity in words and also show it in symbols, use the symbols that go with that name. A reader who sees the name “dot product” expects to see the notation for a dot product. If the symbols look like a different operation, the reader has to work out whether the name or the symbols is wrong.

When a [term](../chapters/defining-terms.llms.md#def-term)’s name describes a quantity, such as [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) or [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse), show that quantity in the definition’s display, even where a different [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) has the same [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer)s or the same value. When that other expression is the useful one, state the equivalence as a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) after the definition.

Keep the pairing the same everywhere the quantity appears. Notes, assignments, solutions and slides in one course should use one name and one notation for each quantity. When two fields call one idea by different names, choose one name, list the other names where you define the idea, and use only the chosen name afterward (see the [Name the synonyms](../chapters/naming-terms.llms.md#name-the-synonyms) section).

> **NOTE:**
>
> **Example 8 (Matching a name to its notation)**  
>
> > ❌ Compute the dot product $\tilde{a}' \tilde{b}$.
> >
> > ✅ Compute the dot product $\tilde{a} \cdot \tilde{b}$.
>
> The ❌ version names a dot product but writes a matrix product with a transpose. The two are equal for column vectors, but the reader sees two names for one quantity. If you want to show that they are equal, say so in a sentence, as in “the dot product $\tilde{a} \cdot \tilde{b}$ equals the matrix product $\tilde{a}' \tilde{b}$”. [Writing dot products](../chapters/notation.llms.md#writing-dot-products) says when to use each form.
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

## 2.3 Give each quantity its own symbol

Write two different quantities with two different symbols, in every document that uses both (Ezra, on macros#465). When one glyph stands for two quantities, the reader has to work out from the context which one each use means, and a formula that holds for one of them reads as a claim about the other. Choose the second symbol where you define the second quantity, and change the shared macro that prints it, so every page that uses the macro changes at once.

Give one quantity one symbol, too. Label an [estimation error](https://morrison-lab.github.io/sds/estimation.html#def-estimation-error) with the hatted symbol of its [estimand](https://morrison-lab.github.io/sds/estimation.html#def-estimand). The error of an estimated mean is $\erf{\emean}$. When the estimate also has another name, such as a [fitted value](../chapters/functions-variables.llms.md#def-fitted-value), state once that the two are equal.

> **NOTE:**
>
> **Example 9 (Writing the noise and an error with different glyphs)**  
>
> > ❌ Let $\varepsilon$ be the noise in the outcome, and let $\varepsilon_i$ be the error of the prediction for observation $i$.
>
> The noise is a property of the [population](../chapters/defining-terms.llms.md#def-population), while a [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) error depends on the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model), but the ❌ version writes both with the same letter. The lab’s macros name the two quantities separately, as `\noise` and `\prederr`, so one edit to the definition of `\prederr` gives every error on every page its own glyph (macros#465 makes that edit).

## 2.4 Label every inline symbol

In prose, write a text label next to every inline math symbol. The label tells the reader what the symbol stands for without making them search for its definition. Put the label before the symbol, as in “the population noise variance, $\sigma^2$”.

> **NOTE:**
>
> **Example 10 (Labeling a symbol in a list of quantities)**  
>
> > ❌ Which of the three quantities (squared bias, variance of $\hat{y}$, $\sigma^2$) can a better prediction method reduce?
> >
> > ✅ Which of the three quantities (the squared bias, the variance of the prediction $\hat{y}$, and the population noise variance $\sigma^2$) can a better prediction method reduce?
>
> In the ❌ version, the reader sees $\sigma^2$ with no word for it. In the ✅ version, each quantity has a label, and the symbol that follows the label confirms which quantity is meant.

Back to top

## References

Lehman, Eric, F. Tom Leighton, and Albert R. Meyer. 2015. *Mathematics for Computer Science*. MIT OpenCourseWare. <https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf>.
