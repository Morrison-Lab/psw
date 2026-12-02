# 

Code

Published

Last modified: 2026-12-02 10:28:18 (PST)

A [result](https://morrison-lab.github.io/mcs/proof-writing.html#def-result) holds only under its hypotheses. A statement that leaves one out is false, even when every case that its author had in mind meets the missing hypothesis. Before you state a result, look for a counterexample that meets every hypothesis that you wrote. If you find one, a hypothesis is missing: add it to the statement, and give the counterexample in a remark after the result, so the reader sees why the hypothesis is there. When an argument applies the result, check that its case meets every hypothesis, and say so where the argument cites the result. A definition is the mirror case: a condition that only a later result needs belongs in that result’s hypotheses, as the [Guidelines for defining terms](defining-terms.qmd#guidelines-for-defining-terms) section says.

> **NOTE:**
>
> **Example 1 (Adding convexity to the one-sided derivative test)**  
>
> > ❌ Let $c$ be a point where both [one-sided derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative)s of $f$ exist. If the [left-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-left-hand-derivative) is nonpositive ($f'_-(c) \le 0$) and the [right-hand derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-right-hand-derivative) is nonnegative ($f'_+(c) \ge 0$), then $c$ is a [global minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of $f$.
> >
> > ✅ Let $f$ be a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), and let $c$ be a point where both one-sided derivatives of $f$ exist. If the left-hand derivative is nonpositive ($f'_-(c) \le 0$) and the right-hand derivative is nonnegative ($f'_+(c) \ge 0$), then $c$ is a global minimizer of $f$.
>
> The cube function, $f(x) = x^3$, meets every hypothesis of the ❌ statement at $c = 0$, because both of its one-sided derivatives there are $0$. Yet $f(x) < f(0)$ for every negative $x$, so $0$ is not even a [local minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-local-minimizer). The cube function is not convex, so the ✅ statement does not apply to it. The two statements differ only in the convexity hypothesis. [mds#950](https://github.com/Morrison-Lab/mds/pull/950) adds the ✅ version to the mathematics prerequisites, with this counterexample in a remark after it. The symbols $f$, $c$, and $x$ are generic, because no shared macro names an arbitrary function or point.

No check can tell that a statement is missing a hypothesis, so this stays a writing rule that review enforces.

Back to top
