# 

Code

Published

Last modified: 2026-12-01 16:50:25 (PST)

When a new [result](https://morrison-lab.github.io/mcs/proof-writing.html#def-result) is a case of a standard one, state it in the standard result’s own words and symbols, and cite that result instead of deriving it again. Name the object that the standard result is about, show that the new object is one, and cite. A reader who knows the standard result recognizes the new one at once, and a step that cites a checked result does not need checking again. The cited result may live on a prerequisite site: a course on prediction can cite the statistics notes for a fact about [estimators](https://morrison-lab.github.io/sds/estimation.html#def-estimator).

> **NOTE:**
>
> **Example 1 (Splitting a prediction’s expected squared estimation error through an estimator’s mean squared error)**  
>
> > ❌ The proof adds and subtracts the average fit inside the square, expands it, and shows that each cross term has expected value zero.
> >
> > ✅ The prediction $\predvalf{\predvar}$ is a one-dimensional [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) of the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) mean $\truemeanf{\predvar}$, and its expected squared estimation error $\ESEE{\predvalf{\predvar}}$ is its [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) as that estimator. So the [mean squared error decomposition](https://morrison-lab.github.io/sds/estimation.html#thm-mse-bias-variance) splits that estimation error into the squared [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias) plus the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the prediction.
>
> The ❌ proof derives a second time what the statistics notes already prove for every estimator. The ✅ proof frames the prediction as an estimator, so the split is one citation. As of 2026-12-01, the machine learning notes take each route once. The proof of their [theorem that splits off the noise variance](https://morrison-lab.github.io/lds/chapters/bias-variance.html#thm-bias-variance-split-noise) is one citation of the statistics notes, the ✅ route. The proof of their [theorem that splits the expected squared estimation error](https://morrison-lab.github.io/lds/chapters/bias-variance.html#thm-bias-variance-split-bias) derives the split again, the ❌ route that this rule replaces.

Deciding that two results are cases of one takes the meaning of both, so no check can enforce this rule, and review does.

Back to top
