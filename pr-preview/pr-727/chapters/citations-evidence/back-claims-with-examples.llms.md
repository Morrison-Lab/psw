# 

Code

Published

Last modified: 2026-12-01 16:45:45 (PST)

In teaching notes, a claim about what a method does is an empirical or a theoretical claim like any other. Back it on the page: add an example that shows the behavior on real data, or a [result](https://morrison-lab.github.io/mcs/proof-writing.html#def-result) whose proof establishes it, and link the claim’s words to that example or result, as the [Link the words, not a trailing citation](#link-the-words) section asks. A claim with nothing behind it asks the reader to take the method’s behavior on trust, and a reader who has never seen the behavior cannot check it or recognize it in their own data.

> **NOTE:**
>
> **Example 1 (Backing the offsetting-weights claim with an example)**  
>
> > ❌ Source: `Correlated features, for example, can take large but offsetting weights.`
> >
> > ✅ Source: `Correlated features, for example, can [take large but offsetting weights](#exm-correlated-offsetting-weights).`
>
> The machine learning notes’ [regularization page](https://morrison-lab.github.io/lds/chapters/regularization.html) made the ❌ claim with nothing on the page to back it. The ✅ version links the claim to an example on the same page. That example fits players’ salaries in the [`Hitters` data](https://morrison-lab.github.io/lds/chapters/subset-selection.html#dat-hitters) ([James et al. 2021](#ref-james2021islr2)) on two standardized features, career at-bats and career hits, which are almost perfectly correlated. On both features, least squares gives slopes several times larger than the slope on hits alone, with opposite signs, and their sum is close to that single slope. A figure of the slope pairs from bootstrap samples shows them spread along the line where the two slopes sum to that single slope.

Back to top

## References

James, Gareth, Daniela Witten, Trevor Hastie, and Robert Tibshirani. 2021. *An Introduction to Statistical Learning: With Applications in r*. 2nd ed. Springer. <https://doi.org/10.1007/978-1-0716-1418-1>.
