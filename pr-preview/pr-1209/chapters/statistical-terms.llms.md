# Naming statistical quantities

Code

Published

Last modified: 2027-01-01 09:56:46 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Words such as “error”, “mean”, and “[intercept](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept)” each name more than one quantity. This chapter gives the rules for saying which one you mean, and for naming quantities, [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution)s, models, and the methods that fit them. The [Defining terms clearly](../chapters/defining-terms.llms.md) chapter gives the rules for definitions of every kind.

# 1 Quantities that a study estimates

These rules cover the quantities that a study estimates or measures from a sample.

## 1.1 Distinguish estimands from estimators

An *[estimand](https://morrison-lab.github.io/sds/estimation.html#def-estimand)* is the quantity a study is after, defined on the [population](../chapters/defining-terms.llms.md#def-population) or the data-generating [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). An *[estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator)* is the rule that computes an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of it from a sample. Define a quantity first as its estimand, then give the estimator that targets it, and keep the two in separate notation (for example, $\param$ and $\eparam$). A definition that gives only the sample formula hides what the formula estimates, and invites the reader to treat one sample’s value as the quantity itself. Keep that order across the whole document, not only within one definition: the estimand’s definition, with its exercise and example, comes before the estimator’s, and the estimator’s definition links back to it. For example, define the [risk](https://morrison-lab.github.io/lds/chapters/first-model.html#def-risk) of a model, its expected loss on new data, before the [empirical risk](https://morrison-lab.github.io/lds/chapters/first-model.html#def-empirical-risk), its average loss on the training data. Likewise, define the [population mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) before the [sample mean](../chapters/defining-terms.llms.md#def-sample-mean), and a [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) before its [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle). Reading the estimator first leaves the reader with a formula and no answer to the question of what it is for. When several related quantities are defined together, give a table with one row per quantity and a column each for its name, its estimand, and its estimator. [Table 1](#tbl-estimands-and-estimators) is such a table for a binary [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) with [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) $\est{\Outvar}$ of the true class $\Outvar$.

| Name | Estimand | Estimator |
|----|----|----|
| [Accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy-probability) | $\Prf{\est{\Outvar} = \Outvar}$ | $(\text{TP} + \text{TN}) / \nobs$ |
| [Precision](https://morrison-lab.github.io/lds/chapters/metrics.html#def-precision) | $\condPr{\Outvar = 1}{\est{\Outvar} = 1}$ | $\text{TP} / (\text{TP} + \text{FP})$ |
| [Recall](https://morrison-lab.github.io/lds/chapters/metrics.html#def-recall) | $\condPr{\est{\Outvar} = 1}{\Outvar = 1}$ | $\text{TP} / (\text{TP} + \text{FN})$ |

Table 1: The estimand and the estimator of three measures of a binary [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule). TP, FP, FN, and TN count the true positives, false positives, false negatives, and true negatives in a test set of $\nobs$ examples.

The precision of a classifier is a property of the classifier and the population it is used on. The fraction $\text{TP} / (\text{TP} + \text{FP})$ is one test set’s estimate of it.

With the estimand defined first, name it in the first sentence of the definition of an estimator or an estimate, with the link back to its definition. For example, follow the subject with “is the [plug-in estimate](https://morrison-lab.github.io/sds/constructing-estimators.html#def-plug-in-estimate) of its [accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy-probability)”. Do not name the estimand in an aside between the subject and the verb, because the aside would [interrupt the clause](../chapters/conciseness.llms.md#do-not-interrupt-a-clause-with-an-aside). Also add no sentence that explains the hat over the symbol, in the definition or in a remark right after it. A closing note on the hat tells the reader at length what a few words of the first sentence can say (Ezra, 2026-12-24). Where the estimand is still defined later in the document, move its definition first.

> ❌ The [estimated accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy) $\Est{\mathrm{Acc}}$ of a classifier is the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of test examples that it classifies correctly. The hat marks it as an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate): the quantity it estimates is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathrm{Acc}$ that the classifier classifies a new example correctly.
>
> ❌ The [estimated accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy) $\Est{\mathrm{Acc}}$ of a classifier, an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of its [accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy-probability) $\mathrm{Acc}$, is the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of test examples that it classifies correctly.
>
> ✅ The [estimated accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy) $\Est{\mathrm{Acc}}$ of a classifier is the [plug-in](https://morrison-lab.github.io/sds/constructing-estimators.html#def-plug-in-estimate) [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of its [accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy-probability) $\mathrm{Acc}$. This estimate is the accuracy under the [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution) of the test examples.

The first ❌ version explains the hat and never names the estimand in its first sentence. The second ❌ version names the estimand in an aside, so the reader waits for the verb. The ✅ version leaves out the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of test examples that the classifier classifies correctly, because [that formula is a result](#introduce-an-estimator) to state after the definition.

Three places still explain the hat:

- a page that introduces the hat convention for estimates;
- an exercise that asks what the hat means;
- a note on a clash between the hat and another use of the same mark.

Writers and reviewers apply the rule in these steps:

- **Writer**: before pushing the definition of an estimator or an estimate, read its first sentence. If that sentence does not name the estimand with a link to its definition, or names it in an aside between the subject and the verb, rewrite it. Delete a sentence in the definition, or in a remark right after it, that explains the hat, such as the one in the first ❌ example, unless it is one of the three places above.
- **Reviewer**: for each definition of an estimator or an estimate that a pull request adds or edits, report a first sentence that does not name the estimand with a link, or that names it in an aside between the subject and the verb. Also report a sentence in the definition, or in a remark right after it, that explains the hat, unless that sentence is in one of the three places above.

## 1.2 Define an estimator by its strategy, then derive its formula

After you [define](#distinguish-estimands-from-estimators) the [estimand](https://morrison-lab.github.io/sds/estimation.html#def-estimand), introduce its [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) in this order:

1.  **Definition**: [name the estimand](#name-the-estimand-in-the-estimator), then define the estimator by its *estimation strategy*, the general method that gives it, such as [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle). Write what the strategy says before anyone simplifies it, as in “the value that maximizes the [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik)”. Do not define the estimator, or an estimate that it gives, as another named estimator or estimate.
2.  **Assumptions**: say what the strategy needs, such as [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) or a correct model.
3.  **Formula**: derive the closed form from the definition. State it as a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), with the conditions that it needs and a proof. If there is no closed form, say how to compute the estimate. If the estimator equals another named estimator, state that as a result too.
4.  **Properties**: give or link what is known about its [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias), its [consistency](https://morrison-lab.github.io/sds/estimator-properties.html#def-consistent), and its [standard error](https://morrison-lab.github.io/sds/estimation.html#def-SE).
5.  **Example**: compute the estimate from real data.

A definition block holds [only the defining statement](../chapters/defining-terms.llms.md#put-only-the-defining-statement-in-a-definition-block), so put the other parts in results, remarks, and examples after it.

A formula alone does not say why anyone would compute it. A definition by strategy does, and it still holds for a model whose estimate has no closed form. Such a definition also shows the reader which claim needs a proof.

Common estimation strategies are:

- **[Plug-in](https://morrison-lab.github.io/sds/constructing-estimators.html#def-plug-in-estimate)**: apply the estimand’s definition to the [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution) of the sample, in place of the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population)’s [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution).
- **[Method of moments](https://morrison-lab.github.io/sds/constructing-estimators.html#def-method-of-moments)**: choose the [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) values that make the model’s [moments](https://morrison-lab.github.io/pds/moments.html#def-moment) equal the sample’s.
- **[Maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle)**: choose the parameter values that maximize the [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik) of the data.
- **[Least squares](https://morrison-lab.github.io/sds/correlation-regression.html#def-ols)**: choose the [coefficients](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) that minimize the [sum of squared residuals](https://morrison-lab.github.io/sds/correlation-regression.html#def-rss).
- **[Bayesian](https://morrison-lab.github.io/sds/bayesian-inference.html#def-bayesian-paradigm)**: summarize the [posterior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior), for example by its mean.
- **[Estimating equations](https://morrison-lab.github.io/sds/constructing-estimators.html#def-estimating-equation)**: choose the parameter value at which a sum of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the data and the parameter is zero, where each function has [expected value](https://morrison-lab.github.io/pds/expectation.html#def-expectation) zero at the true value.
- **Weighting**: weight each observation to undo unequal chances of being sampled.
- **A property**: choose the estimator because it has that property, such as being [unbiased](https://morrison-lab.github.io/sds/estimation.html#def-unbiased).

When several strategies give the same estimator, define it by one of them, and state as a result that the others give it too.

The strategy matters because one estimand can have several estimators. For example, two common estimators of a [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) start from the sum of squared [deviations](https://morrison-lab.github.io/pds/variance-covariance.html#def-deviation) from the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean). One divides that sum by the number of observations, which gives the [plug-in](https://morrison-lab.github.io/sds/constructing-estimators.html#def-plug-in-estimate) estimator. It is also the maximum likelihood estimator when the observations are [independent and identically distributed](https://morrison-lab.github.io/pds/independence.html#def-iid) with a [Gaussian distribution](https://morrison-lab.github.io/pds/random-variables.html#def-normal). The other divides it by one less than that number, which gives [an unbiased estimator](https://morrison-lab.github.io/sds/estimation.html#exm-biased-variance-mle) when the observations are independent and identically distributed.

Here is the [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) of a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):

> ❌ **Definition**: The maximum likelihood estimate of a probability $\prob$ is the sample mean of the observations.
>
> ✅ **Definition**: The maximum likelihood estimate of a probability $\prob$ is the value of $\prob$ that maximizes the likelihood of the observations.
>
> ✅ **[Theorem](https://morrison-lab.github.io/sds/mle-models.html#thm-bernoulli-mle)**: If the observations are independent [Bernoulli](https://morrison-lab.github.io/pds/random-variables.html#def-bernoulli) variables with probability $\prob$, and their sample mean $\outbar$ is strictly between 0 and 1, then the maximum likelihood estimate of $\prob$ is $\outbar$.

Define an estimate by its strategy even when its name does not mention one. The estimated [balanced accuracy](https://morrison-lab.github.io/lds/chapters/metrics.html#def-balanced-accuracy) of a [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) is an example. Balanced accuracy is the average, over the [classes](https://morrison-lab.github.io/sds/classification.html#def-class), of the probability that the classifier classifies a new example of that class correctly.

> ❌ **Definition**: The estimated balanced accuracy $\Est{\mathrm{BAcc}}$ of a classifier is its [macro-averaged](https://morrison-lab.github.io/lds/chapters/metrics.html#def-macro-averaging) [recall](https://morrison-lab.github.io/lds/chapters/metrics.html#def-recall).
>
> ❌ **Definition**: The estimated balanced accuracy $\Est{\mathrm{BAcc}}$ of a classifier is an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of its balanced accuracy $\mathrm{BAcc}$. This estimate is the average, over the classes, of the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of each class’s test examples that the classifier classifies correctly.
>
> ✅ **Definition**: The estimated balanced accuracy $\Est{\mathrm{BAcc}}$ of a classifier is the [plug-in](https://morrison-lab.github.io/sds/constructing-estimators.html#def-plug-in-estimate) [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of its [balanced accuracy](https://morrison-lab.github.io/lds/chapters/metrics.html#def-balanced-accuracy) $\mathrm{BAcc}$. This estimate is the balanced accuracy under the empirical distribution of the test examples.
>
> ✅ **Theorem**: If every class has at least one test example, then $\Est{\mathrm{BAcc}}$ is the average, over the classes, of the fraction of each class’s test examples that the classifier classifies correctly.

The first ❌ version defines one estimate as another, so the reader must look up two more definitions to learn what to compute. The second ❌ version gives the formula, but it does not say where the formula comes from. That the estimate equals the macro average of the classes’ estimated recalls is one more result to prove after the ✅ definition.

A remark then gives the assumptions and the bias:

> ✅ Suppose that the test examples are [independent and identically distributed](https://morrison-lab.github.io/pds/independence.html#def-iid) draws from the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) that the classifier will be applied to, that the classifier was not trained, tuned, or selected on them, and that every class has at least one test example. Then each class’s fraction is also the [maximum likelihood estimate](https://morrison-lab.github.io/sds/mle-models.html#thm-bernoulli-mle) of its probability. Given the number of test examples in each class, each fraction is [unbiased](https://morrison-lab.github.io/sds/estimation.html#exm-bias-sample-mean), so their average is unbiased for the balanced accuracy.

Define two kinds of estimator by a formula, not by a strategy:

- The name can mean the formula, as “sample mean” does. The result then goes the other way: it says that a strategy gives that formula, and under which assumptions.
- The estimator can be only a convention, with no strategy that gives its formula. Say so in a remark after the definition.

## 1.3 Name the target of every estimator and predictor

Every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) has one target [estimand](https://morrison-lab.github.io/sds/estimation.html#def-estimand), and the definition says which. A [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) is not an estimator of a mean. Its estimand is the observed outcome value of a new data point, not the population mean of that outcome. For example, the [fitted model](https://morrison-lab.github.io/lds/chapters/first-model.html#def-fitted-model) at $\predvar$ is an estimator of the mean function value $\mean(\predvar)$, so its [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias) is measured against that mean, while the prediction at $\predvar$ has the new outcome $\newoutvar$ as its estimand, so its [prediction error](https://morrison-lab.github.io/pds/loss-risk.html#def-prediction-error) is measured against $\newoutvar$. Write “the fitted model at $\predvar$ as an estimator of the mean function value”, or “the prediction of the new outcome”, and never leave the target implicit.

## 1.4 Say which error

A bare “error” does not say what is measured, on which data, or whether it is a value computed from one sample or an expectation. Every use of “error” (and of “loss”) names three items:

- the quantity measured, such as the [squared prediction error](https://morrison-lab.github.io/lds/chapters/first-regression-model.html#def-squared-prediction-error)
- the data that it is computed on, such as the [training set](https://morrison-lab.github.io/lds/chapters/first-model.html#def-training-set), the [validation set](https://morrison-lab.github.io/lds/chapters/generalization.html#def-validation-set), the [test set](https://morrison-lab.github.io/lds/chapters/generalization.html#def-test-set), or the [population](../chapters/defining-terms.llms.md#def-population)
- whether it is a sample value or an expectation

For example, write “the prediction error on the validation set”, or “the expected squared prediction error”, and never “the error” or “the smallest error”. A term that already carries all three, such as the [generalization error](https://morrison-lab.github.io/sds/model-validation.html#def-generalization-error), can stand alone after its definition.

## 1.5 Qualify “mean” and “average” as population or sample

A bare “mean” or “average” does not say whether it is a quantity of the population or a value computed from one sample. Write “population mean” for the expected value of a distribution, and “[sample mean](../chapters/defining-terms.llms.md#def-sample-mean)” for the average of the observed values. Write “population average” and “sample average” in the same way. Prefer “mean” with the qualifier to “average”. Keep the qualifier in each full term: “population mean squared error”, “sample root mean squared error”, “population mean absolute error” ([do not clip a term](../chapters/inclusive-writing.llms.md#do-not-clip-a-term)). A term that already says which, such as “mean function” or “running mean”, needs no extra word, and neither does expected value notation such as $\E{\Outvar}$. For example, write “the sample mean of the training outcomes estimates the population mean of the outcome”, not “the mean estimates the mean”. Drop the qualifier only when it is completely clear from context, such as inside a definition that has already said which one it concerns. When in doubt, keep it.

## 1.6 Name a quantity for what it is

A name should say what kind of thing the quantity is. Each kind of quantity has its own name:

- **A variance** measures spread.
- **A risk** is an expected loss.
- **An error** is a realized difference between a prediction and an outcome.

Calling a variance an error, or calling a quantity “irreducible” without saying given what, misleads the reader.

For example, the variance of the outcome given the inputs is the *residual variance*. It is a component of the expected squared prediction error, not an error, and it is irreducible only given the inputs the model uses: a further input that predicts the outcome reduces it.

> ❌ The irreducible error is the part no model can remove.
>
> ✅ The residual variance is the part no model using the same inputs can remove.

Mention the common name once, as an alias in the definition, and use the accurate [term](../chapters/defining-terms.llms.md#def-term) everywhere else. No mechanical check can tell a misleading name from an accurate one, so this rule is enforced by review.

# 2 Fitted models

These rules cover the words, symbols, and LaTeX macros for a [fitted model](https://morrison-lab.github.io/lds/chapters/first-model.html#def-fitted-model), its parts, its [predictions](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value), and the method that produces it.

## 2.1 Name the model and the fitting method separately

A model and the method that fits it are two separate choices. The model is the structure assumed for how the outcome depends on the parameters:

- the distribution of the outcome;
- the link function;
- the mean structure;
- any random effects or hierarchy.

The fitting method is how the parameters are learned from the data under that structure, such as least squares, maximum likelihood, or Bayesian inference. Either choice can be changed without the other: a [logistic regression](https://morrison-lab.github.io/rme/chapters/logistic-regression.html#def-logistic-regression) model fitted by maximum likelihood and the same model fitted by Bayesian inference are one model fitted two ways. So a paradigm word such as *Bayesian* or *frequentist* describes the method, never the model (Ezra, 2026-09-28).

> ❌ We fit a Bayesian logistic regression model.
>
> ✅ We fit a logistic regression model by Bayesian inference.

The [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) belongs to Bayesian inference, not to the model. So does a [hyperprior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-hyperprior) on the top-level parameters of a [hierarchical model](https://morrison-lab.github.io/sds/bayesian-inference.html#def-hierarchical-model). Write “a hierarchical model fitted by Bayesian inference”, not “a Bayesian hierarchical model”.

A phrase is fine when it names only a method, such as *Bayesian inference* or *the [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) of* $\coef{j}$. So is a phrase that names something done across models, such as *Bayesian model comparison*.

Rewording around the paradigm word does not fix a sentence that still credits the method with a property of the model:

> ❌ A [linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) model whose parameters are estimated by Bayesian inference is probabilistic.
>
> ✅ A linear regression model with Gaussian errors is probabilistic, because it gives the outcome a distribution for each value of the predictors.

## 2.2 Make the fitted model the subject, not the fitting procedure

A [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value), an error, a [bias](https://morrison-lab.github.io/lds/chapters/bias-variance.html#def-bias), and a [variance](../chapters/defining-terms.llms.md#def-variance-expression-and-prose) are all properties of fitted models, so a sentence about them has a fitted model as its subject, and a choice among candidates is a choice among fitted models. Write “the fitted model predicts”, “the prediction of the fitted model at $\predvar$”, and “choose among fitted models”, and never “the procedure predicts” or “choose among procedures”. Name the fitting procedure only when the sentence is about how a fitted model is built: the inputs that the procedure needs, the computing time it takes, or an expectation over the training sets to which it is applied. In math, denote the fitted model by $\fitmodf{\trainset}$, the model that the procedure produces from the training set, and reserve $\fitproc$ for the procedure itself. Where the training set is not salient, denote the fitted model by $\fitted$ instead, the symbol that the [Write a predicted value with the predicted-value macro](#write-a-predicted-value-with-the-predicted-value-macro) section builds on. For example, write “the bias of the prediction $\predval$”, not “the bias of $\fitproc$”.

## 2.3 Use “prediction rule” only for a fitted model in its role as a predictor

Not every fitted model is used to predict outcomes, so “prediction rule” is a narrower [term](../chapters/defining-terms.llms.md#def-term), not another name for “fitted model”. Define it in its own `#def-prediction-rule` div as a fitted model that is used to predict outcomes at a new covariate value, and link it to that definition at its first use. Write “the fitted model” for a sentence about the model itself, such as its form, its [coefficients](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter), or its fit to the [training set](https://morrison-lab.github.io/lds/chapters/first-model.html#def-training-set). Write “the prediction rule” only where the sentence needs the role of predicting a new outcome to tell it from other uses of the fitted model. The verb does not change the term: keep writing “the fitted model predicts”, as the [Make the fitted model the subject, not the fitting procedure](#make-the-fitted-model-the-subject-not-the-fitting-procedure) section requires. For example, write “the fitted model has slope 2” and “a clinic uses the prediction rule for new patients”, and not “the prediction rule has slope 2”. If the notes once defined “prediction rule” as a span inside the fitted model’s definition, keep that anchor on the new div, so that links to it still land there.

## 2.4 Write a predicted value with the predicted-value macro

A predicted value is the fitted model applied to a covariate value, so write it with a predicted-value macro and not as the procedure applied to a covariate value and a training set. The macro `\predval` takes no argument and prints the predicted value of the outcome at the covariate value that the sentence is about. The macro `\predvalf{\predvar}` takes a covariate value $\predvar$ and prints the [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) $\predvalf{\predvar}$, a value of the outcome’s type. The macro `\candpredvalf{\icand}{\predvar}` takes a candidate index $\icand$ and a covariate value $\predvar$, and prints the prediction of candidate $\icand$’s fitted model at $\predvar$. Write `\predvalf` or `\candpredvalf` whenever the equation or the sentence names the covariate value elsewhere, as [Show the argument on both sides](../chapters/functions-variables.llms.md#exm-argument-both-sides) requires, and write its [population mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) over training sets as `\Epredvalf{\predvar}`, not `\Epredval`. For example, write $\bias{\predvalf{\predvar}} = \avgfitf{\predvar} - \truemeanf{\predvar}$, not $\bias{\predval} = \avgfitf{\predvar} - \truemeanf{\predvar}$. Write `\predval` only where nothing in the equation or the sentence names the covariate value, such as “the bias of the prediction $\predval$” in a sentence about predictions in general. Never write $\fitproc\paren{\predvar; \trainset}$ or $\candproc{\icand}\paren{\predvar; \trainset}$.

## 2.5 Apply a function to its argument with the macro’s f form

Where a macro names a function, such as a fitting procedure, the macro with an `f` ending applies it to its argument, so write the application with that macro and not with a hand-typed `\paren`. For example, the fitted model that $\fitproc$ gives on the training set $\trainset$ is $\fitprocf{\trainset}$, and never $\fitproc\paren{\trainset}$. The same holds for an operator and every delimiter macro (`\paren`, `\sb`, `\cb`, `\set`, `\abs`, `\norm`, and `\angb`), and for an alias of the operator: write $\E{\outvar}$, and never $\Ep\sb{\outvar}$. Before adding an f form, check that no macro already prints the notation: `\candfitted{\icand}` already prints the fitted model of candidate $\icand$, and a second macro for the same notation is not an f form. When no macro prints the notation, create the f form in the macros repository first, in the same session, then bump the pin and use it, as for any new macro. A missing f form is never a reason to type the operator and the delimiter separately.

## 2.6 Tell the intercept of a function from the intercept term of an expression

The [intercept](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept) of a function and the [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term) of an [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) are different objects (Ezra, 2026-11-22). The intercept of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\truemeanfn$ is one of its values: the number $\truemeanfnf{0}$, where the graph of $\truemeanfn$ crosses the vertical axis. The intercept term of an expression is one of its terms: the constant term, such as $\intcoef$ in $\intcoef + \coef{\predvar} \predvar$. The two are equal only when every other term is zero at zero input. With age centered at 40, as in $\truemeanfnf{\predvar} \eqdef \intcoef + \coef{\predvar} \paren{\predvar - 40}$, the intercept term $\intcoef$ is the mean outcome at age 40, and the intercept of $\truemeanfn$ is $\truemeanfnf{0} = \intcoef - 40 \coef{\predvar}$, the mean outcome at age 0. So never write a bare “intercept”: write “the intercept term”, or “the intercept term $\intcoef$”, for the term or its parameter, including the constant parameter of a neural network unit. Write “the intercept of $\truemeanfn$”, “$\truemeanfnf{0}$”, or “the y-intercept” for the value.

> ❌ Center age at 40, so that the intercept is the mean outcome at age 40.
>
> ✅ Center age at 40, so that the intercept term $\intcoef$ is the mean outcome at age 40.

The ❌ sentence is true of the intercept term and false of the intercept of $\truemeanfn$, so a reader who takes the second meaning reads a false claim. The [`check-avoided-words`](https://github.com/Morrison-Lab/gha/tree/main/check-avoided-words) check warns on a bare “intercept” in a line that a pull request adds ([gha#2181](https://github.com/Morrison-Lab/gha/pull/2181)).

# 3 Words with other meanings

The words “normal”, “factor”, and “multivariate” each have several meanings. These rules replace each word, in some of its uses, with words that do not have those other meanings.

## 3.1 Call the distribution Gaussian

The word *normal* names several unrelated concepts in mathematics and statistics. It names the normal equations of least squares, a normal vector perpendicular to a surface, and a normal subgroup. In everyday use, it also means *typical*. When the subject is the distribution, *Gaussian* has no such competing meaning in the same context, so use it.

> ❌ The errors need not be normal.
>
> ✅ The errors need not be Gaussian.

Use the same word in every phrase built on the distribution:

- Write *Gaussian distribution*, not *normal distribution*.
- Write *standard Gaussian*, not *standard normal*.
- Write *multivariate Gaussian*, not *multivariate normal*.
- Write *the errors are Gaussian*, not *the errors are normally distributed*.

Keep *normal* where it names a different concept, as in the *normal equations*. Keep *normal* in a quoted title or a cited name, such as `rnorm` in R, where you report what the source calls it.

## 3.2 Call the exponentiated coefficient an odds multiplier

In a [logistic regression](https://morrison-lab.github.io/rme/chapters/logistic-regression.html#def-logistic-regression) model, a change $\diff \vpredvar$ in the predictors multiplies the [odds](https://morrison-lab.github.io/pds/probability-basics.html#def-odds) by $\e{\dprod{\vcoef}{\diff \vpredvar}}$, and a one-unit increase in predictor $j$ multiplies them by $\e{\coef{j}}$. Call that number the *odds multiplier* of the change, not the *odds factor* (Ezra, 2026-11-12). *Multiplier* says what the number does to the odds, while *factor* already has other meanings in these notes:

- a [categorical variable](https://morrison-lab.github.io/sds/data.html#def-categorical-var) in R;
- a latent variable in factor analysis;
- a number that divides another.

> ❌ The odds factor of a one-unit increase in age is $\e{\coef{\text{age}}}$.
>
> ✅ The odds multiplier of a one-unit increase in age is $\e{\coef{\text{age}}}$.

The symbol stays $\oddsfactor$, written with the shared `\oddsfactor` macro: the rule is about the word in the prose, not the macro’s name.

## 3.3 Say which variables “multivariate” counts

*Multivariate* says that there are several variables, but not which ones. A “multivariate regression” can have several [predictors](https://morrison-lab.github.io/pds/loss-risk.html#def-input) or several [outcomes](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome). Hidalgo and Goodman ([2013](#ref-hidalgo2013multivariate)) say that the word means several outcomes in statistics, but that health papers often use it for several predictors. They read 30 articles that said “multivariate” in one public health journal, and 25 of them had one outcome and several predictors.

*Multivariable* is the usual word for several predictors, but it differs from *multivariate* only in its last few letters. Name the variables that are many instead:

- **Several predictors, one outcome:** write *with several predictors*, or list them. For a one-word label, write *multi-predictor*.
- **One predictor, several outcomes:** write *with several outcomes*, or list them. For a one-word label, write *multi-outcome*.
- **Several of both:** give both counts.
- **No predictors or outcomes:** write *the [joint distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-distribution) of* the variables.

*Bivariate* has the same problem, because two variables can be a predictor and an outcome, two predictors, or two outcomes. So do *trivariate* and the words for larger counts.

> ❌ We fit a multivariate [logistic regression](https://morrison-lab.github.io/rme/chapters/logistic-regression.html#def-logistic-regression) model of coronary heart disease.
>
> ✅ We fit a logistic regression model of coronary heart disease with three predictors: age, smoking, and cholesterol.

> ❌ We fit a multivariate [linear regression model](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) with age as the predictor.
>
> ✅ We fit a linear regression model with age as the predictor and two outcomes: systolic and diastolic blood pressure.

> ❌ Table 2 shows the bivariate analyses.
>
> ✅ Table 2 shows the association of each predictor with coronary heart disease, one predictor at a time.

Keep *multivariate* and *bivariate* in the name of a joint distribution, such as the [multivariate Gaussian distribution](https://morrison-lab.github.io/pds/multivariate-gaussian.html#def-mvn). Keep *multivariable* in *multivariable calculus*, where it means that a function has several inputs. Keep each word in a quoted title, where you report what the source says.

Back to top

## References

Hidalgo, Bertha, and Melody Goodman. 2013. “Multivariate or Multivariable Regression?” *American Journal of Public Health* 103 (1): 39–40. <https://doi.org/10.2105/AJPH.2012.300897>.
