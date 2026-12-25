# Defining terms clearly

Code

Published

Last modified: 2026-12-24 21:28:04 (PST)

Clear definitions are essential to effective scientific writing. Every specialized [term](#def-term) should have an explicit, concise definition before its first use. Readers should not need to search for the meaning of a term or infer it from context alone. For example:

> **NOTE:**
>
> **Definition 1 (Term)** A **term** is a word or phrase with a specific, technical meaning within a particular field or context.

> **NOTE:**
>
> **Example 1 (“Significant” used as a term)** In “the difference was statistically significant at the 5% level”, “significant” is a term ([Definition 1](#def-term)): it means that a hypothesis test rejected its null hypothesis at that level.

> **NOTE:**
>
> **Example 2 (“Significant” used as an ordinary word)** In “staffing is a significant problem for the clinic”, “significant” is not a term ([Definition 1](#def-term)). It carries its everyday meaning, “large” or “important”, and no hypothesis test is involved.

> **NOTE:**
>
> **Definition 2 (Population)** In statistics, a **population** is the complete set of all items or individuals of interest.

> **NOTE:**
>
> **Example 3 (A population of patients)** For a study of blood-sugar control, the population ([Definition 2](#def-population)) might be all adults in California with type 2 diabetes in 2024.

> **NOTE:**
>
> **Example 4 (A sample is not the population)** The 500 patients who enrolled in that study are not the population ([Definition 2](#def-population)). They are a sample drawn from the population, and the study’s estimates describe the population only as far as the sample represents it.

> **NOTE:**
>
> *Remark 1* (Population is not only geographic). In everyday use, “population” usually means the people living in a place. The statistical sense in [Definition 2](#def-population) is broader: a population can be all the patients with a condition, all the batches a factory produces, or any other set of items of interest.

# 1 Guidelines for defining terms

Follow these principles when introducing new [term](#def-term)s:

- **Provide explicit definitions:** State clearly what a term means, rather than assuming readers will understand from context.

- **Be concise:** Definitions should be brief and focused, using only the words necessary to convey the meaning. A definition block holds the defining statement, with no examples, special cases, motivation, or caveats. It may carry an optional schematic that shows the general idea (see the principle *Follow every definition with an example that has a figure*), and the HTML comments that exempt it from checks, listed in that principle. The reader never sees these comments.

- **State technical definitions and results in both prose and a display equation:** Give a quantitative term, or a theorem or corollary, a one-sentence prose statement and the formula it stands for as a display equation, in the same definition or theorem block. Together the sentence and the formula are the statement. A formula left inline in the sentence is easy to miss and hard for later derivations to point to. The prose tells the reader what the quantity means. The formula makes it exact and lets later derivations cite it. For example, define the ordinary least squares estimate of a [parameter](https://morrison-lab.github.io/lds/chapters/big-ideas.html#def-parameter) vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}$ as “a value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}$ that minimizes the [residual sum of squares](#def-rss)” *and* as

  $$\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}}\in \arg \min_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}} \operatorname{RSS}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}), \tag{1}$$

  not with only one of the two. Build the formula from terms already defined, rather than expanding them again: once the residual and total sums of squares are defined, write

  $$R^2 := 1 - \frac{\text{RSS}}{\text{TSS}},$$

  not the two sums that RSS and TSS stand for.

- **Follow every definition with an example that has a figure:** Each definition is followed by an example, and the first example after it includes a figure of its specific case unless nothing can be drawn (Ezra, 2026-12-01). A figure has to plot something specific, so a figure inside a definition either narrows the definition to one case or is a schematic that shows only the general idea. The definition stays general, and the figure goes in the example, where the specifics are. For example, the [precision-recall curve](https://morrison-lab.github.io/lds/chapters/metrics.html#def-precision-recall-curve) of a score is followed by an example that plots the curve for one score on real data, not only a table of the curve’s points. For a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of one or two inputs, the example graphs one specific function that fits the definition, in 2D for one input, or in 3D for two inputs by the rules in the [Three-dimensional graphs](../chapters/slides-posters-figures.llms.md#sec-3d-graphs) section. A definition may still carry a schematic that shows the general idea, such as a tangent line touching a generic curve, but a schematic is optional and does not replace the example’s figure. When nothing can be drawn, put `<!-- no-figure: reason -->` in the definition, and in the definition of a function also `<!-- no-graph: reason -->`. This rule replaces two narrower ones: a graph inside each definition of a function of one or two inputs (Ezra, 2026-11-10), and a figured example after each definition of a geometric term (Ezra, 2026-11-22). In gha, `check-geometric-figures` flags a definition whose next example has no figure, and `check-function-graphs` flags a function definition whose next example has no graph; `check-geometric-figures` reads only `no-figure` and `check-function-graphs` only `no-graph`, so a function definition with nothing to draw needs both.

- **Open a definition with the bold [term](#def-term) as its subject:** Start the sentence with the term, then state what it is, and put the defining expression after that sentence. For example, write “The **[variance](#def-variance-expression-and-prose)** of a random variable $X$ is the [population](#def-population) mean of the squared deviation of $X$ from its population mean,” followed by the equation ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}}$. Do not open with the expression and name the term afterward, as in “${\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}}$ is the variance of $X$.” A reader who looks up a term should find the term first, and the definition then reads as one statement about that term.

- **Define a term by what it is, not by what it does:** After the term, the defining sentence names the category of what the term refers to, such as a set, a number, or a process, then says which members of that category the term covers (Ezra, 2026-12-21, on [mcs#458](https://github.com/Morrison-Lab/mcs/issues/458)). For example, define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from a first set to a second set as a subset of the Cartesian product of the first set with the second that holds, for each element of the first set, exactly one ordered pair whose first entry is that element. Do not define it as something that “assigns to each element of the first set exactly one element of the second”: that sentence says what a function does, and leaves the reader to guess what kind of object a function is. Put what the term does, such as “a function maps each input to one output,” in a remark after the definition. The definition of a term for an activity says which activity it is, as in “*Estimation* is the computation of a value for a parameter from a sample” ([Example 19](#exm-activity-quality-estimation)).

- **Name a function’s inputs as arguments, and make the analyst’s choice the subject:** Do not say that a function’s inputs “vary”. The word suggests that they are random variables (Ezra, 2026-11-19, on lds#3003). Do not call the data “fixed” or “held fixed” either, because that is idiom and not a term. Say what the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) takes as arguments instead. When the analyst picks the object being defined, such as an objective function, a loss function, or a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior), open the definition with that choice, and say “optimizes” in place of “minimizes or maximizes.” For example, write “An objective function is a function of a model’s parameters that we choose, and that training then optimizes. Its only arguments are the parameters, although its defining expression can use the data.” Do not write “the quantity training optimizes as the parameters vary while the data are fixed.” That sentence hides the analyst’s choice, makes the parameters sound random, and leaves the reader to guess what “fixed” means.

- **Define a statistical model by its distribution, and derive its other forms:** Define a regression model by the distribution of the outcome conditional on the covariates, centered on a named mean [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). For example, define simple linear regression as $Y_i \mid X_i = x_i \sim \text{N}(\mu_i, \sigma^2)$, independently, with $\mu_i := \mu(x_i)$ and $\mu(x) := \beta_0 + \beta_x x$. Then define the deviation $\varepsilon_i := Y_i - \mu(x_i)$, and state $Y_i = \mu_i + \varepsilon_i$ with $\varepsilon_i \mid X_i = x_i \sim \text{N}(0, \sigma^2)$ as a result proved from those definitions. Writing the model as “$Y_i = \beta_0 + \beta_x x_i + \varepsilon_i$ with Gaussian errors” makes the definition rest on a quantity that has not been defined yet, and hides that the model is a statement about the outcome’s distribution.

- **Define a new symbol by its most direct, literal meaning, and derive its other forms:** Define a shorthand symbol directly from the objects it summarizes, then prove any equivalent form as a result. For example, with deviations $\delta_i := y_i - \mu$ from the [population](#def-population) mean $\mu$, define the [sample mean](#def-sample-mean) of the deviations as

  $$\bar{\delta} := \frac{1}{n} \sum_{i=1}^n \delta_i,$$

  then show that $\bar{\delta} = \bar{y} - \mu$. Defining $\bar{\delta}$ as $\bar{y} - \mu$ states a result in place of the meaning, and hides that the symbol is a mean of the deviations.

- **Among equivalent definitions, choose the one that the name means, and state the others as results:** When a concept has several equivalent definitions, define it by the one most directly tied to the plain-language meaning and the etymology of its name (Ezra, 2026-12-09). State each other definition as a result (a theorem, lemma, corollary, or proposition) after the definition, with its proof or a citation of one. For example, *[congruent](https://en.wiktionary.org/wiki/congruent)* comes from the Latin *congruere*, “to agree”, so define integers $a$ and $b$ to be congruent modulo $n$ when they leave the same remainder on division by $n$, and state as a theorem that the congruence holds exactly when $n \mid(a - b)$. The divisibility form is shorter and is easier to use in proofs, but it does not say in what way $a$ and $b$ agree. With the remainder form, the name tells the reader what the definition says, and each other form comes with the proof that it describes the same concept. As of 2026-12-22, mcs [defines congruence](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-congruence) by remainders. When the name’s meaning does not pick one form, for example because the name is a person’s name, choose by the rule for equivalent defining expressions under *Write the defining expression with the highest-level macros available* below.

- **Define a set by one of the two kinds of description, and state the other as a result:** Many definitions say which elements a set holds, and they do it in one of two ways (Ezra, 2026-12-15). An [implicit description](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#def-implicit-description), also called a constraint-based description, gives a test that the elements pass, such as a [hyperplane](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-hyperplane) written as the set of points $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + \beta_{0}= 0$ for a nonzero coefficient vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$. A [generative description](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#def-generative-description), also called a parametric or explicit description, gives a rule that builds each element from free parameters, such as the same hyperplane written as one point on it plus every linear combination of a set of linearly independent direction vectors, one fewer than the number of coordinates. The two suit different tasks:

  - **Implicit:** testing whether a given point is in the set, combining conditions, and telling which side of a boundary a point lies on.
  - **Generative:** listing, sampling, or drawing elements, and reading off the dimension of a flat set, such as a line or a hyperplane, as the number of linearly independent directions its rule combines.

  Give each set one definition, in the description that the [rule on equivalent definitions](#choose-the-definition-the-name-means) picks. When the name’s meaning does not pick one, choose the description that the text’s later results use most. State the other description as a theorem right after the definition, with a proof that both describe the same set and an example, with a figure of both descriptions when the set can be drawn. For example, a text on classifiers defines a hyperplane implicitly, because its [normal vector](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-normal-vector), its margins, and its half-spaces all come from the equation, and states the parametric form as a theorem. A text on drawing surfaces in three dimensions may define a plane generatively instead. A term with two definitions leaves the reader unsure which one a proof relies on.

- **Put only the defining equation in a definition, and state equivalences as results:** A definition div displays one equation, the one that links the symbol of the defined [term](#def-term) to its definitional expression. It does not display a chain of equal expressions, and it does not display an equivalent form. It does not state that the defined concept is the same as, or equivalent to, another concept either. State each equality between expressions, and each equivalence between concepts, in its own result (a theorem, lemma, corollary or proposition) after the definition. For example, define the residual [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) at $x$ as $\sigma^2\stackrel{\text{def}}{=}{{\operatorname{Var}\mathopen{}\left(\varepsilon \mid X= x\right)\mathclose{}}}$, then state $\sigma^2= {{\operatorname{Var}\mathopen{}\left(Y \mid X= x\right)\mathclose{}}}$ as a result. A definition that also shows $= {{\operatorname{Var}\mathopen{}\left(Y \mid X= x\right)\mathclose{}}}$ asserts a result without a statement or a proof, and the reader cannot tell which equality is the definition. The same holds for a sentence: a definition that adds “equivalently, the variance of the outcome given the covariates” states a result, so it belongs in one.

- **Give every equation in a definition a left-hand side:** Each display in a definition div puts the symbol of the defined [term](#def-term) on its left. For example, define the per-observation [cross-entropy loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-cross-entropy-loss) with the display $\ell_{i} = {\mathbb{H}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}}_{i}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_{i}\right)\mathclose{}}$, not with the bare expression ${\mathbb{H}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}}_{i}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_{i}\right)\mathclose{}}$. A display that holds only an expression gives the term no symbol, so later pages cannot use it, and the reader cannot tell what the expression defines. gha’s [`check-definition-equations`](https://morrison-lab.github.io/gha/reference/check-definition-equations.html) fails a definition display with no relation symbol.

- **Say in prose whether “is” defines or asserts:** In mathematics, $\stackrel{\text{def}}{=}$ marks a definition and $=$ marks a result, but the [copula](../chapters/avoid-cliches.llms.md#def-copula) “is” can mean either. Inside a definition div, the bold [term](#def-term) with “is” defines it, as $\stackrel{\text{def}}{=}$ does. Outside one, write “is defined as” when a sentence restates a definition, and link that definition. When two concepts that each have their own definition turn out to agree, write “equals” or “is the same as”, and link the result that proves it. A bare “is” between two defined concepts leaves the reader to guess whether the sentence is a definition or a claim that needs a proof.

  > ❌ [Cross-entropy loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-cross-entropy-loss) is [log loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-log-loss).
  >
  > ✅ [Cross-entropy loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-cross-entropy-loss) [equals](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#thm-cross-entropy-loss-is-log-loss) [log loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-log-loss).

  Each loss has its own definition, so the ✅ sentence links the theorem that proves they agree.

  Neither “is defined as” nor “equals” is an inflated copula such as “serves as”, so the rule keeps the plain verbs that [Avoiding clichés](../chapters/avoid-cliches.llms.md) asks for.

- **Write both sides of a definition in the same notation:** The symbol on the left names an object, and the right side expands that object’s own definition. It does not describe the object in another way, because the step from one description to the other is a result. For example, with the conditional expectation [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mu$ and its prediction error ${\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}$, define the residual risk as ${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$, not as ${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$. The second form spells the function $\mu$ out on the right but names it on the left, so a reader cannot tell whether the two sides describe the same object. Derive the second form from the first in a proof.

- **Reuse the notation and the concept names of the result that introduces an object:** When an earlier theorem names an object, every later definition about it uses the same symbols and the same concept. Do not coin an alias symbol or a synonym [term](#def-term) for it. For example, a theorem that decomposes the squared-error risk and names the minimizing [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mu$ fixes the residual risk as the risk ${R\mathopen{}\left(\mu\right)\mathclose{}}$ of that function. A definition that names the residual risk through a second symbol for the same function leaves the reader to check that the two symbols denote one object.

- **Make a definition as concise as possible:** State the [term](#def-term) with the fewest words and symbols that fix it exactly. Build on terms that are already defined, and link them, instead of spelling out again what they mean. For example, define a mode of a distribution as an element of the [argmax](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmax) of its density or mass [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), not by writing out the inequality that the argmax stands for. The inequality belongs in the definition of the argmax, which the reader can follow the link to. A definition that restates a linked term is longer to read and drifts from the original if either changes.

- **State only the conditions a definition uses:** An assumption that a later result needs belongs in that result’s hypotheses, not in the definition. For each condition in a definition, ask what breaks without it. If nothing breaks, remove the condition, along with any proof step that cites it (Ezra, 2026-11-12). For example, the bias of a prediction is the expected value of its prediction error, where the error compares the prediction with a new outcome. [Linearity of expectation](https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation) splits that expected difference whatever the joint distribution of the training set and the new outcome, so the definition needs no independence between them. The bias-variance decomposition uses that independence, so its hypotheses state it.

  > ❌ The bias is the expected value of the prediction error, where the new outcome is independent of the training set.
  >
  > ✅ The bias is the expected value of the prediction error.

- **Write a definition with an [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) operator where one fits:** When a quantity is a probability-weighted sum, or a probability-weighted integral, of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a random variable, define it as the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of that function, not as the sum, or the integral, written out. The expectation operator already stands for the sum when the variable is discrete and for the integral when it is continuous, so one definition covers both and need not repeat the support. For example, define the entropy of a discrete random variable $X$ with mass function $p$ as

  $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[-\log p(X)\right]\mathclose{}},$$

  not as $-\sum_x p(x) \log p(x)$ with a note that the sum runs over the $x$ with $p(x) > 0$. The [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) sums over the possible values of $X$, which are the values $x$ with $p(x) > 0$, so $-\log p(x)$ is defined at each of them. Likewise, define the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of any random variable $X$ as

  $${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}},$$

  not as a sum for one case and an integral for the other. The expanded sum or integral belongs in a result that follows from the definition of [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation). Keep the sum or integral when no expectation expresses the quantity, or when the definition is the one that defines [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) itself.

- **Write the defining expression with the highest-level macros available:** Write each quantity in the defining expression with the [semantic macro](notation/shared-macros.qmd) of the highest-level concept that names it, such as `\entropyf{X}` for an entropy, not with the lower-level expression that the macro stands for. Among equivalent defining expressions that the name’s meaning does not choose between (see [the rule on equivalent definitions](#choose-the-definition-the-name-means)), choose the one that makes the most important property visible. For example, define the [mutual information](https://morrison-lab.github.io/itds/entropy.html#def-mutual-information) of discrete random variables $X$ and $Y$ as

  $$I(X; Y) \stackrel{\text{def}}{=}{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}},$$

  which is symmetric in $X$ and $Y$ at a glance, and not as ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}$ or as a sum over the joint mass [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). The other forms are results that follow from the definition.

- **Define a probability distribution by its density or mass function:** Define a named distribution directly, by its probability density [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) (pdf) or probability mass function (pmf) and its support. State any relationship to other distributions as a theorem proved from those definitions. For example, define the chi-square distribution with $k$ degrees of freedom by its probability density function

  $$f(x) := \frac{x^{k/2 - 1} e^{-x/2}}{2^{k/2}\,\Gamma(k/2)}, \quad x \in (0, \infty),$$

  and state as a theorem that, for a positive integer $k$, the sum of the squares of $k$ independent standard normal random variables has this distribution. The density function is defined for every real $k > 0$. The theorem covers only integer $k$. Defining the chi-square distribution as that sum turns a result into a definition, and leaves the reader without the density function that later calculations need.

- **Define a term directly, not as a modification of another term:** State what the term is, in its own words and symbols. Do not make the reader recall a different term and then apply a list of changes to it. For example, define the expected prediction error as the population mean of the squared prediction error over training sets and new observations, rather than as “the sample mean squared error of predictions, with the average over observations replaced by an expectation”. The second wording makes the reader build a term that the definition then discards. Link a related term when it helps, and relate the two in an example or a remark after the definition.

- **Define a concept from its primary objects, and state relationships to other concepts as results:** A concept has primary objects, the parts it is made of, and a definition says what the concept is in those objects. A relationship to another concept is a fact about the concept, and it belongs in a result. For example, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [random vector](https://morrison-lab.github.io/pds/random-vectors.html#def-random-vector) whose elements have finite, positive variances. The correlation [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has one row and one column for each element, in the order of the elements, and each entry is the [correlation](https://morrison-lab.github.io/pds/variance-covariance.html#def-correlation) between its row’s element and its column’s element. Dividing each element of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ by that element’s [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) gives a rescaled vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Z}}\vphantom{Z}}$. The [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Z}}\vphantom{Z}}$ equals the correlation matrix of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, because rescaling the elements divides each covariance by both standard deviations, which gives a correlation. That equality is a theorem. Defining the correlation matrix as the covariance matrix of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Z}}\vphantom{Z}}$ makes the reader define $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Z}}\vphantom{Z}}$ and its covariance matrix first, and hides what the entries of the correlation matrix are. The definition div then holds the definition and nothing else:

  - **Commentary:** a sentence that says how the concept extends or resembles another concept goes in a remark after the definition.
  - **A result:** a relationship that can be proved goes in a theorem after the definition.

- **Define in the most general form the document needs:** State the concept at the level of generality the rest of the document relies on, not just for the first case the reader encounters. For example, define the residual sum of squares as the sum of squared residuals of any fitted model, not as a formula for a straight line. A definition tied to one special case has to be restated, or silently stretched, the first time the document needs the general case.

- **Follow the definition with examples, from general to specific:** Put each special case in its own example block right after the definition, ordered from the most general to the most specific, each linking back to the definition or to the example it specializes (see [Order: general definition, then examples](#order-general-definition-then-examples)).

- **Define terms at first use:** Place the definition of a term before the first definition, theorem or passage that relies on it, so that every link to a definition points backward rather than forward (see [Avoid forward references](../chapters/paper-organization.llms.md#avoid-forward-references)). When a definition or theorem uses a term whose definition comes later in the document, reorder the content so the definition comes first. When there is no good way to reorder the content, keep the forward reference and its hyperlink, and say that the definition comes later. Never remove the hyperlink to hide the forward reference.

- **Give every key term a formal definition in a `#def-` div:** A term that the document relies on needs its own definition div, even if an exercise, a solution, an example or a sentence of prose has already explained it. An explanation inside an exercise or solution cannot be linked to as a definition, and a student who skips the exercise never sees it. Find the gaps by listing the terms the document uses, such as the bolded phrases and the terms in section titles, and checking that each one has a `#def-` div, or a link to the page that has one. This extends *Give each term its own definition block* below from terms defined in passing to terms explained only in exercises. For example, if “loss function” first appears in an exercise that asks students to compute one, add a `#def-loss-function` div before the exercise, and link the exercise’s mentions to it.

- **Pair each technical term with its mathematical symbol:** Whenever prose names a quantity in words, write its symbol beside the name. The rule covers every div and passage: a definition, a result such as a theorem, an example, a list, and a div title. For example, write “the slope $\beta_x$” and “the residual sum of squares $\text{RSS}$”, not “the slope” and “the residual sum of squares” alone. The words tell the reader what the quantity means, and the symbol tells the reader which letters stand for it in the equations that follow. Pair each quantity in a chain of “of” phrases, because an argument such as “at $x$” names the input, not the quantity (Ezra, 2026-12-02).

  > ❌ The variance of the prediction of the fitted model at $x$ equals the variance of the estimation error of that prediction.
  >
  > ✅ The variance of the prediction ${\hat{y}\mathopen{}\left(x\right)\mathclose{}}$ of the fitted model $\hat{y}$ at $x$ equals the variance of the estimation error of that prediction.

  In the ❌ version, the only symbol is the input $x$, so the reader cannot tell which expression in the display is “the prediction”. Pair the name and the symbol once in each div or passage; a later “that prediction” in the same div then refers back to ${\hat{y}\mathopen{}\left(x\right)\mathclose{}}$. The [Label every inline symbol](../chapters/notation.llms.md#label-every-inline-symbol) section states the converse: a symbol in prose carries its name. The [`check-prose-symbols`](https://morrison-lab.github.io/gha/reference/check-prose-symbols.html) check in gha flags a named quantity with no symbol in a definition or result div, on a line a pull request adds.

- **Give a definition a symbol when the object recurs in formulas:** Introduce a new symbol or macro for a defined term when the term appears in at least two formulas. A term that appears only in words, such as “pairwise disjoint”, needs no symbol. A term that recurs in formulas, such as a level set, needs one, so the reader sees the same object written the same way each time. Give the term its own macro even when the macro prints an expression built from other symbols (Ezra, 2026-11-12). For example, the squared prediction error gets its own macro, which prints the prediction-error symbol squared. Every use then goes through that macro, so a single glyph can replace the expression later by editing one line. Define the symbol by the term’s most literal meaning, such as the preimage of a single value for a level set. No check can decide this rule, because whether a term “recurs” depends on how the notes use it, so a reviewer judges it.

- **Define and link every technical term at its first use in each div:** Inside a definition, theorem, example or other div, link a technical term to its formal definition the first time it appears in that div. Outside divs, link it the first time it appears in each prose passage. A link in an earlier div does not carry over, because readers jump into the middle of a page. Link once per div or passage, not at every mention. If the term has no formal definition yet, write the definition in its own definition div, then link to it. Never define a term inline inside another div, because an inline definition cannot be linked to from anywhere else. In a series of related documents, such as course notes, first look for a definition in an earlier document and link to it if one exists. Otherwise write the definition in the earliest document that needs the term. A passage is the prose outside divs between one heading and the next, and each div counts separately from the passage around it and from every other div. For example, if a div defines noise as the outcome minus the “true function”, link the term as `[true function](#def-true-function)`, and first add a definition div with that ID if the document lacks one. A counterexample: the definition of noise links “mean”. The example block after it also uses “mean”, but without a link, wrongly assuming the earlier link carries over. The example block should link “mean” at its own first use.

- **Link the longest defined phrase:** When a longer phrase has its own definition, link the whole phrase to that definition, not a shorter term inside it. For example, link `[logistic regression](#def-logistic-regression)`, not “logistic `[regression](#def-regression)`”. The shorter term names a different concept, so linking it sends the reader to the wrong definition. Link the shorter term only where it stands alone. The same holds when the definition is on another page or site: write `[likelihood ratio test](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lrt-stat)`, not “`[likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik)` ratio test”, which sends the reader to the definition of likelihood, a different concept. If no definition titled with the whole phrase exists, link the phrase to the closest definition that covers it, here the likelihood ratio statistic, and the check then learns the phrase. The `check-term-links` check in [gha](https://github.com/Morrison-Lab/gha/pull/1220) flags a partial link.

- **Link a flagged term; never delete it:** When a check reports a technical [term](#def-term) as unlinked, link the term to its definition, and write the definition first if none exists. Never delete the term, or replace it with a vaguer word, to quiet the check (Ezra, 2026-11-20). For example, write “a `[finite set](#def-finite-set)`”, not “a set” because the check flagged “finite set”. The sentence needs the term, so deleting it passes the check and makes the sentence less precise.

- **Link the term where the sentence uses it, not in a parenthetical list:** Write the name as a link inside the sentence that needs it. Do not name the concepts in the sentence and then list their definitions in a parenthetical after it. For example, write `the expected squared prediction error is the sum of the squared [bias](#def-bias), the [variance](#def-variance), and the [residual variance](#def-residual-variance)`, not `the expected squared prediction error is the sum of the squared bias, the variance, and the residual variance (definitions: [bias](#def-bias), [variance](#def-variance), [residual variance](#def-residual-variance))`. The same holds for a source: link the term’s words to the source’s page instead of adding a numbered citation after them, as [Link the words, not a trailing citation](../chapters/citations-evidence.llms.md#link-the-words) describes. The parenthetical makes the reader read each term twice, and it separates the link from the place where the term does its work. If a term sits inside math, where a link cannot go, name the term in words in the sentence and link those words. The same holds for a single term: write `[gradient descent](gradient-descent.qmd)`, not `gradient descent ([Gradient Descent](gradient-descent.qmd))`. The `check-quarto-prose` check in [gha](https://github.com/Morrison-Lab/gha/pull/1271) flags a parenthetical that opens with `(definition:` or `(definitions:`, and the `check-avoided-words` check flags a parenthetical that holds only a link ([gha#2034](https://github.com/Morrison-Lab/gha/issues/2034)).

- **Name the content type when you refer to a title:** When text refers to a section, subsection, chapter, page, book, article, or video by its title, name the type of content beside the title, and link only the title. The type tells the reader what they will land on, and a bare title reads as a term or a name, not as a place to go. In the PDF, where a link is plain text, the type word still says what the title names.

  > ❌ For the trade-offs, see `[Practical considerations](#practical-considerations)`.
  >
  > ✅ For the trade-offs, see the `[Practical considerations](#practical-considerations)` section.

  The same holds off-site: write “the book *Title*” or “the article [Title](https://example.org)”, not the title alone. A `@sec-` crossref renders its own “Section n” label. It needs no type word. The `check-title-references` check in gha ([gha#2048](https://github.com/Morrison-Lab/gha/pull/2048)) flags a link whose text is the title of the heading or page it targets, written in the title’s case, with no type word beside it. It cannot see a book, article, or video. Their titles live off-site, so check those by hand.

- **Do not presuppose what the reader has not encountered:** A definite noun phrase, one that starts with “the”, presupposes that the reader already knows what it refers to. “Fit a line to the synthetic data” is unjustified if no earlier sentence has said which data these are, or where they came from. Check each “the …” phrase for a referent the reader has already seen. If there is none, introduce the referent first, or write “a” or “some” in place of “the”. Then link each definite noun phrase to what it refers to, with a cross-reference such as `[the synthetic data](#exm-synthetic-data)`, so that a reader who has forgotten or skipped the referent can find it. Skip the link when the referent is introduced in the same div, or in the same prose passage, as the phrase. Inside a div, the antecedent has to be in that div: an earlier div does not count, because readers jump into the middle of a page. For example, an exercise that says “Explain the labels” with no labels named in it has no antecedent, even if an earlier exercise names some. Name the labels in the exercise, or link them to where they are introduced. A personal pronoun (“it”, “its”, “they”, “them”, or “their”) follows the same rule, and a link cannot repair it, so name the referent in the div. For example, a solution that opens “It fails.” or that says “the relationship between them” sends the reader back through earlier divs. Write “The step fails.” or “the relationship between the email and its label” instead. The `check-definite-antecedents` check in [gha](https://github.com/Morrison-Lab/gha/pull/1956) flags a div that opens with one of these pronouns.

- **Write “the” in mathematics only for an object shown to be unique:** In a mathematical statement, “the” also claims that exactly one such object exists, as a [definite description](https://en.wikipedia.org/wiki/Definite_description) does in logic. Write “a minimizer of the loss function $L$” until the text has shown that $L$ has exactly one minimizer, and “the minimizer of $L$” only after the proof of uniqueness. A loss function with two minimizers has no “the minimizer”, so a sentence about “the minimizer” claims a fact that is false for that loss.

- **Turn a [presupposition](#def-presupposition) into an explicit [entailment](#def-entailment):** A sentence can carry a fact as an entailment or as a presupposition.

  > **NOTE:**
  > **Definition 3 (Entailment)** An **entailment** of a sentence is a statement that must be true if the sentence is true, and need not be true if the sentence is false.

  > **NOTE:**
  > **Example 5 (A test error that entails a bound)** The sentence “the model’s test error is 0.12” has the [entailment](#def-entailment) “the model’s test error is below 0.2”. Its negation, “the model’s test error is not 0.12”, leaves open a test error of 0.3, so the bound need not hold when the sentence is false.

  > **NOTE:**
  > **Definition 4 (Presupposition)** A **presupposition** of a sentence is a statement that must be true whether the sentence is true or false.

  > **NOTE:**
  > **Example 6 (A test error that presupposes a test set)** The sentence “the model’s test error is 0.12” has the [presupposition](#def-presupposition) “the model was evaluated on a test set”. Its negation, “the model’s test error is not 0.12”, still speaks of the model’s test error, so it takes the test set for granted too. The bound “the model’s test error is below 0.2” from [Example 5](#exm-entailment) is not a presupposition, because the negation does not imply it. The test set is not an [entailment](#def-entailment) of the sentence, because it does not depend on whether the sentence is true.

  To tell the two apart, negate the sentence: an [entailment](#def-entailment) does not survive the negation, but a [presupposition](#def-presupposition) does. A reader can miss a presupposition, and cannot check or dispute a claim that the text never makes. Wherever you can, state the presupposed fact as a claim of its own, before the sentence that relies on it, so that the text asserts it as an entailment, as the [Stating assumptions before using them](../chapters/notation.llms.md#stating-assumptions-before-using-them) section describes.

  > **NOTE:**
  > **Example 7 (Asserting a categorical outcome)**  
  >
  > > ❌ Let $Y\in \{0, 1\}$ be the individual’s true class of the outcome.
  > >
  > > ✅ Assume the outcome is binary, with its two classes labeled 0 and 1. Let $Y\in \{0, 1\}$ be the individual’s true class.
  >
  > The phrase “the individual’s true class of the outcome” has the [presupposition](#def-presupposition) that the outcome is categorical, because only a categorical outcome has classes. The negation, “$Y$ is not the individual’s true class of the outcome”, still takes the classes for granted. The ✅ version asserts the assumption, and a reader can see from it that the definition does not cover a numeric outcome.

  > **NOTE:**
  > **Example 8 (Asserting that functional programming is a style)**  
  >
  > [“Previewing functional programming”](https://morrison-lab.github.io/ifp/chapters/functional-programming.html#what-functional-programming-is), a section of the ifp notes, had this opening sentence as of 2026-12-24, shown with its rewrite:
  >
  > > ❌ This section previews the whole style.
  > >
  > > ✅ Functional programming is a style of programming, one of several ways to write a program.
  >
  > The heading tells the reader what “the whole style” refers to, and a reader can accept the phrase without noticing what it takes for granted. The phrase has the [presupposition](#def-presupposition) that functional programming is a style, which nothing before it says. The negation, “This section does not preview the whole style”, still takes that for granted. The ✅ version makes the classification the claim of the sentence, and the phrase “what the style does well”, later in the same section, can then rely on it. The ✅ version also drops “This section previews”, because a sentence should be [about the subject, not about the text](../chapters/conciseness.llms.md#write-about-the-subject-not-about-the-text).

- **Use a deductive connective only before an entailment:** Write “so”, “thus”, “therefore”, “hence”, or “it follows that” before a claim only when the claim is an [entailment](#def-entailment) of the claims before it. A deductive connective tells the reader that the new claim must be true whenever the earlier claims are. When the new claim adds a choice, a convention, or a further assumption, state it as a claim of its own, joined by “and”, “with”, or a new sentence.

  > **NOTE:**
  > **Example 9 (Coding a binary outcome)**  
  >
  > > ❌ Suppose the outcome is a binary variable, so its two classes are 0 and 1.
  > >
  > > ✅ Suppose the outcome is a binary variable, with its two classes coded as 0 and 1.
  >
  > A binary variable has two classes, but being binary does not fix the numbers that name them: a coding of $-1$ and $1$, or of “no” and “yes”, fits a binary variable too. The 0/1 coding is a choice and not an [entailment](#def-entailment) of “binary”. The ✅ version states the coding as a second assumption, joined by “with”.

- **Provide examples and counterexamples:** Every definition should include at least one concrete example that illustrates how the term is used, and at least one counterexample: a case that looks as if it fits the definition but does not. The example shows what the term covers; the counterexample shows where its boundary is, which is often where readers misapply it. Put each in its own example block after the definition.

- **Give each term its own definition block:** In a Quarto document, put every definition in its own `#def-` div (see [Using theorem environments in Quarto](#using-theorem-environments-in-quarto)), one term per div, with commentary after the div rather than inside it, in a remark block (`#rem-`) when it is about the concept. Never nest one theorem-type block (any of the prefixes listed in [Using theorem environments in Quarto](#using-theorem-environments-in-quarto), such as `#def-`, `#exm-`, `#exr-`, `#sol-` or `#rem-`) inside another; give each its own div, in order. A bolded term in running prose is usually an inline definition that belongs in a div, including a term defined in passing. Give closely related terms separate divs too: only full synonyms share one (see *Name the synonyms* below). For example, the left and right distributive laws are two properties, each with its own identifier, example and exercise, so define them in two divs. A reader who needs one of them can then link to exactly that one.

  > **NOTE:**
  > **Example 10 (Splitting two related definitions)**  
  >
  > > ❌ **Definition (distributive laws).** Multiplication *distributes over addition on the left* if $a(b + c) = ab + ac$ and *on the right* if $(a + b)c = ac + bc$.
  > >
  > > ✅ **Definition (left distributivity).** Multiplication *distributes over addition on the left* if $a(b + c) = ab + ac$ for all $a$, $b$ and $c$.
  > >
  > > ✅ **Definition (right distributivity).** Multiplication *distributes over addition on the right* if $(a + b)c = ac + bc$ for all $a$, $b$ and $c$.
  >
  > The first block cannot be linked to as “left distributivity” without also pointing at the other law, and one example cannot illustrate both. For numbers, right distributivity follows from left distributivity because multiplication commutes, so one example checks both. Matrix multiplication does not commute, so establishing one law does not establish the other, and each needs its own example.

- **Don’t nest definitions:** A definition whose statement names a further [term](#def-term), such as a label on one of its conditions, an italicized name in a list, or “is called *X*”, defines that term inside itself. Define each such term in its own sibling `#def-` div, before the definition that uses it, and state that definition in terms of it, linking it. For example, a [definition of a linear map that labels its two conditions *additivity* and *homogeneity*](https://github.com/Morrison-Lab/mds/issues/710) nests two definitions. Define an additive function and a homogeneous function in their own divs, then define a linear map as a function that is both.

  > ❌ **Definition (linear map).** A function $f$ is a *linear map* if $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) = f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ (*additivity*) and $f(c\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = c f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ (*homogeneity*).
  >
  > ✅ **Definition (linear map).** A function $f$ is a *linear map* if it is both additive and homogeneous.

- **Name the synonyms:** When a field uses several words for one concept, such as *learning*, *training* and *fitting* a model, every word that names the concept is an alternative name, and each is treated exactly as the primary name: put all of them in the div title as a comma-separated list, with the primary name first, as in “Postulate, axiom”, and bold each where it first appears in the definition. Do not use parentheses or a phrase such as “also called” in the title. This covers the names other sources use, such as a textbook’s, which belong in the title and in bold too, as in “Risk, expected loss, population risk, true risk, generalization error, expected prediction error”. Say which one the document uses. Name near-synonyms in the definition block or in a callout beside it, and state how they differ. A reader who encounters the other words in another source can then connect them to the concept already learned (see [Minimize unnecessary jargon](../chapters/word-choice.llms.md#minimize-unnecessary-jargon)).

- **Cite the Wiktionary or Wikipedia entries for a defined name:** In a `#def-` div, cite the entry for the [term](#def-term) being defined in [Wiktionary](https://en.wiktionary.org/), where an entry exists (Ezra, 2026-11-06). Cite it as an ordinary bibliography citation, `[@key]`, at the end of the sentence that defines the term, as the [Place a citation right after the claim it supports](../chapters/citations-evidence.llms.md#place-citation-after-claim) section asks. Do not hyperlink the bolded name to the entry (Ezra, 2026-12-16). For example, a definition of a [population](#def-population) reads `The **population** of a study is ... [@wiktionary_population].` Give each entry a `@misc` item in `references.bib`, keyed `wiktionary_<entry>` with author `{Wiktionary contributors}`, in the form the [Cite Wikipedia, beside the primary source](../chapters/citations-evidence.llms.md#cite-wikipedia-beside-the-primary-source) section gives for a Wikipedia article. Cite only entries for the defined name itself, not for the words around it, such as “of a study”, and check that each entry exists before citing it. When the defined name is a phrase, cite the entries for its longest parts that have one (Ezra, 2026-12-09):

  1.  Start at the first word of the name.
  2.  Find the longest run of words from there that has an entry in Wiktionary or an article in [Wikipedia](https://en.wikipedia.org/).
  3.  Cite that run’s entry, preferring the Wiktionary entry when both sites have one.
  4.  Repeat from the word after the run, until no words of the name are left.

  So a phrase that has an entry of its own gets one citation, of that entry. A run is one word when no longer run has an entry. Cite entries for whole words only. Never cite an entry for a prefix or a root by itself, such as *non-* in *nonparametric*. Skip function words such as “of” and “the”. Put all of a name’s entry citations in one bracket, in the order of the words they cover.

  - **A phrase with a Wiktionary entry of its own:** a definition of an equivalence relation reads `An **equivalence relation** on a set is a relation that is reflexive, symmetric, and transitive [@wiktionary_equivalence_relation].` The whole phrase has an entry, so it gets one citation.
  - **A phrase whose longest part with an entry is shorter than the phrase:** a definition of a breadth-first search tree reads `A **breadth-first search tree** of a graph is ... [@wiktionary_breadth-first_search; @wiktionary_tree].` Wiktionary has no entry for the whole phrase, but it has one for “breadth-first search”, so that run gets one citation, and “tree” gets its own.
  - **A phrase with only a Wikipedia article:** a definition of a direct proof reads `A **direct proof** of a statement is ... [@wikipedia_direct_proof].` Wiktionary has no entry for “direct proof” (as of 2026-12-09), and Wikipedia has an article, so the whole phrase cites the article.

  An alternative name in the div title gets its own citation in the sentence where it first appears in bold. The reader can then look up the ordinary meaning of the word beside the technical one.

- **Tell synonyms from hyponyms:** A *synonym* names the same concept as the primary term, so it belongs in the div title. A *hyponym* names a special case of another term, such as “linear regression” for “regression model”, so it is a different concept. Give each hyponym its own `#def-` div, and never put it in the title of the general term or introduce it with “also called” (Ezra, 2026-10-23). When unsure, check both directions. Is every instance of the new term an instance of the old term? Is every instance of the old term an instance of the new term? If only the first holds, the new term is a hyponym.

- **Tell synonyms from equivalent concepts:** Only true synonyms share a div title as aliases: names for one concept, which has one definition. Two concepts that happen to be equivalent are different concepts, however often they coincide. Give each its own definition, an example after each, and a theorem showing that they agree (see *Put only the defining equation in a definition, and state equivalences as results* above). A test: if each name has its own natural definition, they are two concepts. For example, a loss [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) defined as the negative log of the predicted probability of the observed class and a loss function defined as the [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) between two distributions each have a natural definition, so give each its own div and state that they agree as a theorem, instead of titling one div with both names.

- **Link an earlier site’s definition instead of defining a concept again:** The lab’s notes sites form a prerequisite sequence, so before you define a [term](#def-term) or state a result, search for it on the same site and on each site earlier in the sequence. When one defines it, link that definition, and define the term locally only to name a difference. Two definitions of one term on two sites drift apart in notation and scope, and a reader who meets both cannot tell which one the notes mean. Search by meaning as well as by name: the same concept under another name, such as “training set” and “training data”, is a duplicate too. A reviewer of a new definition or result asks the same question, and flags a duplicate even when its name differs. The [`check-duplicate-definitions`](https://github.com/Morrison-Lab/gha/tree/main/check-duplicate-definitions) check fails a pull request that adds a definition or result whose id or name the same site or an earlier one already holds; it compares names only, so a duplicate under another name is the reviewer’s to catch. The [`check-math-definitions`](https://github.com/Morrison-Lab/gha/tree/main/check-math-definitions) check flags colliding definitions across sibling repositories.

  > ❌ A *function* assigns one output to each input. The mean of a regression model is a function of the predictors.
  >
  > ✅ The mean of a regression model is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the predictors.

- **Put a definition restated in local notation in a recall div:** Sometimes a page needs another page’s definition in front of the reader, written in the page’s own notation. Put that restatement in a `.recall` div, titled “Recall:” and the term, and link the original `#def-` div from inside it (Ezra, 2026-12-14). A recall div is not numbered and adds no `#def-` id, so the original stays the one definition of the term, and the link tells the reader where it lives. Without the link, a restatement reads as a second definition, which drifts from the original as either changes. The [`check-recall-links`](https://github.com/Morrison-Lab/gha/tree/main/check-recall-links) check fails a pull request that adds or edits a recall div with no link to a `#def-` id.

  > **NOTE:**
  > In this page’s notation, a [hyperplane](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-hyperplane) is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) ${{\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} : \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + \beta_{0} = 0\right\}\mathclose{}}}$, with a nonzero [normal vector](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-normal-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$.

- **Keep an entrenched misnomer, and clarify it once:** Some names the literature has fixed are technically wrong, such as “linear regression” for a model with an [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term), whose mean is an [affine](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-affine-map) [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the predictors, not a [linear](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-linear-map) one (Ezra, 2026-10-28). Wherever the wording is yours, use the precise word: write “affine in the predictors” for a function with an intercept term, and “linear” only when the intercept term is zero. Keep a name the reader will meet in other sources, such as linear regression, linear decay or linear approximation, because renaming it cuts the reader off from that literature. Clarify it once, in parentheses, at its first use on a page, as in “linear (strictly, affine) decay”, and use the established name unqualified after that. Where the term is defined, explain the misnomer there: in the definition div itself, or in a remark div immediately after the definition (after its example, when a rule puts the example right after the definition). Say what the term actually means and why the name suggests something else. A parenthetical at a later first use on another page can then point back to that explanation.

  > ❌ An *orthogonal matrix* has orthonormal columns, with no word on the name.
  >
  > ✅ An *orthogonal matrix* has orthonormal columns. The name is a misnomer: “orthonormal matrix” would describe the columns, but “orthogonal” describes the map, which preserves lengths and angles.

  No pattern check can tell a misleading name from an accurate one, so a reviewer enforces this rule (see the [Name a quantity for what it is](../chapters/word-choice.llms.md#name-a-quantity-for-what-it-is) section).

- **Distinguish estimands from estimators:** An *estimand* is the quantity a study is after, defined on the population or the data-generating distribution; an *estimator* is the rule that computes an estimate of it from a sample. Define a quantity first as its estimand, then give the estimator that targets it, and keep the two in separate notation (for example, $\theta$ and $\hat\theta$). A definition that gives only the sample formula hides what the formula estimates, and invites the reader to treat one sample’s value as the quantity itself. Keep that order across the whole document, not only within one definition: the estimand’s definition, with its exercise and example, comes before the estimator’s, and the estimator’s definition links back to it. For example, define the risk of a model, its expected loss on new data, before the empirical risk, its average loss on the training data; define the population mean before the sample mean, and a parameter before its maximum likelihood estimate. Reading the estimator first leaves the reader with a formula and no answer to the question of what it is for. When several related quantities are defined together, give a table with one row per quantity and a column each for its name, its estimand and its estimator. For a binary classifier with prediction $\hat Y$ of the true class $Y$, and counts $\text{TP}$, $\text{FP}$, $\text{FN}$ and $\text{TN}$ from a test set of size $n$:

  | Name | Estimand | Estimator |
  |----|----|----|
  | Accuracy | $\Pr(\hat Y = Y)$ | $(\text{TP} + \text{TN}) / n$ |
  | Precision | $\Pr(Y = 1 \mid \hat Y = 1)$ | $\text{TP} / (\text{TP} + \text{FP})$ |
  | Recall | $\Pr(\hat Y = 1 \mid Y = 1)$ | $\text{TP} / (\text{TP} + \text{FN})$ |

  The precision of a classifier is a property of the classifier and the population it is used on; $\text{TP} / (\text{TP} + \text{FP})$ is one test set’s estimate of it.

  With the estimand defined first, name it in the first sentence of the definition of an estimator or an estimate, with the link back to its definition. Then add no sentence that explains the hat over the symbol, in the definition or in a remark right after it. A closing note on the hat tells the reader at length what a few words of the first sentence can say. This answers Ezra’s review question “over explaining?” on such a note in lds (2026-12-24). Where the estimand is still defined later in the document, move its definition first.

  > ❌ The [estimated accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy) $\widehat{\mathrm{Acc}}$ of a classifier is the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of test examples that it classifies correctly. The hat marks it as an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate): the quantity it estimates is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathrm{Acc}$ that the classifier classifies a new example correctly.
  >
  > ✅ The [estimated accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy) $\widehat{\mathrm{Acc}}$ of a classifier, an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of its [accuracy](https://morrison-lab.github.io/lds/chapters/metrics.html#def-accuracy-probability) $\mathrm{Acc}$, is the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of test examples that it classifies correctly.

  Three places still explain the hat:

  - a page that introduces the hat convention for estimates;
  - an exercise that asks what the hat means;
  - a note on a clash between the hat and another use of the same mark.

  Writers and reviewers apply the rule in these steps:

  - **Writer**: before pushing the definition of an estimator or an estimate, read its first sentence. If that sentence does not name the estimand with a link to its definition, rewrite it. Delete a sentence in the definition, or in a remark right after it, that explains the hat, such as the one in the ❌ example, unless it is one of the three places above.
  - **Reviewer**: for each definition of an estimator or an estimate that a pull request adds or edits, report a first sentence that does not name the estimand with a link. Also report a sentence in the definition, or in a remark right after it, that explains the hat, unless that sentence is in one of the three places above.

- **Name the target of every estimator and predictor:** Every estimator has one target estimand, and the definition says which. A prediction is not an estimator of a mean. Its estimand is the observed outcome value of a new data point, not the population mean of that outcome. For example, the fitted model at $x$ is an estimator of the mean function value $\mu(x)$, so its bias is measured against that mean, while the prediction at $x$ has the new outcome $Y_{*}$ as its estimand, so its prediction error is measured against $Y_{*}$. Write “the fitted model at $x$ as an estimator of the mean function value”, or “the prediction of the new outcome”, and never leave the target implicit.

- **Say which error:** A bare “error” does not say what is measured, on which data, or whether it is a value computed from one sample or an expectation. Every use of “error” (and of “loss”) names three things: the quantity measured, such as the squared prediction error; the data that it is computed on, such as the training set, the validation set, the test set or the population; and whether it is a sample value or an expectation. For example, write “the prediction error on the validation set”, or “the expected squared prediction error”, and never “the error” or “the smallest error”. A term that already carries all three, such as the generalization error, can stand alone after its definition.

- **Tell the [intercept](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept) of a function from the [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term) of an expression:** The two are different objects (Ezra, 2026-11-22). The intercept of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mu$ is one of its values: the number ${\mu\mathopen{}\left(0\right)\mathclose{}}$, where the graph of $\mu$ crosses the vertical axis. The intercept term of an expression is one of its terms: the constant term, such as $\beta_{0}$ in $\beta_{0}+ \beta_{x} x$. The two are equal only when every other term is zero at zero input. With age centered at 40, as in ${\mu\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}\beta_{0}+ \beta_{x} \mathopen{}\left(x- 40\right)\mathclose{}$, the intercept term $\beta_{0}$ is the mean outcome at age 40, and the intercept of $\mu$ is ${\mu\mathopen{}\left(0\right)\mathclose{}} = \beta_{0}- 40 \beta_{x}$, the mean outcome at age 0. So never write a bare “intercept”: write “the intercept term”, or “the intercept term $\beta_{0}$”, for the term or its parameter, including the constant parameter of a neural network unit; write “the intercept of $\mu$”, “${\mu\mathopen{}\left(0\right)\mathclose{}}$”, or “the y-intercept” for the value.

  > ❌ Center age at 40, so that the intercept is the mean outcome at age 40.
  >
  > ✅ Center age at 40, so that the intercept term $\beta_{0}$ is the mean outcome at age 40.

  The ❌ sentence is true of the intercept term and false of the intercept of $\mu$, so a reader who takes the second meaning reads a false claim. The [`check-avoided-words`](https://github.com/Morrison-Lab/gha/tree/main/check-avoided-words) check warns on a bare “intercept” in a line that a pull request adds ([gha#2181](https://github.com/Morrison-Lab/gha/pull/2181)).

- **Make the fitted model the subject, not the fitting procedure:** A prediction, an error, a bias and a [variance](#def-variance-expression-and-prose) are all properties of fitted models, so a sentence about them has a fitted model as its subject, and a choice among candidates is a choice among fitted models. Write “the fitted model predicts”, “the prediction of the fitted model at $x$”, and “choose among fitted models”, and never “the procedure predicts” or “choose among procedures”. Name the fitting procedure only when the sentence is about how a fitted model is built: the inputs that the procedure needs, what it costs, or an expectation over the training sets to which it is applied. In math, denote the fitted model by ${\hat{y}_{\mathcal{T}}}$, the model that the procedure produces from the training set, and reserve $g$ for the procedure itself. Where the training set is not salient, write the fitted model as $\hat{y}$ instead, the symbol that the predicted-value bullet below builds on. For example, write “the bias of the prediction $\hat{y}$”, not “the bias of $g$”.

- **Use “prediction rule” only for a fitted model in its role as a predictor:** Not every fitted model is used to predict outcomes, so “prediction rule” is a narrower term, not another name for “fitted model”. Define it in its own `#def-prediction-rule` div as a fitted model that is used to predict outcomes at a new covariate value, and link it to that definition at its first use. Write “the fitted model” for a sentence about the model itself, such as its form, its coefficients or its fit to the training set. Write “the prediction rule” only where the sentence needs the role of predicting a new outcome to tell it from other uses of the fitted model. The verb does not change the term: keep writing “the fitted model predicts”, as the bullet above requires. For example, write “the fitted model has slope 2” and “a clinic uses the prediction rule for new patients”, and not “the prediction rule has slope 2”. If the notes once defined “prediction rule” as a span inside the fitted model’s definition, keep that anchor on the new div, so that links to it still land there.

- **Write a predicted value with the predicted-value macro:** A predicted value is the fitted model applied to a covariate value, so write it with a predicted-value macro and not as the procedure applied to a covariate value and a training set. The macro `\predval` takes no argument and prints the predicted value of the outcome at the covariate value that the sentence is about. The macro `\predvalf{x}` takes a covariate value $x$ and prints the prediction $\hat{y}\mathopen{}\left(x\right)\mathclose{}$, a value of the outcome’s type. The macro `\candpredvalf{l}{x}` takes a candidate index $l$ and a covariate value $x$, and prints the prediction of candidate $l$’s fitted model at $x$. Write `\predvalf` or `\candpredvalf` whenever the equation or the sentence names the covariate value elsewhere, as [Show the argument on both sides](../chapters/notation.llms.md#exm-argument-both-sides) requires, and write its population mean over training sets as `\Epredvalf{x}`, not `\Epredval`. For example, write ${\operatorname{Bias}\mathopen{}\left({\hat{y}\mathopen{}\left(x\right)\mathclose{}}\right)\mathclose{}} = {\mu_{\hat{y}}\mathopen{}\left(x\right)\mathclose{}} - {\mu\mathopen{}\left(x\right)\mathclose{}}$, not ${\operatorname{Bias}\mathopen{}\left(\hat{y}\right)\mathclose{}} = {\mu_{\hat{y}}\mathopen{}\left(x\right)\mathclose{}} - {\mu\mathopen{}\left(x\right)\mathclose{}}$. Write `\predval` only where nothing in the equation or the sentence names the covariate value, such as “the bias of the prediction $\hat{y}$” in a sentence about predictions in general. Never write $g\mathopen{}\left(x; \mathcal{T}\right)\mathclose{}$ or $g_{\mathcal{M}}\mathopen{}\left(x; \mathcal{T}\right)\mathclose{}$.

- **Apply a function to its argument with the macro’s f form:** Where a macro names a function, such as a fitting procedure, the macro with an `f` ending applies it to its argument, so write the application with that macro and not with a hand-typed `\paren`. For example, the fitted model that $g$ gives on the training set $\mathcal{T}$ is ${g\mathopen{}\left(\mathcal{T}\right)\mathclose{}}$, and never $g\mathopen{}\left(\mathcal{T}\right)\mathclose{}$. The same holds for an operator and every delimiter macro (`\paren`, `\sb`, `\cb`, `\set`, `\abs`, `\norm` and `\angb`), and for an alias of the operator: write ${\mathbb{E}\mathopen{}\left[y\right]\mathclose{}}$, and never $\mathbb{E}\mathopen{}\left[y\right]\mathclose{}$. Before adding an f form, check that no macro already prints the notation: `\candfitted{l}` already prints the fitted model of candidate $l$, and a second macro for the same notation is not an f form. When no macro prints the notation, create the f form in the macros repository first, in the same session, then bump the pin and use it, as for any new macro. A missing f form is never a reason to type the operator and the delimiter separately.

- **Qualify “mean” and “average” as population or sample:** A bare “mean” or “average” does not say whether it is a quantity of the population or a value computed from one sample. Write “population mean” for the expected value of a distribution, and “sample mean” for the average of the observed values; write “population average” and “sample average” in the same way. Prefer “mean” with the qualifier to “average”. Keep the qualifier in each full term: “population mean squared error”, “sample root mean squared error”, “population mean absolute error” ([do not clip a term](../chapters/inclusive-writing.llms.md#do-not-clip-a-term)). A term that already says which, such as “mean function” or “running mean”, needs no extra word, and neither does expected value notation such as ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$. For example, write “the sample mean of the training outcomes estimates the population mean of the outcome”, not “the mean estimates the mean”. Drop the qualifier only when it is completely clear from context, such as inside a definition that has just said which one it concerns. When in doubt, keep it.

# 2 Examples of term definitions

Here are examples of well-defined [term](#def-term)s:

> **NOTE:**
>
> **Definition 5 (Confidence interval)** A **confidence interval** with confidence level $1 - \alpha$ for a parameter $\theta$ is an interval $[L, U]$ computed from a sample that contains $\theta$ with probability $1 - \alpha$ over repeated samples:
>
> $$\Pr(\theta \in [L, U]) = 1 - \alpha.$$

> **NOTE:**
>
> **Example 11 (A confidence interval for mean height)** If we calculate a 95% confidence interval ([Definition 5](#def-confidence-interval)) for mean height as \[165 cm, 175 cm\], we are 95% confident that the true population mean height falls within this range.

> **NOTE:**
>
> **Example 12 (A range that is not a confidence interval for the mean)** The interval from the 2.5th to the 97.5th percentile of the observed heights, \[150 cm, 190 cm\], is not a 95% confidence interval ([Definition 5](#def-confidence-interval)) for mean height. The percentile interval describes where individual heights fall, not where the population mean is likely to be, and it does not shrink as the sample grows.

> **NOTE:**
>
> **Definition 6 (Active voice)** **Active voice** is a sentence structure where the subject performs the action expressed by the verb.

> **NOTE:**
>
> **Example 13 (A sentence in active voice)** “The researcher conducted the experiment” is in active voice ([Definition 6](#def-active-voice)): the subject, “the researcher”, performs the action, “conducted”.

> **NOTE:**
>
> **Example 14 (A sentence that is not in active voice)** “The experiment was conducted by the researcher” is not in active voice ([Definition 6](#def-active-voice)). Its subject, “the experiment”, receives the action instead of performing it, so the sentence is in passive voice.

# 3 Order: general definition, then examples

When a concept has special cases, write the general definition first and compactly, then one example block per special case, ordered from the most general to the most specific. Put any commentary in a remark block after them. When the special cases have their own definitions, define the general concept first from prerequisite [term](#def-term)s defined before it, and then define the special cases after it. Do not define the general concept by listing the special-case definitions that follow it, or move the general definition after its special cases: define the prerequisite terms first (for example, define lower and upper bounds first, then define an interval as a subset of the real numbers between two bounds, possibly including one or both bounds, and then define closed, open and half-open intervals). For example, a statistics text that defines the [residual sum of squares](#def-rss) would give these blocks, in this order:

> **NOTE:**
>
> **Definition 7 (Residual sum of squares)** The **residual sum of squares** of a model fitted to data is the sum of its squared residuals:
>
> $$\text{RSS} = \sum_{i=1}^n r_i^2.$$

> **NOTE:**
>
> **Example 15 (Residual sum of squares of a straight line)** For a straight line with [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term) $\beta_{0}$ and slope $\beta_{x}$, the [fitted value](../chapters/notation.llms.md#def-fitted-value) of observation $i$ is $\beta_{0}+ \beta_{x} x_{i}$, so the [residual sum of squares](#def-rss) is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the two coefficients:
>
> $$\operatorname{RSS}\mathopen{}\left(\beta_{0}, \beta_{x}\right)\mathclose{} = \sum_{i=1}^{n} \mathopen{}\left(y_{i} - \beta_{0}- \beta_{x} x_{i}\right)\mathclose{}^2.
> \tag{2}$$

> **NOTE:**
>
> **Example 16 (Residual sum of squares of a line through three points)** Take the line with $\beta_{0}= 1$ and $\beta_{x} = 0.5$ ([Example 15](#exm-rss-line)) and the points $(0, 1)$, $(1, 2)$, and $(2, 2)$. The residuals are $0$, $0.5$, and $0$, so $\operatorname{RSS}\mathopen{}\left(1, 0.5\right)\mathclose{} = 0.25$.

> **NOTE:**
>
> **Example 17 (A sum of squares that is not a residual sum of squares)** For the same three points, the sum of squared deviations of $y_i$ from their mean, $5/3$, is $2/3$. That quantity is the total sum of squares, not the residual sum of squares ([Definition 7](#def-rss)) of the line in [Example 16](#exm-rss-three-points), because it measures spread around the mean rather than around the line’s [fitted value](../chapters/notation.llms.md#def-fitted-value)s.

The definition stays one sentence and one equation, so it still applies when the document later fits a model that is not a line. The line is a special case, so it is an example, and the numerical case is a special case of the line, so it follows the line. The counterexample comes after the examples, once the reader knows what the definition covers.

# 4 Give a defined quantity its expression and its prose reading

When a [term](#def-term) names a quantity with a mathematical form, the definition states the expression and then reads it aloud in a prose sentence that says the same thing. The expression makes the definition exact. The prose reading lets the reader check that they understood it. The two must match (see [Make the prose say what the formula says](../chapters/mathematical-writing.llms.md#make-the-prose-say-what-the-formula-says)). A term with no mathematical form, such as [active voice](#def-active-voice), keeps its prose definition alone.

> **NOTE:**
>
> **Definition 8 (Variance, with its expression and its prose reading)** The **variance** of a random variable $X$ is $${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}}.$$ In words, it is the population mean of the squared deviation of $X$ from its population mean.

> **NOTE:**
>
> **Example 18 (A definition that gives only one of the two)** “The variance is how spread out $X$ is” gives no expression, so a reader cannot compute it. “The variance is ${\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}}$” gives no reading, so a reader cannot check their understanding. [Definition 8](#def-variance-expression-and-prose) gives both.

# 5 Define an activity separately from doing it well

A [term](#def-term) that names an activity, such as fitting, estimating or generalizing, does not also name how well the activity is done. Give the activity one definition, and give the quality its own definition and its own term, such as “a good fit” or “a consistent estimator”. Three reasons:

- **The activity can be done badly.** A definition that builds the quality in, such as “an algorithm generalizes when it does well on new data”, makes “generalizes poorly” a contradiction.
- **The quality needs a criterion.** “Does well” and “good” are comparisons without a standard. State the quantity that measures the quality and the threshold or ordering applied to it.
- **Sources use the name both ways.** Name the sense that a document uses, so that a reader who knows the other sense is not misled.

> **NOTE:**
>
> **Example 19 (Estimation and a consistent estimator)** *Estimation* is the computation of a value for a parameter from a sample. An estimator is *consistent* when its estimates converge in probability to the parameter as the sample size grows. An estimator can be used to estimate, and still be inconsistent.

> **NOTE:**
>
> **Example 20 (Generalization and generalizing well)** [*Generalization*](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-generalization) is the use of a model fitted to a training set to predict the outputs of inputs outside it. A model *generalizes well* when its average prediction error on new inputs and their outputs, from the target population, is at most a stated tolerance. A model can generalize, in the first sense, and generalize poorly, in the second.

> **NOTE:**
>
> **Example 21 (Fitting and a good fit)** *Fitting* is choosing the parameter values of a model from data, for example by minimizing the [residual sum of squares](#def-rss). A *good fit* is a fitted model whose residual sum of squares is at most a stated tolerance. A line can be fitted to any data, including data that it fits badly.

# 6 Why examples matter

Examples serve several crucial purposes:

- **Concrete understanding:** Examples transform abstract concepts into tangible instances that readers can visualize and understand.

- **Verification:** Readers can work through examples themselves to verify they understand the definition or theorem.

- **Application:** Examples show how to apply definitions and theorems to solve real problems.

- **Memory:** Concrete examples are easier to remember than abstract definitions alone.

- **Boundaries:** Counterexamples show where a definition stops applying, which is where readers most often misapply it.

# 7 Common pitfalls to avoid

- **Circular definitions:** Do not define a [term](#def-term) using the term itself.

  **Incorrect:** “Conciseness is the quality of being concise.”

  **Correct:** “Conciseness is the quality of expressing ideas using only the words necessary to communicate meaning clearly.”

  Qualifying the term does not make the definition less circular. “A new observation relative to a training set is a new observation when …” still uses the term in its own definition. Define it directly instead: “A new observation relative to a training set is a covariate value and an outcome drawn from the same [population](#def-population) as the training observations and independent of them.”

- **Vague definitions:** Avoid definitions that rely on imprecise language.

  **Incorrect:** “A variable is something that can change.”

  **Correct:** “A variable is a symbol representing a value that can take on different values.”

- **A characteristic without its object:** A mode, kernel, support, maximum, or median belongs to one object, and the sentence names that object. Name the object whose definition the characteristic is stated for, such as the density [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), the distribution, the likelihood function, or the kernel, and use “of the distribution” only when the definition is for distributions. Where a text moves from a distribution to its density function, say so once rather than switching silently. A bare “the mode” leaves the reader to guess the object, and a wrong guess misattributes the characteristic: a mode is a mode of one function, and the modes of a kernel and of its density function coincide only by a theorem, not by definition.

  **Incorrect:** “The gamma distribution has the kernel $x^{a-1} e^{-x}$, so maximizing it finds the mode.”

  **Correct:** “The gamma density function has the kernel $x^{a-1} e^{-x}$, so maximizing the kernel finds the mode of the density function.” A kernel is defined for a density function, not for a distribution.

- **Missing examples:** Never leave a definition without at least one example.

- **Examples without context:** Ensure examples clearly illustrate the specific aspect of the definition they are meant to demonstrate.

# 8 Mathematical statements require examples

Mathematical theorems, lemmas, corollaries, and [postulate](#def-postulate)s should always include examples that demonstrate their application. Abstract mathematical statements become more accessible when readers can see concrete instances.

## 8.1 Using theorem environments in Quarto

When writing mathematical or technical content in Quarto, use theorem environments to demarcate and highlight the structure of your content. These environments provide consistent formatting, automatic numbering, and cross-reference capabilities.

Quarto provides built-in theorem environments including:

- `#thm-` for theorems
- `#lem-` for lemmas
- `#cor-` for corollaries
- `#prp-` for propositions
- `#cnj-` for conjectures
- `#def-` for definitions
- `#exm-` for examples
- `#exr-` for exercises
- `#sol-` for solutions, named after their exercise (`#exr-foo` and `#sol-foo`)
- `#rem-` for remarks

Choose the type of a result by the role the result plays, following the standard usage of the four names ([Wikipedia contributors 2026](#ref-wikipedia_theorem)):

- `#thm-`, a theorem: a central result of the page, one that the reader should remember and that later results build on.
- `#prp-`, a proposition: a result worth stating for its own sake, but smaller or more elementary than a theorem.
- `#lem-`, a lemma: a result stated mainly as a step in the proof of another result. A general fact extracted from a proof, as the section [Build every unit from smaller atomic units](../chapters/note-units.llms.md#build-every-unit-from-smaller-atomic-units) asks, is a lemma while proofs are its only use, and becomes a proposition once readers need it for its own sake.
- `#cor-`, a corollary: a result that follows directly from one earlier result, with little or no further proof, such as a special case of that result. Name that earlier result in the corollary’s statement or its proof.

When more than one name fits, test the names in the order corollary, lemma, theorem, proposition, and use the first one that fits. For example, on a page about [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression), the symmetry of the [logistic function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-logistic-function), ${\operatorname{expit}\mathopen{}\left(-\eta\right)\mathclose{}} = 1 - {\operatorname{expit}\mathopen{}\left(\eta\right)\mathclose{}}$, is a proposition. The identity is elementary, but readers need it for its own sake, because it shows that the model treats the two classes alike. State each result once, with one type, and link to that div instead of restating the result under another type.

See the [Quarto documentation on theorems and proofs](https://quarto.org/docs/authoring/cross-references.html#theorems-and-proofs) for complete details.

**Example syntax:**

``` markdown
::: {#thm-pythagorean}

## Pythagorean theorem

In a right triangle,
the square of the hypotenuse equals the sum of squares of the other two sides:

$$a^2 + b^2 = c^2.$$

:::
```

This produces automatically numbered output like “Theorem 2.1 (Pythagorean theorem)” and can be referenced elsewhere in your document using `@thm-pythagorean`.

## 8.2 Example: Pythagorean theorem

> **NOTE:**
>
> **Theorem 1 (Pythagorean theorem)** In a right triangle, the square of the hypotenuse equals the sum of squares of the other two sides:
>
> $$a^2 + b^2 = c^2.$$

> **NOTE:**
>
> **Example 22 (Pythagorean theorem example)** For a triangle with sides 3, 4, and 5:
>
> $$\begin{aligned}
>   3^2 + 4^2 &= 9 + 16 \\
>   &= 25 \\
>   &= 5^2.
> \end{aligned}$$

> **NOTE:**
>
> **Definition 9 (Postulate (axiom))** A **postulate** (or **axiom**) is a statement accepted as true without proof, serving as a starting point for further reasoning.

> **NOTE:**
>
> **Example 23 (Euclid’s parallel postulate)** Through a point not on a line, exactly one line can be drawn parallel to the given line.
>
> If we have line $L$ and point $P$ not on $L$, only one line through $P$ will never intersect $L$.

# 9 Presenting a derivation: exercise, solution, theorem, proof

In teaching material, present a derivation as one or more exercises, each followed by its solution, then the theorem that records the result, with a short proof that cites the exercises. The reader encounters the question before the answer, can try each step before reading it, and can find the result itself without searching through the working.

Follow these principles:

- **One exercise per step.** Split a long derivation into exercises a reader can attempt one at a time, such as each partial derivative, then solving the resulting equations, then checking the second derivative. Title each exercise by the subgoal that it reaches, such as “Solving the score equation”, so that the titles alone outline the derivation. Labeling the subgoals of a worked example is one of the instructional principles of worked-examples research ([Atkinson et al. 2000](#ref-atkinson2000)).
- **The solution follows its exercise.** Put each solution directly after its exercise, and give it an id named after the exercise (`#exr-foo` and `#sol-foo`), so a reader who wants to check one step can find its working.
- **The theorem states the result; the proof cites results.** The theorem gives the result in prose and as a display equation. Its proof is a few sentences that cite the results it rests on, not a second copy of their working. A proof that does no derivation of its own is one line citing the solution of the exercise that asks for the result, and every later argument cites the theorem, never the solution (see [Cite results, not solutions](../chapters/mathematical-writing.llms.md#cite-results-not-solutions)).
- **Define notation first.** Introduce any notation the exercises use in its own definition before them, not inside the theorem that follows them.
- **One operation per line.** Inside each solution, write every displayed line with a single operation and its justification (see [One operation per step](../chapters/notation.llms.md#one-operation-per-step)).
- **One result per theorem.** Give each theorem, corollary or lemma block a single result, with its own exercise and proof. Two results joined by a semicolon, or set side by side in one display equation, usually belong in two blocks: each can then be cited on its own, and each proof cites only the result it rests on.
- **Start from the side that simplifies.** When a derivation would add and subtract a term to turn one side into the other, start from the other side instead. Simplifying an expression needs only definitions and algebra, while adding and subtracting a term asks the reader to accept a step whose purpose shows only later: the term comes out of nowhere. A step can hide the move inside a square, as in rewriting ${\mathopen{}\left(Y- \hat{y}\right)\mathclose{}}^{2}$ by adding and subtracting the average fit, or inside parentheses, as in writing an outcome as its mean plus the outcome minus its mean. Reversing the direction usually removes the step. Another route is to solve a definition for the term you want: add $\mu_i$ to both sides of $\varepsilon_i = Y_i - \mu_i$, then simplify the right-hand side to $Y_i$, one operation per line. Adding a term to both sides of an equation is an ordinary step, not the pattern to avoid. gha’s [`check-derivations`](https://github.com/Morrison-Lab/gha/tree/main/check-derivations) fails such a step in a checked derivation, whatever its justification says, and `check-avoided-words` flags the phrase “adding and subtracting” on any page.

> **NOTE:**
>
> **Definition 10 (Sample mean)** The **sample mean** of numbers $x_1, \ldots, x_n$ is their average:
>
> $${\bar{x}}:= \frac{1}{n} \sum_{i=1}^n x_i.$$

> **NOTE:**
>
> **Exercise 1 (Deviations from the mean)** Let ${\bar{x}}$ be the [sample mean](#def-sample-mean) of $x_1, \ldots, x_n$. Show that
>
> $$\sum_{i=1}^n (x_i - {\bar{x}}) = 0.$$

> **NOTE:**
>
> *Solution 1*. $$\begin{aligned}
> \sum_{i=1}^n (x_i - {\bar{x}})
> &= \sum_{i=1}^n x_i - \sum_{i=1}^n {\bar{x}}
> && \text{(distribute the sum over the terms)}\\
> &= \sum_{i=1}^n x_i - n {\bar{x}}
> && \text{(sum of a constant)}\\
> &= n {\bar{x}}- n {\bar{x}}
> && \text{(}\sum_{i} x_i = n {\bar{x}}\text{, by the definition of } {\bar{x}}\text{)}\\
> &= 0
> && \text{(subtract)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 2 (Deviations from the mean sum to zero)** The deviations of numbers $x_1, \ldots, x_n$ from their [sample mean](#def-sample-mean) ${\bar{x}}$ sum to zero:
>
> $$\sum_{i=1}^n (x_i - {\bar{x}}) = 0.$$

> **NOTE:**
>
> *Proof*. [Solution 1](#sol-sum-deviations) derives this [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result).

> **NOTE:**
>
> **Example 24 (Deriving an equality from the side that simplifies)** Suppose an outcome $Y_i$ has mean $\mu_i$ and deviation $\varepsilon_i := Y_i - \mu_i$, and a derivation needs $Y_i = \mu_i + \varepsilon_i$.
>
> > ❌ $$\begin{aligned}
> > Y_i
> > &= Y_i - \mu_i + \mu_i
> > && \text{(add and subtract } \mu_i\text{)}\\
> > &= \varepsilon_i + \mu_i
> > && \text{(definition of } \varepsilon_i\text{)}\\
> > &= \mu_i + \varepsilon_i
> > && \text{(reorder the terms)}
> > \end{aligned}$$
> >
> > ✅ $$\begin{aligned}
> > \mu_i + \varepsilon_i
> > &= \mu_i + (Y_i - \mu_i)
> > && \text{(definition of } \varepsilon_i\text{)}\\
> > &= \mu_i + Y_i - \mu_i
> > && \text{(remove the parentheses)}\\
> > &= Y_i + \mu_i - \mu_i
> > && \text{(reorder the terms)}\\
> > &= Y_i + (\mu_i - \mu_i)
> > && \text{(group the last two terms)}\\
> > &= Y_i + 0
> > && \text{(} a - a = 0\text{)}\\
> > &= Y_i
> > && \text{(} a + 0 = a\text{)}
> > \end{aligned}$$
>
> The ❌ version’s first line adds a term the reader has no reason to expect. The ✅ version starts from $\mu_i + \varepsilon_i$, which a definition expands, and every line after that rewrites or simplifies what is already there. The ✅ version is longer because it gives a line to each step that a single “cancel” justification would hide (see [One operation per step](../chapters/notation.llms.md#one-operation-per-step)).

> **NOTE:**
>
> **Example 25 (Splitting a theorem that states two results)**  
>
> > ❌ **Theorem.** Each outcome is its mean plus its deviation; given the covariates, each deviation is Gaussian with mean 0: $$Y_i = \mu_i + \varepsilon_i,
> > \qquad
> > \varepsilon_i \mid X_i = x_i \sim \text{N}(0, \sigma^2).$$
> >
> > ✅ **Theorem 1.** Each outcome is its mean plus its deviation: $$Y_i = \mu_i + \varepsilon_i.$$
> >
> > **Theorem 2.** Given the covariates, each deviation is Gaussian with mean 0: $$\varepsilon_i \mid X_i = x_i \sim \text{N}(0, \sigma^2).$$
>
> The first result is algebra from the definition of $\varepsilon_i$; the second needs the model’s distribution. In separate blocks, each gets the proof it needs, and a later step that uses only the first can cite only the first.

Back to top

## References

Atkinson, Robert K., Sharon J. Derry, Alexander Renkl, and Donald Wortham. 2000. “Learning from Examples: Instructional Principles from the Worked Examples Research.” *Review of Educational Research* 70 (2): 181–214. <https://doi.org/10.3102/00346543070002181>.

Wikipedia contributors. 2026. *Theorem — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Theorem#Terminology>.
