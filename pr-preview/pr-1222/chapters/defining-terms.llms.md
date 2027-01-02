# Defining terms clearly

Code

Published

Last modified: 2027-01-02 01:45:15 (PST)

> **NOTE:**
>
> Three AI tools drafted this chapter. GitHub Copilot drafted the first version. Most of “Why examples matter” and “Mathematical statements require examples” remains from it, as do shorter passages in other sections. Antigravity, a coding tool made by Google, drafted some of the advice on the order of definitions in the introduction, “Guidelines for defining terms”, and “Order: general definition, then examples”. Claude, an AI model made by Anthropic, drafted the rest. It also revised some of the text by the other two tools. The author reviews each change to the chapter before it is published.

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

The [Naming terms](../chapters/naming-terms.llms.md) chapter gives the rules for synonyms and for names that mislead, and for keeping one definition of each concept. The [Linking terms and making assumptions explicit](../chapters/referring-to-terms.llms.md) chapter gives the rules for linking a [term](#def-term) to its definition, and for stating each fact that a sentence relies on. The [Naming statistical quantities](../chapters/statistical-terms.llms.md) chapter adds rules for statistical terms, such as “error” and “mean”. Follow these principles when introducing new terms.

## 1.1 Giving each term its own definition

### 1.1.1 Provide explicit definitions

State clearly what a term means, rather than assuming readers will understand from context.

### 1.1.2 Define terms at first use

Place the definition of a term before the first definition, theorem or passage that relies on it, so that every link to a definition points backward rather than forward (see [Avoid forward references](../chapters/organizing-a-document.llms.md#avoid-forward-references)). When a definition or theorem uses a term whose definition comes later in the document, reorder the content so the definition comes first. When there is no good way to reorder the content, keep the forward reference and its hyperlink, and say that the definition comes later. Never remove the hyperlink to hide the forward reference.

### 1.1.3 Give each term its own definition block

In a Quarto document, put every definition in its own `#def-` div (see [Using theorem environments in Quarto](#using-theorem-environments-in-quarto)), one term per div, with commentary after the div rather than inside it, in a remark block (`#rem-`) when it is about the concept. Never nest one theorem-type block (any of the prefixes listed in [Using theorem environments in Quarto](#using-theorem-environments-in-quarto), such as `#def-`, `#exm-`, `#exr-`, `#sol-`, or `#rem-`) inside another. Give each its own div, in order. A bolded term in running prose is usually an inline definition that belongs in a div, including a term defined in passing. Give closely related terms separate divs too: only full synonyms share one (see the [Name the synonyms](../chapters/naming-terms.llms.md#name-the-synonyms) section of the next chapter). For example, the left and right distributive laws are two properties, each with its own identifier, example and exercise, so define them in two divs. A reader who needs one of them can then link to exactly that one.

> **NOTE:**
>
> **Example 5 (Splitting two related definitions)**  
>
> > ❌ **Definition (distributive laws).** Multiplication *distributes over addition on the left* if $a(b + c) = ab + ac$ and *on the right* if $(a + b)c = ac + bc$.
> >
> > ✅ **Definition (left distributivity).** Multiplication *distributes over addition on the left* if $a(b + c) = ab + ac$ for all $a$, $b$ and $c$.
> >
> > ✅ **Definition (right distributivity).** Multiplication *distributes over addition on the right* if $(a + b)c = ac + bc$ for all $a$, $b$ and $c$.
>
> The first block cannot be linked to as “left distributivity” without also pointing at the other law, and one example cannot illustrate both. For numbers, right distributivity follows from left distributivity because multiplication commutes, so one example checks both. Matrix multiplication does not commute, so establishing one law does not establish the other, and each needs its own example.

### 1.1.4 Give every key term a formal definition in a `#def-` div

A term that the document relies on needs its own definition div, even if an exercise, a solution, an example or a sentence of prose has already explained it. An explanation inside an exercise or solution cannot be linked to as a definition, and a student who skips the exercise never sees it. Find the gaps by listing the terms the document uses, such as the bolded phrases and the terms in section titles, and checking that each one has a `#def-` div, or a link to the page that has one. This extends the rule in the [Give each term its own definition block](#give-each-term-its-own-definition-block) section from terms defined in passing to terms explained only in exercises. For example, if “loss function” first appears in an exercise that asks students to compute one, add a `#def-loss-function` div before the exercise, and link the exercise’s mentions to it.

### 1.1.5 Don’t nest definitions

A definition whose statement names a further [term](#def-term), such as a label on one of its conditions, an italicized name in a list, or “is called *X*”, defines that term inside itself. Define each such term in its own sibling `#def-` div, before the definition that uses it, and state that definition in terms of it, linking it. For example, a [definition of a linear map that labels its two conditions *additivity* and *homogeneity*](https://github.com/Morrison-Lab/mds/issues/710) nests two definitions. Define an additive function and a homogeneous function in their own divs, then define a linear map as a function that is both.

> ❌ **Definition (linear map).** A function $f$ is a *linear map* if $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) = f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) + f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ (*additivity*) and $f(c\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = c f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ (*homogeneity*).
>
> ✅ **Definition (linear map).** A function $f$ is a *linear map* if it is both additive and homogeneous.

### 1.1.6 Put only the defining statement in a definition block

Definitions should be brief and focused, using only the words necessary to convey the meaning. A definition block holds the defining statement, with no examples, special cases, motivation, or caveats. It may carry an optional schematic that shows the general idea (see the [Follow every definition with an example that has a figure](#follow-a-definition-with-a-figured-example) section, later in this chapter), and the HTML comments that exempt it from checks, listed in that section. The reader never sees these comments.

### 1.1.7 Say what a name refers to when the definition does not show it

Some definitions never show what the [term](../chapters/defining-terms.llms.md#def-term)’s name refers to. Say what it refers to in a remark right after the definition, and cite a source for it. A reader who cannot connect a name to its meaning has to memorize the pair. The remark is also the place to say that a name is misleading.

> **NOTE:**
>
> **Example 6 (The name “regression”)**  
>
> A definition of a [linear regression model](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) says how the mean of an outcome depends on the inputs. The definition does not say what regresses. A remark after it can:
>
> > ✅ “[Regression](https://en.wiktionary.org/wiki/regression)” means a return to an earlier state. Galton ([1886](#ref-galton1886regression)) used the word for a pattern in human heights: the children of very tall parents were tall too, but on average they were closer to the average height than their parents were. The name now covers models of any outcome, whether or not anything returns to an average.
>
> The remark tells the reader what the word once described, and it warns against looking for a return to an average in every [regression model](https://morrison-lab.github.io/rme/chapters/Intro-to-GLMs.html#def-regression-model).

If the name is a person’s name, say who the person is, with a link. When several equivalent definitions are available, first [choose the one that the name means](#choose-the-definition-the-name-means). That choice can make the remark unnecessary.

## 1.2 Wording the definition

### 1.2.1 Open a definition with the bold term as its subject

Start the sentence with the term, then state what it is, and put the defining expression after that sentence. For example, write “The **[variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance)** of a random variable $X$ is the [population](#def-population) mean of the squared deviation of $X$ from its population mean,” followed by the equation ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}}$. Do not open with the expression and name the term afterward, as in “${\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}}$ is the variance of $X$.” A reader who looks up a term should find the term first, and the definition then reads as one statement about that term.

### 1.2.2 Define a term by what it is, not by what it does

After the term, the defining sentence names the category of what the term refers to, such as a set, a number, or a process, then says which members of that category the term covers (Ezra, 2026-12-21, on [mcs#458](https://github.com/Morrison-Lab/mcs/issues/458)). For example, define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from a first set to a second set as a subset of the Cartesian product of the first set with the second that holds, for each element of the first set, exactly one ordered pair whose first entry is that element. Do not define it as something that “assigns to each element of the first set exactly one element of the second”: that sentence says what a function does, and leaves the reader to guess what kind of object a function is. Put what the term does, such as “a function maps each input to one output,” in a remark after the definition. The definition of a term for an activity says which activity it is, as in “*Estimation* is the computation of a value for a parameter from a sample” ([Example 20](#exm-activity-quality-estimation)).

Writers often leave out the category when the term names something with parts or steps:

- ❌ “A truth table has one row for each combination of truth values.”
- ✅ “A truth table is a table that has one row for each combination of truth values.”

In the same way, say that a Venn diagram is a diagram, and that a proof by contradiction is a proof, before saying what each one draws or shows.

Two kinds of term have no category to name, and their definitions state something else first ([psw#1119](https://github.com/Morrison-Lab/psw/issues/1119)):

- **A property or a relation:** say what the term applies to. For example, a definition that opens “A set is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) if” names the kind of object that can be countable, and one that opens “An integer [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides) another integer if” names both of the objects that the relation compares.
- **A starting point:** say that the definition is informal. A few terms, such as [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set), come before every term that could serve as their category. Describe such a term in everyday words, as in “Informally, a set is a collection of distinct objects.”

### 1.2.3 Name a function’s inputs as arguments, and make the analyst’s choice the subject

Do not say that a function’s inputs “vary”. The word suggests that they are random variables (Ezra, 2026-11-19, on lds#3003). Do not call the data “fixed” or “held fixed” either, because that is idiom and not a term. Say what the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) takes as arguments instead. When the analyst picks the object being defined, such as an objective function, a loss function, or a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior), open the definition with that choice, and say “optimizes” in place of “minimizes or maximizes.” For example, write “An objective function is a function of a model’s parameters that we choose, and that training then optimizes. Its only arguments are the parameters, although its defining expression can use the data.” Do not write “the quantity training optimizes as the parameters vary while the data are fixed.” That sentence hides the analyst’s choice, makes the parameters sound random, and leaves the reader to guess what “fixed” means.

### 1.2.4 Define a term directly, not as a modification of another term

State what the term is, in its own words and symbols. Do not make the reader recall a different term and then apply a list of changes to it. For example, define the expected prediction error as the population mean of the squared prediction error over training sets and new observations, rather than as “the sample mean squared error of predictions, with the average over observations replaced by an expectation”. The second wording makes the reader build a term that the definition then discards. Link a related term when it helps, and relate the two in an example or a remark after the definition.

### 1.2.5 Make a definition as concise as possible

State the [term](#def-term) with the fewest words and symbols that fix it exactly. Build on terms that are already defined, and link them, instead of spelling out again what they mean. For example, define a mode of a distribution as an element of the [argmax](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmax) of its density or mass [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), not by writing out the inequality that the argmax stands for. The inequality belongs in the definition of the argmax, which the reader can follow the link to. A definition that restates a linked term is longer to read and drifts from the original if either changes.

### 1.2.6 Say in prose whether “is” defines or asserts

In mathematics, $\stackrel{\text{def}}{=}$ marks a definition and $=$ marks a result. Prose often puts the verb “is” in place of both symbols. Grammar has a name for this use of “is”:

> **NOTE:**
>
> **Definition 3 (Copula)** A **copula** is a word, in English usually a form of the verb “to be”, that links the subject of a sentence to a description of it ([Wiktionary contributors 2026](#ref-wiktionary_copula); [Wikipedia contributors 2026a](#ref-wikipedia_copula_linguistics)).

> **NOTE:**
>
> **Example 7 (“Is” as a copula)**  
>
> In “the estimate is biased”, “is” is a [copula](#def-copula): it links “the estimate” to its description, “biased”.

> **NOTE:**
>
> **Example 8 (“Is” as a helping verb)**  
>
> In “the estimate is shrinking”, “is” is not a [copula](#def-copula): it helps another verb, “shrink”, to form “is shrinking”.

A sentence whose verb is the [copula](#def-copula) “is” can state a definition or a result. Inside a definition div, the bold [term](#def-term) with “is” defines it, as $\stackrel{\text{def}}{=}$ does. Outside one, write “is defined as” when a sentence restates a definition, and link that definition. When two concepts that each have their own definition turn out to agree, write “equals” or “is the same as”, and link the result that proves it. A bare “is” between two defined concepts leaves the reader to guess whether the sentence is a definition or a claim that needs a proof.

> ❌ [Cross-entropy loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-cross-entropy-loss) is [log loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-log-loss).
>
> ✅ [Cross-entropy loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-cross-entropy-loss) [equals](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#thm-cross-entropy-loss-is-log-loss) [log loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-log-loss).

Each loss has its own definition, so the ✅ sentence links the theorem that proves they agree.

Neither “is defined as” nor “equals” is an inflated copula such as “serves as”, so the rule keeps the plain verbs that [Avoiding clichés](../chapters/avoid-cliches.llms.md) asks for.

### 1.2.7 Tell a definition apart from a way to compute it

A definition says what a quantity is. An [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm), a computing formula, or a piece of code is one way to find its value. One quantity can have many such ways, and each one can be wrong, so a reader needs to know which text fixes the meaning and which text needs a check against it.

- State what the quantity is in its definition div.
- Put a way to compute it in a block of its own, and write “computes” there, not “is”. When the reason that this way gives the right value is not plain, prove the claim or cite a proof.
- When you define a [term](#def-term) with a sentence and equations, make both of them say what the quantity is. A recursive definition needs this care most, because its equations look like a program.
- Do not introduce code as the definition of a mathematical quantity.

> ❌ In R, the definition of the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of a number is `sqrt(x^2)`.
>
> ✅ The R code `sqrt(x^2)` computes the absolute value of a number whose square neither overflows nor underflows.

The ❌ sentence makes the code the authority, so it leaves no way to say that the code is wrong. For `x <- 1e200`, the code returns `Inf`, because the square is larger than the largest number that R can store. For `x <- 1e-200`, it returns 0, because the square is too close to 0 for R to store. The ✅ sentence can say where the code fails, because the definition stands apart from the code.

> ❌ The greatest common divisor of two positive integers is the last nonzero remainder in [Euclid’s algorithm](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-euclids-algorithm).
>
> ✅ The greatest common divisor of two positive integers is the largest integer that [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides) both.

The ❌ sentence hides the meaning. After the ✅ definition, a remark can say that Euclid’s algorithm computes the greatest common divisor.

A recursive definition is still a definition when it fixes the value at every input. The [factorial](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#def-factorial) is one example: the factorial of 0 is 1, and the factorial of a positive integer is that integer times the factorial of the integer before it. A function in R that calls itself in the same pattern computes the factorial while R can store its value, and so does a loop that never calls itself.

## 1.3 Choosing what the definition rests on

### 1.3.1 Among equivalent definitions, choose the one that the name means

When a concept has several equivalent definitions, define it by the one most directly tied to the plain-language meaning and the etymology of its name (Ezra, 2026-12-09). State each other definition as a result (a theorem, lemma, corollary, or proposition) after the definition, with its proof or a citation of one. For example, *[congruent](https://en.wiktionary.org/wiki/congruent)* comes from the Latin *congruere*, “to agree”, so define integers $a$ and $b$ to be congruent modulo $n$ when they leave the same remainder on division by $n$, and state as a theorem that the congruence holds exactly when $n \mid(a - b)$. The divisibility form is shorter and is easier to use in proofs, but it does not say in what way $a$ and $b$ agree. With the remainder form, the name tells the reader what the definition says, and each other form comes with the proof that it describes the same concept. As of 2026-12-22, mcs [defines congruence](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-congruence) by remainders. When the name’s meaning does not pick one form, for example because the name is a person’s name, choose by the rule for equivalent defining [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression)s in the [Write the defining expression with the highest-level macros available](#use-the-highest-level-macros) section, later in this chapter.

### 1.3.2 Define a set by one of the two kinds of description

Many definitions say which elements a set holds, and they do it in one of two ways (Ezra, 2026-12-15). An [implicit description](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#def-implicit-description), also called a constraint-based description, gives a test that the elements pass, such as a [hyperplane](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-hyperplane) written as the set of points $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + \beta_{0}= 0$ for a nonzero coefficient vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$. A [generative description](https://morrison-lab.github.io/mcs/chapters/set-proofs.html#def-generative-description), also called a parametric or explicit description, gives a rule that builds each element from free parameters, such as the same hyperplane written as one point on it plus every linear combination of a set of linearly independent direction vectors, one fewer than the number of coordinates. The two suit different tasks:

- **Implicit:** testing whether a given point is in the set, combining conditions, and telling which side of a boundary a point lies on.
- **Generative:** listing, sampling, or drawing elements, and reading off the dimension of a flat set, such as a line or a hyperplane, as the number of linearly independent directions its rule combines.

Give each set one definition, in the description that the [rule on equivalent definitions](#choose-the-definition-the-name-means) picks. When the name’s meaning does not pick one, choose the description that the text’s later results use most. State the other description as a theorem right after the definition, with a proof that both describe the same set and an example, with a figure of both descriptions when the set can be drawn. For example, a text on classifiers defines a hyperplane implicitly, because its [normal vector](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-normal-vector), its margins, and its half-spaces all come from the equation, and states the parametric form as a theorem. A text on drawing surfaces in three dimensions may define a plane generatively instead. A term with two definitions leaves the reader unsure which one a proof relies on.

### 1.3.3 Define a concept from its primary objects

A concept has primary objects, the parts it is made of, and a definition says what the concept is in those objects. A relationship to another concept is a fact about the concept, and it belongs in a result. For example, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [random vector](https://morrison-lab.github.io/pds/random-vectors.html#def-random-vector) whose elements have finite, positive variances. The correlation [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has one row and one column for each element, in the order of the elements, and each entry is the [correlation](https://morrison-lab.github.io/pds/variance-covariance.html#def-correlation) between its row’s element and its column’s element. Dividing each element of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ by that element’s [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) gives a rescaled vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Z}}\vphantom{Z}}$. The [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Z}}\vphantom{Z}}$ equals the correlation matrix of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, because rescaling the elements divides each covariance by both standard deviations, which gives a correlation. That equality is a theorem. Defining the correlation matrix as the covariance matrix of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Z}}\vphantom{Z}}$ makes the reader define $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Z}}\vphantom{Z}}$ and its covariance matrix first, and hides what the entries of the correlation matrix are. The definition div then holds only the definition and the other names and symbols for the concept:

- **Commentary:** a sentence that says how the concept extends or resembles another concept goes in a remark after the definition.
- **A result:** a relationship that can be proved goes in a theorem after the definition.

### 1.3.4 Define a statistical model by its distribution

Define a regression model by the distribution of the outcome conditional on the covariates, centered on a named mean [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). For example, define simple linear regression as $Y_i \mid X_i = x_i \sim \text{N}(\mu_i, \sigma^2)$, independently, with $\mu_i := \mu(x_i)$ and $\mu(x) := \beta_0 + \beta_x x$. Then define the deviation $\varepsilon_i := Y_i - \mu(x_i)$, and state $Y_i = \mu_i + \varepsilon_i$ with $\varepsilon_i \mid X_i = x_i \sim \text{N}(0, \sigma^2)$ as a result proved from those definitions. Writing the model as “$Y_i = \beta_0 + \beta_x x_i + \varepsilon_i$ with Gaussian errors” makes the definition rest on a quantity that has not been defined yet, and hides that the model is a statement about the outcome’s distribution.

### 1.3.5 Define a probability distribution by its density or mass function

Define a named distribution directly, by its probability density [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) (pdf) or probability mass function (pmf) and its support. State any relationship to other distributions as a theorem proved from those definitions. For example, define the chi-square distribution with $\operatorname{df}$ degrees of freedom by its probability density function

$$f(x) := \frac{x^{\operatorname{df}/2 - 1} \text{e}^{-x/2}}{2^{\operatorname{df}/2}\,\Gamma\mathopen{}\left(\operatorname{df}/2\right)\mathclose{}}, \quad x \in (0, \infty), \tag{1}$$

and state as a theorem that, for a positive integer $\operatorname{df}$, the sum of the squares of $\operatorname{df}$ independent standard Gaussian random variables has this distribution. The density function is defined for every real $\operatorname{df}> 0$. The theorem covers only integer $\operatorname{df}$. Defining the chi-square distribution as that sum turns a result into a definition, and leaves the reader without the density function that later calculations need.

### 1.3.6 Define in the most general form the document needs

State the concept at the level of generality the rest of the document relies on, not just for the first case the reader encounters. For example, define the residual sum of squares as the sum of squared residuals of any fitted model, not as a formula for a straight line. A definition tied to one special case has to be restated, or silently stretched, the first time the document needs the general case.

### 1.3.7 State only the conditions a definition uses

An assumption that a later result needs belongs in that result’s hypotheses, not in the definition. For each condition in a definition, ask what breaks without it. If nothing breaks, remove the condition, along with any proof step that cites it (Ezra, 2026-11-12). For example, the bias of a prediction is the expected value of its prediction error, where the error compares the prediction with a new outcome. [Linearity of expectation](https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation) splits that expected difference whatever the joint distribution of the training set and the new outcome, so the definition needs no independence between them. The bias-variance decomposition uses that independence, so its hypotheses state it.

> ❌ The bias is the expected value of the prediction error, where the new outcome is independent of the training set.
>
> ✅ The bias is the expected value of the prediction error.

## 1.4 Compare a definition with published ones before you settle it

Before you write a definition, or change what an existing one requires, read how at least two sources published outside your group define the same [term](#def-term). Read the Wikipedia article, when there is one, and at least one textbook or other reference work in the field. A definition can read well on its own and still leave out a condition that other sources state, and a second source catches a gap that the first one shares.

Compare your version with each source on three questions:

- **What it requires**: which conditions does one definition have that the other lacks?
- **What it covers**: is there an object that fits one definition and not the other? Try the smallest cases, such as an empty set, a list with one entry, or the number 0.
- **What it takes as given**: which assumptions and earlier terms does each definition name?

When the definitions describe the same objects, choose among them by [the rule on equivalent definitions](#choose-the-definition-the-name-means). When they describe different objects, either correct yours or keep the difference on purpose. Say in a remark after the definition what differs and why, because a reader who looks the term up will find the other version.

> ❌ A proof of a proposition is a finite list of [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition)s that ends with the proposition, in which each statement is an assumption, an [axiom](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-axiom), or a consequence of earlier statements.
>
> ✅ A proof of a proposition from a set of assumptions is a finite list of statements that ends with the proposition, in which each statement is one of those assumptions, an axiom, or a consequence of earlier statements.

The ❌ definition never says which assumptions a proof may use. Every proposition then has a proof: the list that holds only that proposition, labeled “assumption”. Under the ✅ definition, that list proves the proposition only from itself, and the phrase “from a set of assumptions” makes the writer say so.

The sentence in which Wikipedia defines a formal proof also allows “an assumption” without saying which ([Wikipedia contributors 2026b](#ref-wikipedia_formal_proof)). Only a later sentence, on proofs whose set of assumptions is empty, hints at the gap. Two textbooks show it in the definition itself. One defines a proof as a chain of deductions “from a base set of axioms” ([Lehman et al. 2015](#ref-lehman2015mathematics)). The other calls a formal proof a “derivation”, and defines each one as starting from a named set of formulas ([Open Logic Project 2026](#ref-openlogic_derivation)).

When no source defines the term, because you made up its name, search for the concept under other names first. If the concept has an established name, use that name.

## 1.5 Writing the defining equation

### 1.5.1 State technical definitions and results in both prose and a display equation

Give a quantitative term, or a theorem or corollary, a one-sentence prose statement and the formula it stands for as a display equation, in the same definition or theorem block. Together the sentence and the formula are the statement. A formula left inline in the sentence is easy to miss and hard for later derivations to point to. The prose tells the reader what the quantity means. The formula makes it exact and lets later derivations cite it. For example, define the ordinary least squares estimate of a [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}$ as “a value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}$ that minimizes the [residual sum of squares](https://morrison-lab.github.io/sds/correlation-regression.html#def-rss)” *and* as

$$\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}}\in \arg \min_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}} \operatorname{RSS}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\theta}}\vphantom{\theta}}), \tag{2}$$

not with only one of the two. Build the formula from terms already defined, rather than expanding them again: once the residual and total sums of squares are defined, write

$$R^2 := 1 - \frac{\text{RSS}}{\text{TSS}},$$

not the two sums that RSS and TSS stand for.

### 1.5.2 Put only the defining equation in a definition

A definition div displays one equation, the one that links the symbol of the defined [term](#def-term) to its definitional expression. It does not display a chain of equal expressions, and it does not display an equivalent form. It does not state that the defined concept is the same as, or equivalent to, another concept either. State each equality between expressions, and each equivalence between concepts, in its own result (a theorem, lemma, corollary or proposition) after the definition. The one exception is an equality between the same characteristic of two variables. State that equality before the definition of the symbol that the two share, as the [Writing the same characteristic of two variables](../chapters/notation.llms.md#writing-the-same-characteristic-of-two-variables) section says. For example, first state the result ${{\operatorname{Var}\mathopen{}\left(\varepsilon \mid X= x\right)\mathclose{}}} = {{\operatorname{Var}\mathopen{}\left(Y \mid X= x\right)\mathclose{}}}$. Then define the [residual variance](https://morrison-lab.github.io/lds/chapters/noise.html#def-residual-variance) at $x$ with the one equation ${{\sigma^2\mathopen{}\left(x\right)\mathclose{}}} = {{\operatorname{Var}\mathopen{}\left(\varepsilon \mid X= x\right)\mathclose{}}}$. A definition that also shows $= {{\operatorname{Var}\mathopen{}\left(Y \mid X= x\right)\mathclose{}}}$ asserts a result without a statement or a proof, and the reader cannot tell which equality is the definition. The same holds for a sentence: a definition that adds “equivalently, the variance of the outcome given the covariates” states a result, so it belongs in one.

### 1.5.3 Give every equation in a definition a left-hand side

Each display in a definition div puts the symbol of the defined [term](#def-term) on its left. For example, define the per-observation [cross-entropy loss](https://morrison-lab.github.io/lds/chapters/logistic-regression-fitting.html#def-cross-entropy-loss) with the display $\ell_{i} = {\mathbb{H}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}}_{i}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_{i}\right)\mathclose{}}$, not with the bare expression ${\mathbb{H}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{p}}\vphantom{p}}_{i}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}_{i}\right)\mathclose{}}$. A display that holds only an expression gives the term no symbol, so later pages cannot use it, and the reader cannot tell what the expression defines. gha’s [`check-definition-equations`](https://morrison-lab.github.io/gha/reference/check-definition-equations.html) fails a definition display with no relation symbol. The same holds in a table: a formula in a “Definition” column puts the symbol of its term on the left, unless another column shows that symbol.

### 1.5.4 Write both sides of a definition in the same notation

The symbol on the left names an object, and the right side expands that object’s own definition. It does not describe the object in another way, because the step from one description to the other is a result. For example, with the conditional expectation [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mu$ and its prediction error ${\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}$, define the residual risk as ${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$, not as ${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$. The second form spells the function $\mu$ out on the right but names it on the left, so a reader cannot tell whether the two sides describe the same object. Derive the second form from the first in a proof.

### 1.5.5 Write a definition with an expectation operator where one fits

When a quantity is a probability-weighted sum, or a probability-weighted integral, of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a random variable, define it as the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of that function, not as the sum, or the integral, written out. The expectation operator already stands for the sum when the variable is discrete and for the integral when it is continuous, so one definition covers both and need not repeat the support. For example, define the entropy of a discrete random variable $X$ with mass function $p$ as

$${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[-\log p(X)\right]\mathclose{}},$$

not as $-\sum_x p(x) \log p(x)$ with a note that the sum runs over the $x$ with $p(x) > 0$. The [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) sums over the possible values of $X$, which are the values $x$ with $p(x) > 0$, so $-\log p(x)$ is defined at each of them. Likewise, define the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of any random variable $X$ as

$${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}},$$

not as a sum for one case and an integral for the other. The expanded sum or integral belongs in a result that follows from the definition of [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation). Keep the sum or integral when no expectation expresses the quantity, or when the definition is the one that defines [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) itself.

### 1.5.6 Write the defining expression with the highest-level macros available

Write each quantity in the defining expression with the [semantic macro](../chapters/notation.llms.md#using-shared-macros) of the highest-level concept that names it, such as `\entropyf{X}` for an entropy, not with the lower-level expression that the macro stands for. Among equivalent defining expressions that the name’s meaning does not choose between (see [the rule on equivalent definitions](#choose-the-definition-the-name-means)), choose the one that makes the most important property visible. For example, define the [mutual information](https://morrison-lab.github.io/itds/entropy.html#def-mutual-information) of discrete random variables $X$ and $Y$ as

$$I(X; Y) \stackrel{\text{def}}{=}{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}},$$

which is symmetric in $X$ and $Y$ at a glance, and not as ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}$ or as a sum over the joint mass [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). The other forms are results that follow from the definition.

A right side that is only the name or symbol of another defined quantity makes the new [term](#def-term) a second name for that quantity. Unless the two terms are [synonyms](../chapters/naming-terms.llms.md#name-the-synonyms), define the new term by its own expression, and state the equality as a result. For example, do not define one [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) as another (see the [Define an estimator by its strategy, then derive its formula](../chapters/statistical-terms.llms.md#introduce-an-estimator) section).

## 1.6 Using symbols for defined terms

### 1.6.1 Give a definition a symbol when the object recurs in formulas

Introduce a new symbol or macro for a defined term when the term appears in at least two formulas. A term that appears only in words, such as “pairwise disjoint”, needs no symbol. A term that recurs in formulas, such as a level set, needs one, so the reader sees the same object written the same way each time. Give the term its own macro even when the macro prints an expression built from other symbols (Ezra, 2026-11-12). For example, the squared prediction error gets its own macro, which prints the prediction-error symbol squared. Every use then goes through that macro, so a single glyph can replace the expression later by editing one line. Define the symbol by the term’s most literal meaning, such as the preimage of a single value for a level set. No check can decide this rule, because whether a term “recurs” depends on how the notes use it, so a reviewer judges it.

### 1.6.2 Define a new symbol by its most direct, literal meaning

Define a shorthand symbol directly from the objects it summarizes, then prove any equivalent form as a result. For example, with deviations $\delta_i := y_i - \mu$ from the [population](#def-population) mean $\mu$, define the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of the deviations as

$$\bar{\delta} := \frac{1}{n} \sum_{i=1}^n \delta_i,$$

then show that $\bar{\delta} = \bar{y} - \mu$. Defining $\bar{\delta}$ as $\bar{y} - \mu$ states a result in place of the meaning, and hides that the symbol is a mean of the deviations.

### 1.6.3 Give a count its own symbol

When a formula is built on a count, define the count first, with its own symbol, and then write the formula with that symbol (Ezra, 2026-12-30). An error rate, a [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion), and a mean over a group are all built on counts. The formula then reads the way its name does: an error rate is the number of errors divided by the number of examples.

> **NOTE:**
>
> **Example 9 (Defining an error rate)**  
>
> A [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) predicts the class of each example in a [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). Let $n$ be the number of examples. Let $i$ be the position of one example in the data set, from $1$ to $n$. Let $y_{i}$ be the true class of example $i$. Let $\hat{y}_{i}$ be the classifier’s [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) of that class. The error rate is the fraction of the examples that the classifier gets wrong.
>
> > ❌ The error rate is $$\frac{n- \sum_{i=1}^n{\mathbb{1}\mathopen{}\left(\hat{y}_{i} = y_{i}\right)\mathclose{}}}{n}. \tag{3}$$
> >
> > ✅ Let $n_{\text{err}}$ be the number of examples that the classifier gets wrong: $$n_{\text{err}} \stackrel{\text{def}}{=}\sum_{i=1}^n{\mathbb{1}\mathopen{}\left(\hat{y}_{i} \neq y_{i}\right)\mathclose{}}. \tag{4}$$
> >
> > The error rate is $$\frac{n_{\text{err}}}{n}. \tag{5}$$
>
> The ❌ version hides the count inside the numerator, as the total minus the examples that the classifier gets right. The reader has to simplify the numerator to see that it counts the errors. The ✅ version counts the errors directly, and its fraction says what the words say: errors divided by examples.

Define the count by [its most literal meaning](#define-a-symbol-by-its-literal-meaning), and state an equivalent form, such as the total minus the correct ones, as a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result). Define the symbol even when only one formula uses it, because the formula is easier to read with the symbol than without it. When the count already has a symbol, use that one, such as $n$ for the number of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation).

### 1.6.4 Pair each technical term with its mathematical symbol

Whenever prose names a quantity in words, write its symbol beside the name. The rule covers every div and passage: a definition, a result such as a theorem, an example, a list, and a div title. For example, write “the slope $\beta_x$” and “the residual sum of squares $\text{RSS}$”, not “the slope” and “the residual sum of squares” alone. The words tell the reader what the quantity means, and the symbol tells the reader which letters stand for it in the equations that follow. Pair each quantity in a chain of “of” phrases, because an argument such as “at $x$” names the input, not the quantity (Ezra, 2026-12-02).

> ❌ The variance of the prediction of the fitted model at $x$ equals the variance of the estimation error of that prediction.
>
> ✅ The variance of the prediction ${\hat{y}\mathopen{}\left(x\right)\mathclose{}}$ of the fitted model $\hat{y}$ at $x$ equals the variance of the estimation error of that prediction.

In the ❌ version, the only symbol is the input $x$, so the reader cannot tell which expression in the display is “the prediction”. Pair the name and the symbol once in each div or passage; a later “that prediction” in the same div then refers back to ${\hat{y}\mathopen{}\left(x\right)\mathclose{}}$. The [Label every inline symbol](../chapters/functions-variables.llms.md#label-every-inline-symbol) section states the converse: a symbol in prose carries its name. The [`check-prose-symbols`](https://morrison-lab.github.io/gha/reference/check-prose-symbols.html) check in gha flags a named quantity with no symbol in a definition or result div, on a line a pull request adds.

### 1.6.5 Reuse the notation and the concept names of the result that introduces an object

When an earlier theorem names an object, every later definition about it uses the same symbols and the same concept. Do not coin an alias symbol or a synonym [term](#def-term) for it. For example, a theorem that decomposes the squared-error risk and names the minimizing [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mu$ fixes the residual risk as the risk ${R\mathopen{}\left(\mu\right)\mathclose{}}$ of that function. A definition that names the residual risk through a second symbol for the same function leaves the reader to check that the two symbols denote one object.

# 2 Support definitions and results with examples

Examples show the reader what a definition or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) covers.

## 2.1 Why examples matter

Examples serve several crucial purposes:

- **Concrete understanding:** Examples transform abstract concepts into tangible instances that readers can visualize and understand.

- **Verification:** Readers can work through examples themselves to verify they understand the definition or theorem.

- **Application:** Examples show how to apply definitions and theorems to solve real problems.

- **Memory:** Concrete examples are easier to remember than abstract definitions alone.

- **Boundaries:** Counterexamples show where a definition stops applying, which is where readers most often misapply it.

## 2.2 Provide examples and counterexamples

Every definition should include at least one concrete example that illustrates how the term is used, and at least one counterexample: a case that looks as if it fits the definition but does not. The example shows what the term covers; the counterexample shows where its boundary is, which is often where readers misapply it. Put each in its own example block after the definition.

## 2.3 Follow every definition with an example that has a figure

Each definition is followed by an example, and the first example after it includes a figure of its specific case unless nothing can be drawn (Ezra, 2026-12-01). A figure has to plot something specific, so a figure inside a definition either narrows the definition to one case or is a schematic that shows only the general idea. The definition stays general, and the figure goes in the example, where the specifics are. For example, the [precision-recall curve](https://morrison-lab.github.io/lds/chapters/metrics.html#def-precision-recall-curve) of a score is followed by an example that plots the curve for one score on real data, not only a table of the curve’s points. For a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of one or two inputs, the example graphs one specific function that fits the definition, in 2D for one input, or in 3D for two inputs by the rules in the [Three-dimensional graphs](../chapters/figures-and-tables.llms.md#sec-3d-graphs) section. A definition may still carry a schematic that shows the general idea, such as a tangent line touching a generic curve, but a schematic is optional and does not replace the example’s figure. When nothing can be drawn, put `<!-- no-figure: reason -->` in the definition, and in the definition of a function also `<!-- no-graph: reason -->`. This rule replaces two narrower ones: a graph inside each definition of a function of one or two inputs (Ezra, 2026-11-10), and a figured example after each definition of a geometric term (Ezra, 2026-11-22). In gha, `check-geometric-figures` flags a definition whose next example has no figure, and `check-function-graphs` flags a function definition whose next example has no graph. `check-geometric-figures` reads only `no-figure` and `check-function-graphs` only `no-graph`, so a function definition with nothing to draw needs both.

## 2.4 Examples of term definitions

Here are examples of well-defined [term](#def-term)s:

> **NOTE:**
>
> **Definition 4 (Confidence interval)** A **confidence interval** with confidence level $1 - \alpha$ for a parameter $\theta$ is an interval $[L, U]$ computed from a sample that contains $\theta$ with probability $1 - \alpha$ over repeated samples:
>
> $$\Pr(\theta \in [L, U]) = 1 - \alpha.$$

> **NOTE:**
>
> **Example 10 (A confidence interval for mean height)** If we calculate a 95% confidence interval ([Definition 4](#def-confidence-interval)) for mean height as \[165 cm, 175 cm\], we are 95% confident that the true population mean height falls within this range.

> **NOTE:**
>
> **Example 11 (A range that is not a confidence interval for the mean)** The interval from the 2.5th to the 97.5th percentile of the observed heights, \[150 cm, 190 cm\], is not a 95% confidence interval ([Definition 4](#def-confidence-interval)) for mean height. The percentile interval describes where individual heights fall, not where the population mean is likely to be, and it does not shrink as the sample grows.

> **NOTE:**
>
> **Definition 5 (Active voice)** **Active voice** is a sentence structure where the subject performs the action expressed by the verb.

> **NOTE:**
>
> **Example 12 (A sentence in active voice)** “The researcher conducted the experiment” is in active voice ([Definition 5](#def-active-voice)): the subject, “the researcher”, performs the action, “conducted”.

> **NOTE:**
>
> **Example 13 (A sentence that is not in active voice)** “The experiment was conducted by the researcher” is not in active voice ([Definition 5](#def-active-voice)). Its subject, “the experiment”, receives the action instead of performing it, so the sentence is in passive voice.

## 2.5 Follow the definition with examples, from general to specific

Put each special case in its own example block right after the definition, ordered from the most general to the most specific, each linking back to the definition or to the example it specializes (see [Order: general definition, then examples](#order-general-definition-then-examples)).

## 2.6 Order: general definition, then examples

When a concept has special cases, write the general definition first and compactly, then one example block per special case, ordered from the most general to the most specific. Put any commentary in a remark block after them. When the special cases have their own definitions, define the general concept first from prerequisite [term](#def-term)s defined before it, and then define the special cases after it. Do not define the general concept by listing the special-case definitions that follow it, or move the general definition after its special cases: define the prerequisite terms first (for example, define lower and upper bounds first, then define an interval as a subset of the real numbers between two bounds, possibly including one or both bounds, and then define closed, open and half-open intervals). For example, a statistics text that defines the [residual sum of squares](#def-rss) would give these blocks, in this order:

> **NOTE:**
>
> **Definition 6 (Residual sum of squares)** The **residual sum of squares** of a model fitted to data is the sum of its squared residuals:
>
> $$\text{RSS} = \sum_{i=1}^n r_i^2.$$

> **NOTE:**
>
> **Example 14 (Residual sum of squares of a straight line)**  
>
> For a straight line with [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term) $\beta_{0}$ and slope $\beta_{x}$, the [fitted value](../chapters/functions-variables.llms.md#def-fitted-value) of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $i$ is $\beta_{0}+ \beta_{x} x_{i}$, so the [residual sum of squares](#def-rss) is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the two coefficients:
>
> $$\operatorname{RSS}\mathopen{}\left(\beta_{0}, \beta_{x}\right)\mathclose{} = \sum_{i=1}^{n} \mathopen{}\left(y_{i} - \beta_{0}- \beta_{x} x_{i}\right)\mathclose{}^2.
> \tag{6}$$

> **NOTE:**
>
> **Example 15 (Residual sum of squares of a line through three points)** Take the line with $\beta_{0}= 1$ and $\beta_{x} = 0.5$ ([Example 14](#exm-rss-line)) and the points $(0, 1)$, $(1, 2)$, and $(2, 2)$. The residuals are $0$, $0.5$, and $0$, so $\operatorname{RSS}\mathopen{}\left(1, 0.5\right)\mathclose{} = 0.25$.

> **NOTE:**
>
> **Example 16 (A sum of squares that is not a residual sum of squares)**  
>
> For the same three points, the sum of squared deviations of $y_i$ from their mean, $5/3$, is $2/3$. That quantity is the total sum of squares, not the residual sum of squares ([Definition 6](#def-rss)) of the line in [Example 15](#exm-rss-three-points), because it measures spread around the mean rather than around the line’s [fitted value](../chapters/functions-variables.llms.md#def-fitted-value)s.

The definition stays one sentence and one equation, so it still applies when the document later fits a model that is not a line. The line is a special case, so it is an example, and the numerical case is a special case of the line, so it follows the line. The counterexample comes after the examples, once the reader knows what the definition covers.

## 2.7 Mathematical statements require examples

Mathematics accepts some [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition)s without proof:

> **NOTE:**
>
> **Definition 7 (Postulate (axiom))** A **postulate** (or **axiom**) is a statement accepted as true without proof, serving as a starting point for further reasoning.

> **NOTE:**
>
> **Example 17 (Euclid’s parallel postulate)** Through a point not on a line, exactly one line can be drawn parallel to the given line.
>
> If we have line $L$ and point $P$ not on $L$, only one line through $P$ will never intersect $L$.

Mathematical theorems, lemmas, corollaries, and [postulate](#def-postulate)s should always include examples that demonstrate their application. Abstract mathematical statements become more accessible when readers can see concrete instances.

### 2.7.1 Using theorem environments in Quarto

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

Choose the type of a result by the role the result plays, following the standard usage of the four names ([Wikipedia contributors 2026c](#ref-wikipedia_theorem)):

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

### 2.7.2 Example: Pythagorean theorem

> **NOTE:**
>
> **Theorem 1 (Pythagorean theorem)** In a right triangle, the square of the hypotenuse equals the sum of squares of the other two sides:
>
> $$a^2 + b^2 = c^2.$$

> **NOTE:**
>
> **Example 18 (Checking the Pythagorean theorem on a 3-4-5 triangle)** For a triangle with sides 3, 4, and 5:
>
> $$\begin{aligned}
>   3^2 + 4^2 &= 9 + 16 \\
>   &= 25 \\
>   &= 5^2.
> \end{aligned}$$
>
> [Figure 1](#fig-pythagoras) draws each square on its side of the triangle.
>
> [![Right triangle with sides 3, 4 and 5, and a square drawn outward on each side. The squares are labeled 9, 16 and 25.](defining-terms_files/figure-html/fig-pythagoras-1.png)](defining-terms_files/figure-html/fig-pythagoras-1.png "Figure 1: The squares on the two shorter sides have areas 9 and 16, which add up to 25, the area of the square on the hypotenuse.")
>
> Figure 1: The squares on the two shorter sides have areas 9 and 16, which add up to 25, the area of the square on the hypotenuse.

# 3 Define quantities and activities exactly

A quantity with a mathematical form needs its [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) and a prose reading of it, and an activity needs a definition that leaves out how well it is done.

## 3.1 Give a defined quantity its expression and its prose reading

When a [term](#def-term) names a quantity with a mathematical form, the definition states the expression and then reads it aloud in a prose sentence that says the same thing. The expression makes the definition exact. The prose reading lets the reader check that they understood it. The two must match (see [Make the prose say what the formula says](../chapters/mathematical-writing.llms.md#make-the-prose-say-what-the-formula-says)). A term with no mathematical form, such as [active voice](#def-active-voice), keeps its prose definition alone.

> **NOTE:**
>
> **Definition 8 (Variance, with its expression and its prose reading)** The **variance** of a random variable $X$ is $${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}}.$$ In words, it is the population mean of the squared deviation of $X$ from its population mean.

> **NOTE:**
>
> **Example 19 (A definition that gives only one of the two)** “The variance is how spread out $X$ is” gives no expression, so a reader cannot compute it. “The variance is ${\mathbb{E}\mathopen{}\left[\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}^2\right]\mathclose{}}$” gives no reading, so a reader cannot check their understanding. [Definition 8](#def-variance-expression-and-prose) gives both.

## 3.2 Define an activity separately from doing it well

A [term](#def-term) that names an activity, such as fitting, estimating or generalizing, does not also name how well the activity is done. Give the activity one definition, and give the quality its own definition and its own term, such as “a good fit” or “a consistent estimator”. Three reasons:

- **The activity can be done badly.** A definition that builds the quality in, such as “an algorithm generalizes when it does well on new data”, makes “generalizes poorly” a contradiction.
- **The quality needs a criterion.** “Does well” and “good” are comparisons without a standard. State the quantity that measures the quality and the threshold or ordering applied to it.
- **Sources use the name both ways.** Name the sense that a document uses, so that a reader who knows the other sense is not misled.

> **NOTE:**
>
> **Example 20 (Estimation and a consistent estimator)** *Estimation* is the computation of a value for a parameter from a sample. An estimator is *consistent* when its estimates converge in probability to the parameter as the sample size grows. An estimator can be used to estimate, and still be inconsistent.

> **NOTE:**
>
> **Example 21 (Generalization and generalizing well)** [*Generalization*](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-generalization) is the use of a model fitted to a training set to predict the outputs of inputs outside it. A model *generalizes well* when its average prediction error on new inputs and their outputs, from the target population, is at most a stated tolerance. A model can generalize, in the first sense, and generalize poorly, in the second.

> **NOTE:**
>
> **Example 22 (Fitting and a good fit)** *Fitting* is choosing the parameter values of a model from data, for example by minimizing the [residual sum of squares](#def-rss). A *good fit* is a fitted model whose residual sum of squares is at most a stated tolerance. A line can be fitted to any data, including data that it fits badly.

# 4 Common pitfalls to avoid

- **Circular definitions:** Do not define a [term](#def-term) using the term itself.

  **Incorrect:** “Conciseness is the quality of being concise.”

  **Correct:** “Conciseness is the quality of a text that tells its reader what they need to know, and that cannot be shortened without losing part of that information or making it harder to understand.” A later chapter gives this [definition of conciseness](../chapters/conciseness.llms.md#def-conciseness).

  Qualifying the term does not make the definition less circular. “A new observation relative to a training set is a new observation when …” still uses the term in its own definition. Define it directly instead: “A new observation relative to a training set is a covariate value and an outcome drawn from the same [population](#def-population) as the training observations and independent of them.”

- **Loops of definitions:** Do not let two or more definitions lead back to each other. A reader who follows such a loop never reaches a definition that stands on its own.

  **Incorrect:** “A covariate is a variable used to compute a predicted value.” “A predicted value is a function of the covariates.”

  **Correct:** “A [prediction](https://morrison-lab.github.io/pds/loss-risk.html#def-prediction) is a value used as a guess for the value of a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable).” “A covariate is a variable used to [predict](https://morrison-lab.github.io/pds/loss-risk.html#def-prediction) the [outcome](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome).” “A predicted value is a [prediction](https://morrison-lab.github.io/pds/loss-risk.html#def-prediction) computed from the [covariates](https://morrison-lab.github.io/sds/model-validation.html#def-covariate).”

  Break the loop by changing the definitions: restate one of them using only terms defined before it, or write a definition, before both of them, of the term that they share. Do not hide the loop by removing a link, or by pointing one at a dictionary or another outside page. The definitions still depend on each other.

- **Vague definitions:** Avoid definitions that rely on imprecise language.

  **Incorrect:** “A variable is something that can change.”

  **Correct:** “A variable is a symbol representing a value that can take on different values.”

- **A characteristic without its object:** A mode, kernel, support, maximum, or median belongs to one object, and the sentence names that object. Name the object whose definition the characteristic is stated for, such as the density [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), the distribution, the likelihood function, or the kernel, and use “of the distribution” only when the definition is for distributions. Where a text moves from a distribution to its density function, say so once rather than switching silently. A bare “the mode” leaves the reader to guess the object, and a wrong guess misattributes the characteristic: a mode is a mode of one function, and the modes of a kernel and of its density function coincide only by a theorem, not by definition.

  **Incorrect:** “The gamma distribution has the kernel $x^{\alpha-1} \text{e}^{-x}$, so maximizing it finds the mode.”

  **Correct:** “The gamma density function has the kernel $x^{\alpha-1} \text{e}^{-x}$, so maximizing the kernel finds the mode of the density function.” A kernel is defined for a density function, not for a distribution.

- **Missing examples:** Never leave a definition without at least one example.

- **Examples without context:** Ensure examples clearly illustrate the specific aspect of the definition they are meant to demonstrate.

# 5 Presenting a derivation: exercise, solution, theorem, proof

In teaching material, present a derivation as one or more exercises, each followed by its solution, then the theorem that records the result, with a short proof that cites the results it rests on. The reader encounters the question before the answer, can try each step before reading it, and can find the result itself without searching through the working.

Follow these principles:

- **One exercise per step.** Split a long derivation into exercises a reader can attempt one at a time, such as each partial derivative, then solving the resulting equations, then checking the second derivative. Title each exercise by the subgoal that it reaches, such as “Solving the score equation”, so that the titles alone outline the derivation. Labeling the subgoals of a worked example is one of the instructional principles of worked-examples research ([Atkinson et al. 2000](#ref-atkinson2000)).
- **The solution follows its exercise.** Put each solution directly after its exercise, and give it an id named after the exercise (`#exr-foo` and `#sol-foo`), so a reader who wants to check one step can find its working.
- **The theorem states the result, and the proof cites results.** The theorem gives the result in prose and as a display equation. Its proof is a few sentences that cite the results it rests on, not a second copy of their working. A proof that does no derivation of its own is one line citing the solution of the exercise that asks for the result, and every later argument cites the theorem, never the solution (see the [Cite results, not solutions](../chapters/theorems.llms.md#cite-results-not-solutions) section).
- **Define notation first.** Introduce any notation the exercises use in its own definition before them, not inside the theorem that follows them.
- **One operation per line.** Inside each solution, write every displayed line with a single operation and the justification it needs (see [One operation per step](../chapters/derivations.llms.md#one-operation-per-step)).
- **One result per theorem.** Give each theorem, corollary or lemma block a single result, with its own exercise and proof. Two results joined by a semicolon, or set side by side in one display equation, usually belong in two blocks: each can then be cited on its own, and each proof cites only the result it rests on.
- **Start from the side that simplifies.** When a derivation would add and subtract a term to turn one side into the other, start from the other side instead. Simplifying an expression needs only definitions and algebra, while adding and subtracting a term asks the reader to accept a step whose purpose shows only later: the term comes out of nowhere. A step can hide the move inside a square, as in rewriting ${\mathopen{}\left(Y- \hat{y}\right)\mathclose{}}^{2}$ by adding and subtracting the average fit, or inside parentheses, as in writing an outcome as its mean plus the outcome minus its mean. Reversing the direction usually removes the step. Another route is to solve a definition for the term you want: add $\mu_i$ to both sides of $\varepsilon_i = Y_i - \mu_i$, then simplify the right-hand side to $Y_i$, one operation per line. Adding a term to both sides of an equation is an ordinary step, not the pattern to avoid. gha’s [`check-derivations`](https://github.com/Morrison-Lab/gha/tree/main/check-derivations) fails such a step in a checked derivation, whatever its justification says, and `check-avoided-words` flags the phrase “adding and subtracting” on any page.

> **NOTE:**
>
> **Definition 9 (Sample mean)** The **sample mean** of numbers $x_1, \ldots, x_n$ is their average:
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
> **Example 23 (Deriving an equality from the side that simplifies)** Suppose an outcome $Y_i$ has mean $\mu_i$ and deviation $\varepsilon_i := Y_i - \mu_i$, and a derivation needs $Y_i = \mu_i + \varepsilon_i$.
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
> The ❌ version’s first line adds a term the reader has no reason to expect. The ✅ version starts from $\mu_i + \varepsilon_i$, which a definition expands, and every line after that rewrites or simplifies what is already there. The ✅ version is longer because it gives a line to each step that a single “cancel” justification would hide (see [One operation per step](../chapters/derivations.llms.md#one-operation-per-step)).

> **NOTE:**
>
> **Example 24 (Splitting a theorem that states two results)**  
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

Galton, Francis. 1886. “Regression Towards Mediocrity in Hereditary Stature.” *The Journal of the Anthropological Institute of Great Britain and Ireland* 15: 246–63. <https://doi.org/10.2307/2841583>.

Lehman, Eric, F. Tom Leighton, and Albert R. Meyer. 2015. *Mathematics for Computer Science*. MIT OpenCourseWare. <https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf>.

Open Logic Project. 2026. *Rules and Derivations*. The Open Logic Text. <https://github.com/OpenLogicProject/OpenLogic/blob/master/content/first-order-logic/axiomatic-deduction/rules-and-proofs.tex>.

Wikipedia contributors. 2026a. *Copula (Linguistics) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Copula_(linguistics)>.

Wikipedia contributors. 2026b. *Formal Proof — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Formal_proof>.

Wikipedia contributors. 2026c. *Theorem — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Theorem#Terminology>.

Wiktionary contributors. 2026. *Copula — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/copula>.
