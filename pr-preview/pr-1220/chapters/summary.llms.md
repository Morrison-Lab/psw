# Summary

Code

Published

Last modified: 2027-01-02 00:52:18 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. Anthropic’s AI model Claude drafted later revisions and additions. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

This chapter lists every rule of the book as a checklist. Use the checklist when you revise a draft: read the draft once for each group of rules, and fix each passage that breaks a rule. Each rule is stated in a few words here. Follow its link for the reasons and the exceptions.

# 1 Terms and notation

- [State what each term means in an explicit definition](../chapters/defining-terms.llms.md#provide-explicit-definitions), instead of leaving the reader to infer the meaning from context.

- [Define a term before the first passage that relies on it](../chapters/defining-terms.llms.md#define-terms-at-first-use), so that every link to a definition points backward. When no order allows that, keep the link and say that the definition comes later.

- [Put each definition in a div of its own](../chapters/defining-terms.llms.md#give-each-term-its-own-definition-block). Only full synonyms share one. Put commentary after the div, and never nest one theorem-type block inside another.

- [Give every key term a `#def-` div](../chapters/defining-terms.llms.md#give-every-key-term-a-formal-definition), even when an exercise, a solution, an example, or a sentence already explains the term. When another page defines the term, link that page instead.

- [Don’t nest definitions](../chapters/defining-terms.llms.md#do-not-nest-definitions): when a definition names a further term, define that term first, in its own div, and link it.

- [Keep only the defining statement in a definition block](../chapters/defining-terms.llms.md#put-only-the-defining-statement-in-a-definition-block), with no examples, special cases, motivation, or caveats. The block may also hold a schematic that shows the general idea, and the HTML comments that exempt it from checks.

- [Open a definition with the bold term](../chapters/defining-terms.llms.md#open-with-the-term), then say what the term is, and put the defining expression after that sentence.

- [Define a term by what it is, not by what it does](../chapters/defining-terms.llms.md#define-by-what-it-is): name the category of what the term refers to, say which members of that category it covers, and put what it does in a remark after the definition. For a property or a relation, say what it applies to. For a term with no earlier category, such as “set”, say that the definition is informal.

- [Name a function’s inputs as arguments, and make the analyst’s choice the subject](../chapters/defining-terms.llms.md#definition-arguments-and-choices): never say that inputs “vary” or that data are “fixed”, and open the definition of a chosen object with the choice.

- [Define a term directly, not as a list of changes to another term](../chapters/defining-terms.llms.md#define-a-term-directly). Relate the two terms in an example or a remark after the definition.

- [Use the fewest words and symbols that fix a term exactly](../chapters/defining-terms.llms.md#make-a-definition-concise): build on terms that are already defined, and link them, instead of spelling them out again.

- [Say in prose whether “is” defines or asserts](../chapters/defining-terms.llms.md#say-whether-is-defines-or-asserts). Outside a definition div, write “is defined as” to restate a definition, and link that definition. Write “equals” or “is the same as” when two separately defined concepts agree, and link the result that proves it.

- [Tell a definition apart from a way to compute it](../chapters/defining-terms.llms.md#tell-a-definition-from-a-computation). Define what a quantity is, and write “computes” for an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm), a formula, or code that finds its value.

- [Among equivalent definitions, define a concept by the one its name means](../chapters/defining-terms.llms.md#choose-the-definition-the-name-means), judged by the name’s plain-language meaning and etymology, and state the others as results.

- [Say what a name refers to](../chapters/defining-terms.llms.md#explain-the-name) in a remark after the definition, with a source, when the definition does not show it.

- [Define a set by one of the two kinds of description, and state the other as a result](../chapters/defining-terms.llms.md#implicit-or-generative-definition): choose the description the name means, or else the one the text’s later results use most, and prove that the other description gives the same set.

- [Define a concept by the parts it is made of](../chapters/defining-terms.llms.md#define-from-primary-objects), and state each provable relationship to another concept as a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) after the definition. A comparison with another concept goes in a remark.

- [Define a regression model by the distribution of its outcome](../chapters/defining-terms.llms.md#define-a-model-by-its-distribution) given the [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate)s, centered on a named [mean function](https://morrison-lab.github.io/sds/model-validation.html#def-mean-function). Derive the form with an error term as a result.

- [Define a distribution by its density or mass function](../chapters/defining-terms.llms.md#define-a-distribution-by-its-density) and its support, and prove its relationships to other distributions as theorems.

- [Define a concept in the most general form that the document needs](../chapters/defining-terms.llms.md#define-in-the-most-general-form), not only for the first case that the reader meets.

- [Keep a condition in a definition only when the definition breaks without it](../chapters/defining-terms.llms.md#state-only-the-conditions-a-definition-uses). An assumption that a later result needs goes in that result.

- [Compare a definition with at least two published ones before you settle it](../chapters/defining-terms.llms.md#compare-with-published-definitions), Wikipedia among them when it has an article, both when you write it and when you change what it requires. Look for an object that fits one version and not the other, and explain in a remark any difference that you keep.

- [State a quantitative term or a result in a sentence and in a display equation](../chapters/defining-terms.llms.md#state-definitions-in-prose-and-an-equation), both in the same block, and build the equation from terms already defined.

- [Display only the defining equation in a definition](../chapters/defining-terms.llms.md#put-only-the-defining-equation-in-a-definition), and state each equality or equivalence that follows from it as a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) of its own. State the result after the definition, unless the two sides are [the same characteristic of two variables](../chapters/notation.llms.md#writing-the-same-characteristic-of-two-variables).

- [Give every equation in a definition a left-hand side](../chapters/defining-terms.llms.md#definition-equations-have-a-left-hand-side): the defined symbol on the left, as in $\obsloss{\iobs} = \crossentropyf{\vp_{\iobs}}{\vq_{\iobs}}$, never a bare [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression). A formula in a table’s “Definition” column follows the same rule, unless another column shows the symbol.

- [Write both sides of a definition in the same notation](../chapters/defining-terms.llms.md#same-notation-on-both-sides): the right side expands the definition of the object that the left side names, and does not describe that object in another way.

- [Write a definition with an expectation operator](../chapters/defining-terms.llms.md#write-a-definition-with-an-expectation) when the quantity is a probability-weighted sum or integral of a function of a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable). Keep the sum or integral when no expectation expresses the quantity, or when the definition is the one of expectation itself.

- [Write the defining expression with the highest-level macros available](../chapters/defining-terms.llms.md#use-the-highest-level-macros). Among equivalent expressions that the name does not choose between, use the one that shows the most important property. Do not make the right side only the name or symbol of another defined quantity, unless the two terms are synonyms.

- [Give a term a symbol or a macro when it appears in two or more formulas](../chapters/defining-terms.llms.md#give-a-recurring-object-a-symbol). A term that appears only in words needs none.

- [Define a new symbol directly from the objects it summarizes](../chapters/defining-terms.llms.md#define-a-symbol-by-its-literal-meaning), and prove each equivalent form as a result.

- [Give a count its own symbol](../chapters/defining-terms.llms.md#give-a-count-its-own-symbol) before a rate or another formula that is built on the count.

- [Pair each quantity named in prose with its symbol](../chapters/defining-terms.llms.md#pair-each-term-with-its-symbol), once in each div or passage, including each quantity in a chain of “of” phrases.

- [Keep the symbols and the concept names of the result that introduces an object](../chapters/defining-terms.llms.md#reuse-the-introducing-notation) in every later definition about that object.

- [Give every definition an example and a counterexample](../chapters/defining-terms.llms.md#provide-examples-and-counterexamples), each in its own block after the definition. A counterexample looks as if it fits the definition but does not.

- [Put a figure in the first example after each definition](../chapters/defining-terms.llms.md#follow-a-definition-with-a-figured-example), unless nothing can be drawn. A schematic in the definition does not replace that figure.

- [Put each special case in an example block of its own](../chapters/defining-terms.llms.md#examples-from-general-to-specific) right after the definition, and link each block back to the definition or to the example that it specializes.

- [Name the synonyms](../chapters/naming-terms.llms.md#name-the-synonyms): list every name of a concept in its `#def-` div title, separated by commas, with the primary name first, bold each name where it first appears in the definition, and say which one the document uses. Name each near-synonym in the definition block or in a callout beside it, and state how it differs.

- [Give a hyponym its own `#def-` div](../chapters/naming-terms.llms.md#tell-synonyms-from-hyponyms): a hyponym names a special case, as “[linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression)” does for “[regression model](https://morrison-lab.github.io/rme/chapters/Intro-to-GLMs.html#def-regression-model)”, so never put it in the title of the general term’s div or introduce it with “also called”.

- [Treat two names as two concepts](../chapters/naming-terms.llms.md#tell-synonyms-from-equivalent-concepts) when each name has its own natural definition, even if the concepts are equivalent. Give each concept its own definition and an example, and state in a theorem that the two agree, instead of listing both names in one title.

- [Cite the Wiktionary or Wikipedia entry for a defined name, when the whole name has one](../chapters/naming-terms.llms.md#cite-defined-name-entries) as an ordinary `[@key]` citation at the end of the defining sentence, never as a link on the bolded name, so a name with an entry of its own gets one citation.

- [Give each mathematical statement an example](../chapters/defining-terms.llms.md#mathematical-statements-require-examples) that applies it.

- [Link an earlier site’s definition instead of defining a concept again](../chapters/naming-terms.llms.md#link-an-earlier-sites-definition): before adding a definition or [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), search the same site and earlier sites for it, by name and by meaning.

- When no earlier page or site defines a term, [write its definition in the earliest document that needs it](../chapters/referring-to-terms.llms.md#define-in-the-earliest-document).

- [Put a definition restated in local notation in a recall div](../chapters/naming-terms.llms.md#restate-a-definition-in-a-recall-div): a `.recall` div titled “Recall:” and the term, which links the original `#def-` div.

- When a page’s whole title names a concept, or two concepts joined by “and”, [show each concept’s definition on the page](../chapters/naming-terms.llms.md#define-the-concept-in-the-title) before anything that relies on it. When the page is the earliest one whose readers need the concept, put its one `#def-` div there, moving it if another page has it, and link to it from each other page that uses the term. Otherwise, restate the definition in a recall div that links to the original, even in the same notation. When the title only uses a term, as “Choosing a model” does, a link to its definition is enough. Read the page’s title before you replace a definition with a link. When you edit a definition or a result on any page, check that the page shows, or links to, the definition of each term that the edited line is built from.

- [State a defined quantity’s expression, and then read it aloud in a sentence](../chapters/defining-terms.llms.md#give-a-defined-quantity-its-expression-and-its-prose-reading) that says the same as the expression. A term with no mathematical form needs only the prose.

- [Give an activity and the quality of doing it separate definitions](../chapters/defining-terms.llms.md#define-an-activity-separately-from-doing-it-well): define “fitting” on its own, and define “a good fit” with the quantity that measures it and the threshold or ordering to apply.

- [Put the general definition first](../chapters/defining-terms.llms.md#order-general-definition-then-examples), then one example for each special case, from the most general to the most specific, and then any remarks. Never define the general concept by listing its special cases.

- [Check each definition for the common faults](../chapters/defining-terms.llms.md#common-pitfalls-to-avoid): a term used in its own definition, definitions that lead back to each other, vague words, no example, and a characteristic without its object, such as “the mode” with no “of the density function”.

- [Put each definition and each result in its Quarto div](../chapters/defining-terms.llms.md#using-theorem-environments-in-quarto), and choose the type of a result by its role. Test the names corollary, lemma, theorem, and proposition in that order, and use the first one that fits.

- [Define the estimand before its estimator](../chapters/statistical-terms.llms.md#distinguish-estimands-from-estimators): give the two separate notation, and keep that order across the document.

- [Name the estimand, with a link, in the first sentence of an estimator’s or an estimate’s definition](../chapters/statistical-terms.llms.md#name-the-estimand-in-the-estimator), as in “is the plug-in estimate of its [accuracy](https://morrison-lab.github.io/lds/chapters/first-model.html#def-accuracy-probability)”, not in an aside between the subject and the verb. Add no sentence there, or in a remark right after it, that explains the hat. Only a page that introduces the hat convention, an exercise that asks what the hat means, or a note on a clash with another use of the mark explains it.

- [Define an estimator or an estimate by the strategy that gives it](../chapters/statistical-terms.llms.md#introduce-an-estimator), such as [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle), not by its closed form or as another named estimator. After the definition, say what the strategy assumes, and state the closed form as a result with its conditions and a proof. Give what is known about the estimator’s [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias), [consistency](https://morrison-lab.github.io/sds/estimator-properties.html#def-consistent), and [standard error](https://morrison-lab.github.io/sds/estimation.html#def-SE). Then compute it from real data. Define by a formula only a statistic whose name means that formula, such as a [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean), or an estimator that no strategy gives.

- [Name the target of each estimator and predictor](../chapters/statistical-terms.llms.md#name-the-target-of-every-estimator-and-predictor): a [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) targets the new outcome, not the [population mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation).

- [Say which error you mean](../chapters/statistical-terms.llms.md#say-which-error): the quantity measured, the data, and whether it is a sample value or an [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation).

- [Qualify “mean” and “average”](../chapters/statistical-terms.llms.md#qualify-mean-and-average-as-population-or-sample) as population or sample.

- [Name each quantity for the kind of quantity it is](../chapters/statistical-terms.llms.md#name-a-quantity-for-what-it-is): a [residual variance](https://morrison-lab.github.io/lds/chapters/noise.html#def-residual-variance) is a [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance), not an “irreducible error”.

- [Name the model and the method that fits it separately](../chapters/statistical-terms.llms.md#name-the-model-and-the-fitting-method-separately): “a [logistic regression](https://morrison-lab.github.io/rme/chapters/logistic-regression.html#def-logistic-regression) model [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) by [Bayesian](https://morrison-lab.github.io/sds/bayesian-inference.html#def-bayesian-paradigm) inference”, since only the method is Bayesian.

- [Make the fitted model the subject](../chapters/statistical-terms.llms.md#make-the-fitted-model-the-subject-not-the-fitting-procedure), not the fitting procedure.

- [Write “prediction rule”](../chapters/statistical-terms.llms.md#use-prediction-rule-only-for-a-fitted-model-in-its-role-as-a-predictor) only for a fitted model in its role as a predictor.

- [Write a predicted value](../chapters/statistical-terms.llms.md#write-a-predicted-value-with-the-predicted-value-macro) with `\predvalf` or `\candpredvalf` where the equation or the sentence names the [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate) value, and with `\predval` only where neither does.

- [Apply a function to its argument](../chapters/statistical-terms.llms.md#apply-a-function-to-its-argument-with-the-macros-f-form) with the macro’s `f` form.

- [Write “the intercept term”](../chapters/statistical-terms.llms.md#tell-the-intercept-of-a-function-from-the-intercept-term-of-an-expression) for the constant term of an expression, and “the intercept of” a named function for its value at 0.

- [Call the distribution Gaussian](../chapters/statistical-terms.llms.md#call-the-distribution-gaussian), not normal, and keep “normal” in a quoted title, in a name such as `rnorm`, and for other concepts, such as the [normal equations](https://morrison-lab.github.io/sds/correlation-regression.html#def-normal-equations).

- [Call an exponentiated coefficient of a logistic regression model an odds multiplier](../chapters/statistical-terms.llms.md#call-the-exponentiated-coefficient-an-odds-multiplier), not an odds factor.

- [Say which variables “multivariate” counts](../chapters/statistical-terms.llms.md#say-which-variables-multivariate-counts): write “with several [predictors](https://morrison-lab.github.io/pds/loss-risk.html#def-input)” or “with several [outcomes](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome)” instead of the word.

- [Keep an entrenched misnomer, and explain it at its definition](../chapters/naming-terms.llms.md#keep-an-entrenched-misnomer), in the definition div or in a remark right after it.

- [Define and link every technical term at its first use](../chapters/referring-to-terms.llms.md#define-and-link-every-technical-term-at-its-first-use-in-each-div) in each div and in each prose passage.

- [Link the longest phrase that has a definition](../chapters/referring-to-terms.llms.md#link-the-longest-defined-phrase), not a shorter term inside it.

- [Link a term that a check flags](../chapters/referring-to-terms.llms.md#link-a-flagged-term-never-delete-it) instead of deleting the term.

- [Link the term where the sentence uses it](../chapters/referring-to-terms.llms.md#link-the-term-where-the-sentence-uses-it-not-in-a-parenthetical-list), not in a parenthetical list after the sentence.

- [Name the type of content beside a title](../chapters/referring-to-terms.llms.md#name-the-content-type-when-you-refer-to-a-title): “the *Title* chapter”, not the title alone.

- [Turn a presupposition into an explicit entailment](../chapters/referring-to-terms.llms.md#turn-a-presupposition-into-an-explicit-entailment): state a presupposed fact as a claim of its own, before the sentence that relies on it.

- [Presuppose only what the reader has encountered](../chapters/referring-to-terms.llms.md#do-not-presuppose-what-the-reader-has-not-encountered): introduce what a “the …” phrase refers to before the phrase, and link the phrase to it when the two are in different divs or passages. In a div, name a referent that sits outside the div instead of writing “it” or “they” for the referent.

- [Introduce an object with “a” before you call it “the”](../chapters/referring-to-terms.llms.md#introduce-an-object-with-a): “Let $\classrule$ be a [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule) with …”, and then “the classifier”.

- [Say which estimate, probability, or model you mean](../chapters/referring-to-terms.llms.md#say-which-one): write the full name at the first mention in each div and each passage, and as the text of a link to the object’s definition. Shorten it to a generic noun, as in “the estimate”, only when the div or the passage mentions only one object of that kind. Otherwise, write the full name every time, or the noun and its symbol when the object has no name of its own.

- [Write “the” in mathematics only for an object shown to be unique](../chapters/referring-to-terms.llms.md#the-claims-uniqueness): “a minimizer” until there is exactly one, “the minimizer” after.

- [Write “so” or “therefore” only before an entailment](../chapters/referring-to-terms.llms.md#use-a-deductive-connective-only-before-an-entailment) of the claims before it; state a choice or a further assumption as a claim of its own.

- [Prefer interval notation to a double inequality](../chapters/notation.llms.md#avoiding-double-inequalities): $x \in (a, b)$ rather than $a < x < b$.

- [Name a complicated middle term](../chapters/notation.llms.md#constraining-a-complicated-middle-term) before you constrain it, and compare three different quantities in separate statements, unless the order of all three is the point.

- [Write “near” as membership in a ball](../chapters/notation.llms.md#writing-a-neighborhood-as-a-ball-not-an-inequality): $\vx$ is in the [ball](https://morrison-lab.github.io/vcods/vector-calculus-hessian.html#def-ball) $\ball{\vx^*}{\tolin}$, not an inequality on the distance. Keep the inequality when the distance itself is the point.

- [Write a minimizer with arg min, and use “](../chapters/notation.llms.md#writing-a-minimizer-with-arg-min)$\in$” unless it is unique: $\evcoef \in \amin_{\vcoef} \RSS(\vcoef)$, not an inequality over every $\vcoef$.

- [Parenthesize to show precedence](../chapters/notation.llms.md#parenthesizing-to-show-precedence): $(x \in A) \lor (x \in B)$ rather than $x \in A \lor x \in B$.

- [Abstract each sub-expression you are not manipulating](../chapters/notation.llms.md#abstract-unused-subexpressions) to a symbol, such as $\mu$ for $\E{X}$.

- [Name each chunk of an expression that repeats or that is one idea](../chapters/notation.llms.md#making-expressions-concise), such as a [prediction error](https://morrison-lab.github.io/pds/loss-risk.html#def-prediction-error), and write its macro wherever the chunk appears. Search the shared macros for the chunk first.

- [Color the few terms that recur in a long expression](../chapters/notation.llms.md#color-coding-recurring-terms): at most three colors in one display, and the same color for a term across the passage. Use the macros `\colorterma`, `\colortermb`, and `\colortermc` in that order, never a raw color, and state the color key in words before the display.

- [State each assumption before the step that uses it](../chapters/derivations.llms.md#stating-assumptions-before-using-them), and list the assumptions apart from the names that you introduce.

- [Use each verb for its own job](../chapters/derivations.llms.md#choosing-the-verb-for-each-step-let-suppose-by-and-denote): “let” introduces an object, “suppose” states a condition, “by” names the source of a consequence, and “denote” names notation.

- [Introduce each symbol in its own sentence](../chapters/derivations.llms.md#introducing-a-symbol-in-its-own-sentence): “Let $\matr{\covmat}$ be the [covariance matrix](https://morrison-lab.github.io/pds/covariance-matrix.html#def-cov-vec-x) of the [random vector](https://morrison-lab.github.io/pds/random-vectors.html#def-random-vector) $\vX$”, not “With $\matr{\covmat}$ the covariance matrix of the random vector $\vX$”.

- [Give the definitions and the data one paragraph, and the conclusions the next](../chapters/derivations.llms.md#separating-the-framing-from-the-conclusions).

- [Write a quantity’s symbol on the left](../chapters/derivations.llms.md#writing-a-quantitys-symbol-on-the-left) when you state its value.

- [Do one operation per step](../chapters/derivations.llms.md#one-operation-per-step) in a [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation). A change of notation counts as an operation. Justify each step beside it, except for arithmetic on numbers and for a display of one or two steps whose introducing sentence gives the reason.

- [Justify each step with the standard name of its rule](../chapters/derivations.llms.md#name-a-step-by-its-standard-rule): “distribute the sum over the terms”, not “split the sum”.

- [Prove a fact that the reader has not seen](../chapters/derivations.llms.md#using-a-fact-the-reader-has-not-seen) before the step that uses it, in a short [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation) or exercise of its own, and cite that proof at the step.

- [Have a program check each step of a displayed derivation](../chapters/derivations.llms.md#have-a-checker-read-every-step) in a notes repository, as well as a reviewer. When the program rejects a step, fix the step or name the rule that it needs, but never name a broader rule than the step’s citation supports.

- In a derivation, link each reason that names a definition or a result inside the math, as in the [Link each reason inside the math](../chapters/derivations.llms.md#link-each-reason-inside-the-math) section, and do not also list the reasons in prose.

- [Start a derivation from the side that simplifies](../chapters/defining-terms.llms.md#start-from-the-side-that-simplifies), instead of bringing in a term from nowhere.

- [Give applying a definition its own step](../chapters/derivations.llms.md#applying-a-definition-is-a-step), and never skip that step. Say which definition it applies.

- [Show why you need a result before you derive it](../chapters/derivations.llms.md#show-why-you-need-a-result-before-you-derive-it), and [color each result where it is used](../chapters/derivations.llms.md#color-where-a-result-is-used).

- [Put one equals sign on each line](../chapters/derivations.llms.md#one-equals-sign-per-line): split a chain such as $a = b = c$ into the rows of an aligned display. Set three or more equations listed one after another in a sentence as a display, one equation on each row, not as a bullet list unless each equation needs words of its own.

- [Distinguish a function from its value](../chapters/functions-variables.llms.md#functions-and-their-values).

- [Name the type of each function and procedure](../chapters/functions-variables.llms.md#types-of-functions-and-procedures) when you define it: the set that its argument comes from, the set that its values lie in, and the kind of object that each input and output is. Call it a “function”. Never call it a “rule” or a “map”. The term “prediction rule” is the exception.

- [Put a label in words before each inline symbol](../chapters/functions-variables.llms.md#label-every-inline-symbol): “the outcome $\outvari$”, not “$\outvari$” alone.

- [Name a function’s domain and codomain in words, with “from” and “to”](../chapters/functions-variables.llms.md#naming-domain-and-codomain), and in arrow notation, and keep “maps” for what it does to each element.

- [Write a quantity’s argument as the object that the quantity is computed from](../chapters/functions-variables.llms.md#writing-a-quantitys-argument-as-what-it-depends-on): the expected squared error of the [prediction](https://morrison-lab.github.io/lds/chapters/course-overview.html#def-predicted-value) $\predvalf{\predvar}$ is $\ESE{\predvalf{\predvar}}$, not $\ESE{\predvar}$.

- [Distinguish a random variable from its value](../chapters/functions-variables.llms.md#random-variables-and-their-values): $Y_i$ before the data, $y_i$ after, and call each a “variable” or a “value” in the words too.

- [Say where the randomness comes from](../chapters/functions-variables.llms.md#say-where-the-randomness-comes-from): write “[randomly sampled](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-random-sample) from a [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population)” or “from a [data-generating process](https://morrison-lab.github.io/sds/simulation-studies.html#def-data-generating-process)”, not a bare “random” dataset.

- [Write each parameter with a Greek letter](../chapters/notation.llms.md#writing-parameters-with-greek-letters), such as $\vcoef$ and $\intcoef$ for a [hyperplane](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-hyperplane)’s [normal vector](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-normal-vector) and [offset](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-affine-offset), and keep Latin letters for variables, indices, and [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). A [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) that picks out a map gets a capital Greek letter, even a capital Alpha that prints like a Latin A.

- [Use the notation that matches a quantity’s name](../chapters/functions-variables.llms.md#matching-names-and-notation), keep the pairing the same everywhere, and show in a definition’s display the quantity that its name describes.

- [Choose the notation that best represents the concept](../chapters/notation.llms.md#using-the-notation-that-best-represents-the-concept): the most specific symbol that names the object, and the same symbol for that object on every page and site, unless that breaks an established convention of the field.

- [Write the product of two vectors that gives a number as a dot product](../chapters/notation.llms.md#writing-dot-products): $\dprod{\vx}{\vcoef}$. Do not write it with inner-product brackets or as a transpose times a vector. Keep the transpose in a product of [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), an outer product, or a quadratic form, and keep the brackets where the text means any inner product.

- [Keep the predictor matrix and the design matrix apart](../chapters/notation.llms.md#writing-the-predictor-and-design-matrices): $\mX$ holds the raw inputs, and $\design$ holds the inputs after any [feature map](https://morrison-lab.github.io/lds/chapters/cnn-rnn.html#def-feature-map), with the column of ones for the [intercept term](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept-term).

- [Write a matrix element in bold](../chapters/notation.llms.md#writing-matrix-elements), with the matrix’s own letter and its subscripts, as in $\mcoef_{\rowidx\colidx}$.

- [Keep the mean function and the prediction function apart](../chapters/notation.llms.md#writing-the-mean-function-and-the-prediction-function): $\truemean$ is the [population mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the outcome given the inputs, and $\epredfn$ is the [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) prediction function.

- [Write the log-odds as an eta](../chapters/notation.llms.md#writing-the-log-odds), $\logodds$, wherever the quantity is the log-odds.

- [Choose each delimiter and script by what it says](../chapters/notation.llms.md#choosing-delimiters-and-scripts):

  - Parentheses hold the argument of a function, square brackets hold the argument of an [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation), and curly braces hold the members of a set.
  - A subscript says which one, and a superscript is a power.
  - An [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)’s index stays bare in its subscript, and an iteration’s index goes in parentheses in the superscript.

- [Show how the same characteristic of two variables compares](../chapters/notation.llms.md#writing-the-same-characteristic-of-two-variables), such as two means or two [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance)s, conditional or not:

  - If the two can differ, write both with the same letter, and subscript each symbol with its variable. For example, the means of systolic blood pressure $S$ and diastolic blood pressure $D$ are $\mean_S$ and $\mean_D$.
  - If the two are always equal, first state the equality with the operator on both sides. Then define one symbol for the shared value, with neither variable as its subscript.

- [State each formula on a reference sheet in its general form](../chapters/notation.llms.md#stating-formulas-in-their-general-form), and add a specific case only as a labeled example beside it.

- [Give each quantity](../chapters/functions-variables.llms.md#give-each-quantity-its-own-symbol) its own symbol: never write two different quantities with one glyph, nor one quantity with two notations. Label an [estimation error](https://morrison-lab.github.io/sds/estimation.html#def-estimation-error) with the hatted symbol of its [estimand](https://morrison-lab.github.io/sds/estimation.html#def-estimand), as in $\erf{\emean}$.

- [Write each symbol through a shared macro](../chapters/notation.llms.md#using-shared-macros).

- [Define a group variable from several attributes](../chapters/notation.llms.md#defining-a-group-variable-from-several-attributes): say which attributes define the groups and how they combine.

- [Call a covariate’s categories groups and the outcome’s categories classes](../chapters/notation.llms.md#naming-covariate-groups-and-outcome-classes).

- [Give each covariate a letter that suggests what it measures](../chapters/notation.llms.md#naming-covariates-and-their-coefficients), and subscript its coefficient, its [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) coefficient, and any interaction coefficient with the same letters, as $\coef{w}$, $\hcoef{w}$, and $\hcoef{wa}$, not $\coef{1}$.

- [Develop the notation for an analysis from its data and its question](../chapters/notation.llms.md#developing-the-notation-for-one-analysis): index each level of the data, write the question in symbols before you choose a model, and list every symbol in a table with its units and its column.

- [Write out notational shorthands](../chapters/notation.llms.md#writing-out-notational-shorthands), such as the limits of a sum.

- [Keep formulas inside sentences](../chapters/mathematical-writing.llms.md#keep-formulas-inside-sentences): [put words between two formulas](../chapters/mathematical-writing.llms.md#separate-formulas-with-words), and [start a sentence with a word](../chapters/mathematical-writing.llms.md#do-not-start-a-sentence-with-a-symbol), not a symbol.

- [Read each sentence with its formulas replaced by a placeholder](../chapters/mathematical-writing.llms.md#test-the-sentence-with-the-formulas-removed), and rewrite the sentence if it no longer reads smoothly.

- [Say what each formula does and why the next one follows](../chapters/mathematical-writing.llms.md#tie-formulas-together-with-commentary), instead of listing formulas with no words between them.

- [Write each sentence in words or in math](../chapters/mathematical-writing.llms.md#write-each-sentence-in-words-or-in-math-not-both), not half in each. One inline expression inside a word sentence is fine.

- [When a sentence states a mathematical relationship, also display it as a formula](../chapters/mathematical-writing.llms.md#give-every-relationship-stated-in-words-a-formal-expression), with every condition that the sentence gives.

- [Display and number each key equation](../chapters/mathematical-writing.llms.md#display-and-number-the-formulas-that-matter): the conclusion of a theorem, an equation that a proof builds toward, and an equation that a later step refers to.

- [Write “an element” of a set](../chapters/mathematical-writing.llms.md#keep-subscripts-under-control) instead of numbering the elements, unless you need two specified ones.

- [Use “we” for the author and the reader together](../chapters/mathematical-writing.llms.md#choose-the-voice-and-the-person): “we prove”, not “it can be proved”. Write “assume that”, not “assume” alone.

- [Name each predicate inside a formula](../chapters/mathematical-writing.llms.md#name-predicates-in-formulas), as in $\neg E(n)$ with $E(n)$ defined, not as a phrase in words.

- [Write logical symbols as words in prose](../chapters/mathematical-writing.llms.md#write-logical-symbols-as-words), and [as symbols in a displayed equation](../chapters/mathematical-writing.llms.md#use-quantifier-symbols-in-displays): “for every” in a sentence, and $\all$ in a display.

- [Give the values for which an equation holds](../chapters/mathematical-writing.llms.md#state-in-the-display-where-the-equation-holds) inside the display, when it holds for only some values of a variable, as in $\antideriv'(\realvar) = \genfnf{\realvar}, \ \all \realvar \in [\lowend, \highend]$.

- [Put each quantifier before the statement it governs](../chapters/mathematical-writing.llms.md#put-quantifiers-first) when the statement has two quantifiers or a trailing one could attach to more than one clause.

- [Punctuate a displayed formula as part of its sentence](../chapters/mathematical-writing.llms.md#punctuate-displayed-formulas): a comma or a period after it, and no colon before it unless the sentence needs one.

- [Use the present tense](../chapters/mathematical-writing.llms.md#use-the-present-tense) for what the text states, defines, and shows: “we show”, not “we will show”.

- [Introduce a theorem with a complete sentence](../chapters/mathematical-writing.llms.md#introduce-a-theorem-with-a-sentence), and [state it so that it stands alone](../chapters/theorems.llms.md#make-the-statement-stand-alone).

- [State every hypothesis that the result needs](../chapters/theorems.llms.md#state-every-hypothesis-that-the-result-needs), and give the counterexample that shows why in a remark. Title the remark with what can happen without the hypothesis, not with “the condition is needed”.

- [Name each hypothesis in words, with the condition in math beside it](../chapters/theorems.llms.md#name-every-hypothesis-in-words): “a positive number $\realvar$ ($\realvar > 0$)”, not “$\realvar > 0$” alone.

- [Keep a theorem’s statement to one short sentence](../chapters/theorems.llms.md#state-a-theorem-in-one-short-sentence) when you can, with the comments and the motivation before it and the proof after it.

- [Title a result with a sentence that says what it states](../chapters/theorems.llms.md#title-a-result-with-the-sentence-it-states), not with a noun phrase. Put a customary name first, followed by a colon.

- [Say the title’s sentence again in the statement](../chapters/theorems.llms.md#state-the-titles-sentence-again-in-the-statement-in-words-and-in-symbols), first in words and then as a displayed formula.

- [Delete a symbol that nothing refers to](../chapters/theorems.llms.md#use-no-symbol-that-the-statement-does-not-need). When a relation holds for a second object, name the relation instead of citing its equation number.

- [Word parallel results the same way](../chapters/theorems.llms.md#repeat-the-wording-of-parallel-results-then-point-out-the-difference), and then say what differs.

- [Write a direct proof](../chapters/theorems.llms.md#choose-the-proof-that-fits-the-claim) rather than a proof by contradiction, where a direct proof will do.

- [Open a proof with its main idea](../chapters/theorems.llms.md#state-a-proofs-main-idea-first), in one sentence: the fact from which the rest follows by standard steps. State the fact itself, not “the idea of this proof is …”. Build the shortest complete proof from that sentence: add a step only when it answers a question that the reader would ask, and still show each operation. When a proof needs two ideas, open each part with its own. Before you repair a proof, write down the idea of the old version, and change only the step that fails. If the idea itself fails, tell your coauthors why before you replace it, and then tell them what the new proof leaves out. A proof that only cites a solution or another result needs no such sentence, but the solution of its own exercise opens with the idea.

- [State a step that a reader could reuse as a result of its own](../chapters/theorems.llms.md#cite-each-reusable-step-as-its-own-result), and cite it instead of deriving it inside a proof or a solution.

- [State a case of a standard result in that result’s words and symbols](../chapters/theorems.llms.md#frame-a-result-as-a-case-of-a-standard-result-and-cite-it), and cite the standard result instead of deriving it again.

- [Say what an algorithm computes before you say how](../chapters/algorithms.llms.md#what-before-how): its name and purpose, its input with every condition that the input must satisfy, its output, and the main idea. For an algorithm of one or two steps, one sentence can hold them all. If the output is an approximation, say how close it is. Say what happens when the input breaks a condition. If someone else published the algorithm, cite the source.

- [Choose the form that an algorithm’s steps need](../chapters/algorithms.llms.md#choose-the-form): a sentence for one or two steps, a numbered list for steps in a fixed order with at most one group that repeats, and [pseudocode](../chapters/algorithms.llms.md#def-pseudocode) for repeats inside repeats or for a condition that decides which step comes next. In pseudocode, number the lines, leave out details that only a computer needs, and explain each symbol that differs between languages. Do not print code in place of the description, unless the code is the subject. Introduce a numbered list or pseudocode with a complete sentence or with a phrase that ends with a colon. Give the steps a number or a title if you refer to them anywhere else.

- [Write steps that a reader can follow in only one way](../chapters/algorithms.llms.md#steps-one-way):

  - Define each name. Give it a first value before a step uses it.
  - Put one action in each step. Start a step in a sentence or a numbered list with a verb.
  - Say which steps repeat, and whether the stopping rule is checked before or after them.
  - Give a stopping rule that a reader can check, never “until convergence”. If the rule might never be met, give a largest number of repeats, and say what to return there.
  - Cover every case, including ties.
  - For random draws, say what is drawn, from what, how many times, and whether an item can be drawn again.

  Ask someone who does not know the algorithm to carry out the steps, and add each detail that the person has to ask about.

- [Work a small case of an algorithm by hand](../chapters/algorithms.llms.md#work-a-small-case), and show every value in each repeat, with any random draws. Choose an input that uses every step, or add a second input for the steps that the first one misses.

- [Say when an algorithm works, and how long it takes](../chapters/algorithms.llms.md#known-properties): whether it stops, whether its output is correct, its [running time](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-running-time), and the inputs for which it fails. Prove that the output is correct, cite a proof, or say that you only tested the algorithm and describe the tests. If the algorithm may never stop, name the inputs for which that can happen. Keep what you proved apart from what you saw in tests.

- [Match the description of an algorithm to the code that you ran](../chapters/algorithms.llms.md#match-the-code): run the code on the small case, with any random draws that you used by hand, use the same names in both, report every setting, even a default, and explain each difference. If you called someone else’s function, name the function, its package, and its version, and name the algorithm that its documentation names. Share the code with its [seed](https://morrison-lab.github.io/sds/simulation-studies.html#def-seed), or say why you cannot and put the seed in the description. Change the code and the description together.

- [Translate between a formula and a sentence by meaning](../chapters/mathematical-writing.llms.md#translate-by-meaning-not-symbol-by-symbol): name each quantity by what it measures. Apply the operations in the order that the meaning requires. Test the formula with numbers that make the sentence true. Translate the result back. Compare that translation with the original.

- [Check a sentence against its formula, symbol by symbol](../chapters/mathematical-writing.llms.md#check-the-finished-pair-symbol-by-symbol): the same quantity, the same data, and the same kind of average. When you change one, change the other in the same edit.

- [Keep every formula](../chapters/mathematical-writing.llms.md#keep-the-formula-when-you-reword-the-passage) when you reword a passage: change a symbol that is out of date, and leave the rest of the formula as it was.

- [Give the formula when you ask a person or an AI assistant for code](../chapters/mathematical-writing.llms.md#state-an-analysis-as-a-formula-when-you-ask-for-code): define each symbol, with its units and the name of its column in the data, state each assumption that the formula does not show, and state the quantity to report in terms of the model’s parameters.

- [Lead in to each stage of a sequence with a sentence](../chapters/mathematical-writing.llms.md#lead-in-each-stage-with-a-sentence), not a fragment that reads as a label.

- [Spell out a number used as an adjective](../chapters/mathematical-writing.llms.md#write-numbers-according-to-how-they-are-used), and write the numeral for a number used as a name.

# 2 Claims and evidence

- [Support every claim](../chapters/supporting-claims.llms.md#why-claims-need-support) with a citation, with data, or with an argument that the reader can check.
- Match the support to the kind of claim:
  - An [empirical claim](../chapters/supporting-claims.llms.md#empirical-claims) needs the data, the methods that produced them, or a study that collected them.
  - A [theoretical claim](../chapters/supporting-claims.llms.md#theoretical-claims) needs a [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation), an argument with stated [premise](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-premise)s, or a paper that developed or validated the theory.
  - A [methodological claim](../chapters/supporting-claims.llms.md#methodological-claims) needs a methods paper or textbook, evidence of how the method performs, or a published [consensus statement](../chapters/supporting-claims.llms.md#methodological-claims).
- [State common knowledge in your field](../chapters/supporting-claims.llms.md#common-knowledge) without a citation, and cite a source when you are in doubt.
- [Claim only what the argument needs](../chapters/supporting-claims.llms.md#claim-only-what-the-argument-needs). In a claim that supports later steps, delete a word such as “only” or “always” if those steps follow without the word.
- [Back every claim that the page does not prove on the spot](../chapters/supporting-claims.llms.md#back-claims-with-examples) with an example or a linked [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result).
- [Compare every member of a group](../chapters/supporting-claims.llms.md#check-superlatives), or cite a source that did, before you call one of them “the most common”, “the largest”, or another superlative. When each person makes only one choice, a choice that more than half of the people made needs no comparison. Name the group and the measure. If the top two are close, give both values. If they are tied, say so. If the values come from a sample, claim the order only for that sample, unless an analysis supports the same order in the population. If you have no comparison, give the value for the one member or delete the claim, and do not write “one of the most common” instead. Write “most” only for more than half. Before you call a study “the first” or “the only” one of its kind, search for others, and say what your search found. Check a superlative that you copy from a source in the same way, and cite the source that made the comparison.
- [Explain each arbitrary choice in an analysis](../chapters/supporting-claims.llms.md#explain-analysis-choices), such as a bin width or a cutoff. State in detail what you chose, what the alternatives were, and why you chose this one.
- [Correct a wrong value itself](../chapters/supporting-claims.llms.md#correct-the-value), or a wrong table row, formula, or command, instead of putting a warning near it. If you only suspect an error, check the value against its source first. If the value is right only under a condition, keep it and state the condition where a reader who copies the value will copy it too. Delete a wrong value that you cannot correct, and say in its place that it is missing, and why. Leave raw data unchanged, and replace each wrong value in a prepared copy, or mark it as missing there. Tell readers to use the prepared copy, and list the wrong values in the data dictionary. For data or code that you already shared, publish a corrected version, and name it in a warning on the old one. For a paper that a journal has published, follow the steps in the [Correcting a published paper](../chapters/published-corrections.llms.md) chapter.
- [Do not substitute flippancy for support](../chapters/supporting-claims.llms.md#do-not-substitute-flippancy-for-support), such as calling a step “trivial”.
- [Replace a claim that a step is obvious](../chapters/supporting-claims.llms.md#replace-appeals-to-obviousness) with a [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation), a citation that names the part of the source, or a cross-reference.
- [Check a step that you want to call trivial](../chapters/supporting-claims.llms.md#trivial-and-trivially), and write it out if it takes only a line.
- [Check each argument for reasoning errors](../chapters/supporting-claims.llms.md#check-for-fallacies):
  - a [word used in two senses](../chapters/supporting-claims.llms.md#avoid-equivocation)
  - an [“either … or”](../chapters/supporting-claims.llms.md#avoid-false-dichotomies) whose options can both hold, or both fail
  - a [conclusion assumed in a premise](../chapters/supporting-claims.llms.md#avoid-begging-the-question)
  - a [conclusion that does not follow](../chapters/supporting-claims.llms.md#avoid-non-sequiturs)
- [Cite a relevant source](../chapters/citations-evidence.llms.md#what-makes-a-citation-relevant) that is [trustworthy](../chapters/citations-evidence.llms.md#what-makes-a-source-trustworthy).
- [Match the source to the claim](../chapters/citations-evidence.llms.md#match-the-source-to-the-claim): the original study for a specific finding, a review for general background, and newer work where it has replaced an older finding.
- [Say that a preprint is a preprint](../chapters/citations-evidence.llms.md#preprints-and-non-peer-reviewed-sources), check whether a peer-reviewed version exists, and read its methods with extra care.
- [Do not rest a claim on a weak source](../chapters/citations-evidence.llms.md#sources-to-generally-avoid), such as a news article about a study, a blog post, a journal without genuine peer review, or a retracted paper. A blog post is fine as the source for what that blog says.
- [Tell the reader when sources that you trust disagree](../chapters/citations-evidence.llms.md#weigh-conflicting-sources) about your claim or your advice:
  - Look for the other side yourself, because the citations in other papers may leave it out.
  - Check that the sources answer the same question for the same readers. If they do not, say which case each one covers.
  - Give each position its best reason, from a source that holds it.
  - Weigh the reasons, not the number of sources. Independent studies add evidence, but guides that repeat one another do not.
  - Question the source that you agree with as hard as the other.
  - Say which position you follow and why, or say that the question is open and tell the reader how to choose.
  - Give each position the space that its evidence earns. When the evidence clearly favors one, say that first, and give the other a sentence.
  - Leave out a disagreement only when it affects neither your claim nor your advice, or when the evidence clearly favors one position and your readers are unlikely to have met the other.
- [Name the source of each attribution](../chapters/citations-evidence.llms.md#name-the-source): the person, book, paper, or site that makes the claim, never an unnamed group.
- [Look for the common citation errors](../chapters/citations-evidence.llms.md#common-citation-errors-to-avoid):
  - a claim with no citation or evidence
  - a source that only cites another source for the claim
  - a citation that does not support the claim
  - contrary evidence left out
  - work that shaped your ideas left uncited
- [Claim no more than the cited source shows](../chapters/citations-evidence.llms.md#what-makes-a-citation-relevant): weaken the claim, or find a source for the stronger one.
- [Read the passage that reports a finding](../chapters/citations-evidence.llms.md#read-the-results) before you cite a paper for the finding, not only the abstract:
  - The passage is usually in the Results section or in a table or figure. In a paper with no such section, find the passage that supports the finding, such as a theorem with its conditions and its proof.
  - Read the methods and the stated limitations too, and compare your sentence with what you read.
  - For a number, find the sentence, table, or figure that gives it, and read what was counted or measured, in which group, and how uncertain the number is.
  - For a sentence about what the paper studied, the abstract is enough.
  - If you cannot open the full paper, look for a free copy, then ask a library, and then write to the authors. If none of these steps gets you the paper, claim no more than the abstract says, and cite it as `[@key, Abstract]`.
- [Keep the unit that the source counted](../chapters/citations-evidence.llms.md#keep-the-sources-unit) when you restate a number: “half of the papers” is not “half of the p-values”.
- [Open each DOI](../chapters/citations-evidence.llms.md#verify-each-bibliography-entry), and check that the title and the authors match your bibliography entry.
- [Copy an organization’s name from its own page](../chapters/citations-evidence.llms.md#copy-organization-names-from-their-source) into a bibliography entry, instead of expanding its acronym from memory.
- [Cite as you write](../chapters/citations-evidence.llms.md#best-practices), and check before you submit that every citation supports its claim. Balance older work with recent work, and cite more than one research group when you can.
- [Check each summary](../chapters/supporting-claims.llms.md#check-summaries) against the text that it summarizes. Examples are an abstract and a list of key points. A summary claims no more than the text that it summarizes. Reread the summary whenever you correct the text.
- [Cite a source once per passage](../chapters/citations-evidence.llms.md#cite-once-per-passage), [at the claim that it supports](../chapters/citations-evidence.llms.md#cite-once-at-claim). Cite it again only for a different part of the source, with a locator.
- [Find the pages again](../chapters/citations-evidence.llms.md#recheck-split-citations) after you split a cited sentence, and cite each new part to the page that it rests on.
- [Cite a source at the end of the sentence it supports](../chapters/citations-evidence.llms.md#cite-at-sentence-end), not on a separate `Source:` line.
- [Put a citation right after the claim that it supports](../chapters/citations-evidence.llms.md#place-citation-after-claim): at the end of the sentence only when it supports the whole sentence.
- [Write `[@key]` after a claim](../chapters/citations-evidence.llms.md#number-bracketed-citations), and `@key` only when the author is the subject of the sentence.
- [Let an in-text citation print the author names](../chapters/citations-evidence.llms.md#let-citation-name-source), and do not type them beside it. Point to a part of the source with a locator, as in `@key [p. 18]`, not with words such as “a figure in”.
- [Write an alias in bold, with its citation right after it](../chapters/citations-evidence.llms.md#cite-an-alias-directly), and no sentence saying that the source uses the name.
- [Cite the Wikipedia article for each definition, theorem, and named method](../chapters/citations-evidence.llms.md#cite-wikipedia-beside-the-primary-source) beside the primary source, never in its place, whenever an article exists. Never list the article under Further reading.
- [Link liberally](../chapters/citations-evidence.llms.md#link-liberally) to the sources and tools that you mention, and to the page of each person named in the text, on first mention in each page.
- [Link the name of a set of notes, a book, or a website](../chapters/citations-evidence.llms.md#link-named-sites) to its home page, even when the same sentence links to one of its pages, and put a word between the two links.
- When a sentence says that the notes already did something, [link the words that name the work](../chapters/citations-evidence.llms.md#link-claims-about-earlier-work) to the place that did it, and read that place to confirm it. If no place did it, the claim is false, so state the fact or the assumption directly.
- [Link the words that name a theorem, method, or dataset](../chapters/citations-evidence.llms.md#link-the-words) to its source’s page, not a trailing citation. A name that a definition defines takes a citation instead.
- [Cite the software](../chapters/manuscript-submission.llms.md#cite-software) behind each number, table, and figure, and give its version in the Methods. Cite the software itself as well as the paper or book that its authors ask for.
- In a manuscript, [cite each dataset](../chapters/manuscript-submission.llms.md#cite-datasets) beside the claim that rests on it, with a permanent identifier, and with its version or the date you downloaded it. If you used a copy from a package or a website, name the copy and cite the work that first published the data.
- [Link the part of the page you drew on](../chapters/citations-evidence.llms.md#link-the-part), through its heading id, not the top of the page.
- [Name a theorem, figure, or section in another online document](../chapters/citations-evidence.llms.md#name-outside-results). Do not type its number, which can change when the document’s author adds, moves, or removes an item. Give a number only for a fixed version, such as one edition of a book.
- [List related courses at your institution](../chapters/citations-evidence.llms.md#list-related-courses-at-your-institution) in each topic’s Further reading, linked to their catalog pages.
- [Order each list of resources from introductory to advanced](../chapters/citations-evidence.llms.md#order-reference-lists-by-difficulty).
- [Link a phrase that no notes site covers](../chapters/citations-evidence.llms.md#link-out-of-scope-phrases) to the official documentation of a named API, command, or language feature, to Wikipedia for a general concept, or to a new page of your own; never leave it without a link.
- [Date a claim that can change](../chapters/citations-evidence.llms.md#date-volatile-claims), such as what a software package supports.
- [Copy exact wording with caution](../chapters/quoting-and-crediting.llms.md#copy-paste-with-caution), even from your own earlier work.
- [Prefer a paraphrase to a quotation](../chapters/quoting-and-crediting.llms.md#decide-whether-to-copy). Mark another author’s exact words as a quotation, with a citation. Cite your earlier publications instead of repeating their text, and cross-reference a passage that your document already holds.
- [Build a paraphrase from your own sentences](../chapters/quoting-and-crediting.llms.md#paraphrase-in-your-own-structure). Swapping synonyms into a source’s sentence is still copying, even with a citation.
- [Know where each passage came from](../chapters/quoting-and-crediting.llms.md#trace-every-passage): your own reasoning, your own data, a source that you can name, or common knowledge in your field. Cut a passage that you can neither derive nor trace.
- [Compare a draft with its sources](../chapters/quoting-and-crediting.llms.md#compare-with-sources) before you share it. Read each match yourself. Rewrite or quote copied wording. Do not judge the draft by a similarity percentage. Before you upload an unpublished draft to a text-matching service, read the service’s storage policy and ask your coauthors whether they agree.
- [Check bulk-drafted text](../chapters/quoting-and-crediting.llms.md#check-bulk-drafted-text) before the rest of a draft. Examples are a chapter from an AI writing assistant and a set of merged notes. Tell your coauthors about each copied passage that you find.
- [State the use of an AI tool](../chapters/quoting-and-crediting.llms.md#say-when-ai-drafted) that drafted text, code, or a figure. Name the tool (and its maker, when the name does not show it), the parts that it drafted, and the check that a person made, and never list a tool as an author. In a manuscript, follow the journal’s policy, and put the notice in the acknowledgments when the journal has none. In a report or a talk, put it in the acknowledgments too. In a book, a website, or a set of notes, put it at the start of each chapter or page that holds anything a tool drafted or reworded. When no policy applies, also name a tool that reworded your sentences, and leave out one that only corrected spelling, grammar, and punctuation.
- [Quote the original](../chapters/quoting-and-crediting.llms.md#quote-the-original) rather than a source that quotes it. Find and read the primary source before you quote or cite it, and leave the quotation out if you cannot reach it.
- [Mark each cut](../chapters/quoting-and-crediting.llms.md#mark-each-cut) in the middle of a quotation with an ellipsis. At the start or end, mark the cut when readers could take the quoted words for the whole sentence. Do not let a cut mislead readers about what the source says: keep each word or phrase that limits the claim, such as “not” or “only”, and quote or state any limit that the sentences around the quotation give. Follow your journal’s style for the form of the ellipsis and for where to omit it. Check that each piece of the quotation is in the source word for word, apart from changes in square brackets, and that the pieces are in the same order. Read the whole passage in the source. Then read only your quotation and your own sentences around the quotation. If this text could mislead a reader about the passage, restore the words that you cut, state the missing limit, or paraphrase.
- [Put the content first](../chapters/quoting-and-crediting.llms.md#put-the-content-first): name the topic, not its author, in headings and sentences.
- [Cite the publication where a named result first appeared](../chapters/quoting-and-crediting.llms.md#cite-the-original-for-named-results), beside a modern textbook that teaches it. When the first source is unclear, say so and cite a history of the result.

# 3 Words, sentences, and documents

## 3.1 Words

- [Edit out clusters of clichés](../chapters/avoid-cliches.llms.md), both [overused words](../chapters/avoid-cliches.llms.md#overused-vocabulary) and [clichéd sentence shapes](../chapters/avoid-cliches.llms.md#clichéd-sentence-shapes), which make prose seem generic or machine-drafted.
- [Vary the punctuation, the bullets, and the length of paragraphs](../chapters/avoid-cliches.llms.md#formatting-habits): no em-dash as the default connector, no bold label on every bullet, and no emoji in headings.
- [Describe what something does instead of promoting it](../chapters/avoid-cliches.llms.md#tone), and [hedge](../chapters/citations-evidence.llms.md#def-hedge) only when the evidence is mixed, not by habit.
- [Picture both images when two metaphors describe the same subject](../chapters/avoid-cliches.llms.md#mixed-metaphors). If no single object could match both, write the literal claim.
- [Match quantifiers such as “some” to the facts](../chapters/avoid-cliches.llms.md#match-quantifiers-to-the-facts): understating your own role misleads as much as overstating it.
- [Say what something is before what it is not](../chapters/avoid-cliches.llms.md#say-what-it-is-before-what-it-is-not).
- [Replace a denial with the claim that it points toward](../chapters/avoid-cliches.llms.md#state-the-claim-instead-of-denying-its-opposite).
- [Prefer plain words to Latin-derived ones](../chapters/word-choice.llms.md#prefer-old-english-words) where a plain word says the same thing.
- [Avoid vague and metaphorical language](../chapters/word-choice.llms.md#avoid-vague-and-metaphorical-language).
- [Check a sentence again after you make it more precise](../chapters/word-choice.llms.md#recheck-precise-sentences). Each detail that the edit added is a new claim.
- [Follow an abstract statement with an example](../chapters/word-choice.llms.md#follow-an-abstract-statement-with-an-example).
- [Replace the word “thing”](../chapters/word-choice.llms.md#say-which-thing) with the object, quantity, step, or idea that it stands for.
- [Give a technical word one meaning](../chapters/word-choice.llms.md#give-a-technical-word-one-meaning).
- [Minimize unnecessary jargon](../chapters/word-choice.llms.md#minimize-unnecessary-jargon).
- In the [Write the full phrase](../chapters/word-choice.llms.md#write-the-full-phrase) section, name a function with the word “function”, as in “cost function” rather than “the cost”, unless the sentence is about its value at a specific input. The section also allows a generic noun that refers back to [the only object of its kind](../chapters/referring-to-terms.llms.md#say-which-one) in the div or the passage.
- [Leave out words that judge how hard a step is](../chapters/word-choice.llms.md#leave-out-words-that-judge-difficulty-or-add-nothing), and words that you can delete without changing the meaning.
- [Use “fewer” for items that you count](../chapters/word-choice.llms.md#fewer-and-less), and “less” for an amount that you measure: “fewer chicks”, but “less feed” and “less than 5 years”.
- [Choose each preposition for the relationship that it states](../chapters/word-choice.llms.md#choose-each-preposition-on-purpose). When you cannot name the relationship in one phrase, write a verb that names it.
- [Name a group](../chapters/word-choice.llms.md#name-a-group) instead of saying what it is not: “nondeclarative sentences”, not “sentences that are not”.
- [Replace a pronoun with its noun](../chapters/word-choice.llms.md#name-the-referent-when-a-closer-noun-could-take-the-pronoun) when a closer noun could take the pronoun.
- [Refer to a result, a figure, or a section by its label](../chapters/word-choice.llms.md#refer-to-a-place-in-the-document-by-its-label), not by its position on the page.
- [Put each value beside its name](../chapters/word-choice.llms.md#avoid-respectively) instead of matching two lists with “respectively”.
- [Give a date or a version](../chapters/word-choice.llms.md#give-a-date-or-a-version-instead-of-a-time-relative-word) for a state that will change, instead of a word whose meaning depends on when it is read, such as “now” or “new”.
- [Keep “this” and “also” out of consecutive sentences](../chapters/word-choice.llms.md#keep-this-and-also-out-of-consecutive-sentences).
- [Write about people in a formal register](../chapters/word-choice.llms.md#write-about-people-in-a-formal-register): no “whatever your background”, and no list of the reader’s traits that the text after it never uses.

## 3.2 Writing for every reader

- [Use literal language](../chapters/inclusive-writing.llms.md#use-literal-language). In place of “rule of thumb”, write “guideline”, “convention”, or “approximation”, or say what the method does.
- [Use common words, and define technical ones](../chapters/inclusive-writing.llms.md#use-common-words-and-define-technical-ones).
- [Say when a common word has a technical meaning](../chapters/inclusive-writing.llms.md#say-when-a-common-word-has-a-technical-meaning), such as “significant” or “bias”.
- [Spell out abbreviations](../chapters/inclusive-writing.llms.md#spell-out-abbreviations), and [do not clip a term](../chapters/inclusive-writing.llms.md#do-not-clip-a-term), such as “cost” for “cost function”. The rule allows a generic noun, such as “the estimate”, that refers back to [the only object of its kind](../chapters/referring-to-terms.llms.md#say-which-one) in the div or the passage.
- [Write positive statements](../chapters/inclusive-writing.llms.md#write-positive-statements), and [avoid double negatives](../chapters/conciseness.llms.md#avoid-double-negatives).
- [State a two-way outcome as two cases](../chapters/conciseness.llms.md#two-way-outcomes): “is ‘high’ if …, and ‘low’ otherwise”, not “is ‘high’ or ‘low’ by whether …”.
- [Rewrite noun strings and hidden verbs](../chapters/inclusive-writing.llms.md#rewrite-noun-strings-and-hidden-verbs), including “the standardization of X” → “standardizing X”.
- [Put one idea in each sentence](../chapters/inclusive-writing.llms.md#put-one-idea-in-each-sentence).
- [State every step and every point](../chapters/inclusive-writing.llms.md#state-every-step-and-every-point).
- [Say what numbers and symbols mean](../chapters/inclusive-writing.llms.md#say-what-numbers-and-symbols-mean).
- [Use examples that every reader knows](../chapters/inclusive-writing.llms.md#use-examples-that-every-reader-knows).
- [Keep a predictable structure](../chapters/inclusive-writing.llms.md#keep-a-predictable-structure).
- [Aim for at most 150 words in a paragraph](../chapters/inclusive-writing.llms.md#keep-paragraphs-short), and split a paragraph of more than 250 words.
- [Present ideas in more than one form](../chapters/inclusive-writing.llms.md#present-ideas-in-more-than-one-form).
- [Test your writing with a reader](../chapters/inclusive-writing.llms.md#test-your-writing-with-a-reader).

## 3.3 Sentences

- [Keep relative pronouns](../chapters/grammar.llms.md#relative-pronouns) such as “that” and “which”, [even where the grammar lets you drop them](../chapters/grammar.llms.md#do-not-omit-relative-pronouns).
- [Use “that” for a clause that limits its noun, and “which” for one that adds to it](../chapters/grammar.llms.md#restrictive-vs.-non-restrictive-clauses-that-vs.-which). Set off the “which” clause with commas.
- [Put a relative pronoun right after the noun that it refers to](../chapters/grammar.llms.md#attach-a-relative-pronoun-to-the-nearest-noun), or repeat the noun at the start of a new sentence.
- [Follow “this” or “that” with the noun that it refers to](../chapters/grammar.llms.md#demonstrative-pronouns).
- [Follow a quantifier such as “both” or “each” with its noun](../chapters/grammar.llms.md#quantifiers-used-as-pronouns).
- [Avoid garden-path sentences](../chapters/grammar.llms.md#avoid-garden-path-sentences).
- [Avoid scope ambiguity](../chapters/grammar.llms.md#avoid-scope-ambiguity): when stacked modifiers can be grouped two ways, rewrite with a preposition or a relative clause, or join the words of a [compound modifier](../chapters/grammar.llms.md#hyphenate-a-compound-modifier-before-its-noun) with a hyphen.
- [Put “only” right before what it limits](../chapters/grammar.llms.md#put-only-next-to-what-it-limits): “sets only some coefficients to zero”, not “only sets some coefficients to zero”.
- [Make the subject of a sentence the one that does the action of its opening “-ing” phrase](../chapters/grammar.llms.md#attach-an-opening-phrase-to-the-subject), so the phrase does not dangle.
- [Name the object of a relational noun](../chapters/grammar.llms.md#relational-nouns).
- [State what a necessity word is for](../chapters/grammar.llms.md#state-what-a-necessity-word-is-for): next to a word such as “must” or “should”, name the purpose or the condition that makes the action necessary.
- [Do not join two independent clauses with only a comma](../chapters/grammar.llms.md#join-two-independent-clauses-with-more-than-a-comma), and do not write a dependent clause as a sentence of its own.
- [Write the verb in every clause](../chapters/grammar.llms.md#give-every-clause-its-own-verb): “R stores it as a list, and Python stores it as a dictionary”, not “and Python as a dictionary”.
- [Make each verb agree with its own subject](../chapters/grammar.llms.md#match-each-verb-to-its-subject), not with a noun that stands between them.
- [Write “the data are”](../chapters/grammar.llms.md#treat-data-as-plural), not “the data is”.
- [Open a sentence with a phrase that renames its subject](../chapters/grammar.llms.md#appositive-fronting) only when the phrase is short, is familiar to the reader, and describes the subject that follows it. Write “X is Y” when the description is the point of the sentence.
- [Put a comma before the “and” or “or” that closes a list](../chapters/grammar.llms.md#put-a-comma-before-the-last-item-of-a-list) of three or more items.
- [Join the words of a compound modifier with a hyphen](../chapters/grammar.llms.md#hyphenate-a-compound-modifier-before-its-noun) when it comes right before its noun: “a small-sample correction”, “a 12-week trial”, “first- and second-order derivatives”. Keep the unit singular, and use a space before an abbreviated unit, as in “a 5 mg dose”. Unless the reader could misread the phrase, leave the hyphen out after the noun, after an adverb that ends in “-ly”, after an adverb of degree such as “very”, and in a familiar name that is usually written without a hyphen, such as “machine learning model”. When both spellings of a name are common, use the hyphen, as in “least-squares line”. Usually leave the hyphen out when the words are themselves a noun, as in “by least squares”. Follow the dictionary for a word that it lists with a hyphen, such as “cross-sectional”. When the modifier has more than two words and is not an established name, or when the reader could still take the phrase in two ways, move words after the noun.
- [Lead with the subject](../chapters/conciseness.llms.md#lead-with-the-subject).
- [Let the subject of a sentence be the person or object that acts](../chapters/conciseness.llms.md#make-the-actor-the-subject-not-a-clause), not a whole clause: “This review does not check whether …”, not “Whether … is not settled by this review”.
- [Use the active voice](../chapters/conciseness.llms.md#write-in-the-active-voice) unless the actor is unknown, does not matter, or would be a vague “someone”. The passive is also fine when the paragraph is about the receiver of the action and the sentence is easier to follow with that receiver as its subject.
- [Mention yourself only where a sentence needs an actor](../chapters/conciseness.llms.md#keep-the-writer-out-of-the-way), such as for a request or a decision that you made.
- [Do not interrupt a clause with an aside](../chapters/conciseness.llms.md#do-not-interrupt-a-clause-with-an-aside). Such an aside can be a phrase that renames the subject and stands between the subject and its verb. Give the aside a sentence of its own, or move it after the clause that it explains. A short pointer to a source, such as “(Figure 2)”, can stay where it is.
- [Give items with the same role the same grammatical form](../chapters/conciseness.llms.md#express-coordinate-ideas-in-parallel-form): “fast, accurate, and validated”, not “fast, accurate, and has been validated”.
- [Start a sentence from what the reader already knows](../chapters/conciseness.llms.md#start-a-sentence-from-what-the-reader-already-knows), and end it with the new information. [Put the claim to remember last](../chapters/conciseness.llms.md#put-the-emphatic-words-at-the-end), after any qualification.
- [Connect each sentence to the one before it](../chapters/conciseness.llms.md#connect-each-sentence-to-the-one-before): a sentence that shares nothing with the text before it is a [non sequitur](../chapters/supporting-claims.llms.md#avoid-non-sequiturs), so link it or move it.
- [Make every word tell](../chapters/conciseness.llms.md#make-every-word-tell): cut words that carry no meaning, but keep detail that does.
- [Stop when the reader has what they need](../chapters/conciseness.llms.md#do-not-overexplain): cut a qualifier, a restatement, or a reason that the words before it imply.
- When you print a URL in the text, [do not repeat what the URL already shows](../chapters/conciseness.llms.md#let-a-self-describing-link-stand-alone), such as the name of the page or of its host. Keep a label beside a DOI or a shortened link.
- [Limit complex sentence structures](../chapters/conciseness.llms.md#limit-complex-sentence-structures).
- [Do not rule out readings that no reader would make](../chapters/conciseness.llms.md#do-not-rule-out-readings-no-reader-would-make): when you keep a contrast, say who holds the other reading and cite a source.
- [Write about the subject rather than the text](../chapters/conciseness.llms.md#write-about-the-subject-not-about-the-text), and give quoted or listed material without first describing it.
- [Say something in every block](../chapters/conciseness.llms.md#say-something-in-every-block): a remark, callout, or section that only points elsewhere, such as “(see Figure 1)”, has no content. State what the target shows, or delete the block and link the target from the phrase that names it.
- [Put a list of three or more phrases in bullet points](../chapters/conciseness.llms.md#put-lists-in-bullet-points): put a step that must come first above the list, not below it.
- [Write to communicate, not to impress](../chapters/conciseness.llms.md#write-to-communicate-not-to-impress): use the plainest form that still carries the full meaning.

## 3.4 Organizing a document

- [Use descriptive subsection headings](../chapters/organizing-a-document.llms.md#subsection-headings): [write a verb phrase or a statement of the result](../chapters/organizing-a-document.llms.md#write-a-descriptive-heading). Never write a question or a bare prepositional phrase, in a heading or in a div title.
- [Leave the word “example” out of an example’s title](../chapters/organizing-a-document.llms.md#no-type-prefix-in-example-titles): the page already prints it before the title.
- [Keep hyperlinks out of div titles](../chapters/organizing-a-document.llms.md#no-links-in-div-titles): link the title’s words where the body uses them.
- [Give each heading one topic](../chapters/organizing-a-document.llms.md#and-in-headings): an “and” in a heading or div title that joins unlike parts means two topics, so split the section or name the concept that covers both. Keep an “and” that joins one unit, such as “Claims and evidence”.
- [Give each page one topic](../chapters/organizing-a-document.llms.md#one-topic-per-page): split a page whose title joins two unrelated nouns, names no subject, or holds sections that do not build on each other. Split it even when it is not too long, but keep a definition together with its examples and exercises. When two pages cover the same topic, keep it on one of them and link to it from the other.
- [Split a page before it grows too long](../chapters/organizing-a-document.llms.md#split-a-page-before-it-grows-too-long): split a page that takes 5 seconds or more to load and render its math, that is so tall that its scroll bar shrinks to its smallest length, or that holds many more headings, boxes, equations, figures, tables, and code blocks than most of the site’s other pages. When only the last sign holds, a page whose sections do not divide into smaller topics can stay whole. Redirect moved ids instead of leaving stub sections that only say where content went.
- [Put each topic on the page where a reader who needs it would look first](../chapters/organizing-a-document.llms.md#group-by-topic). To check, list every section under its page, and name the page where a reader would look for each one. Move content that applies to more than its page’s title names to a page whose title names its full scope. When two pages with different topics each hold a part of one topic, put both parts on the page whose title names it, or on a new page when neither title does, and link to that page from each page that lost a part. When a section’s topic is outside the subject that its page’s title names, move the section to the page on its topic, or give it a page of its own. Reading order comes first: content that several pages use stays on the earliest page that needs it. After a move, check that the old links still lead to the content and that the move added no forward reference.
- [Name each group of pages in a menu for the one topic that its pages share](../chapters/organizing-a-document.llms.md#page-groups): move a page that the name does not cover to the group that covers it, or, when no group covers it, to a new group with the other pages on its topic, or to a direct link when it has none, split a group whose name joins topics from different subjects, and replace a name such as “Other”.
- [Put a word on the button that opens a site’s list of pages](../chapters/organizing-a-document.llms.md#name-the-menu-button): use a word that names the list, such as “Chapters”, because a phone often hides the list behind an icon.
- [Let a site’s search cover only its web pages](../chapters/organizing-a-document.llms.md#search-one-format): leave out the slide deck, handout, and other copies of each web page, and link them from that page. Keep a slide deck that has no web page in the search.
- [Keep heading levels in order](../chapters/organizing-a-document.llms.md#heading-levels): skip no level, and give each level at least two headings.
- [Link a one-page module directly in the navigation](../chapters/organizing-a-document.llms.md#navigation-groups): a sidebar section or navbar menu with one entry becomes a direct link to that page.
- [Keep a road map in step with the document](../chapters/organizing-a-document.llms.md#keep-a-road-map-in-step-with-the-document): a paragraph that lists the order of sections must match it.
- [List the pages of a website’s menu in the order in which they build on each other](../chapters/organizing-a-document.llms.md#menu-order): put each page after the pages whose content it uses, and order the groups of pages in the same way. When some pages use content from others, do not use alphabetical order or the order in which you wrote the pages. Choose either order for two pages that do not use each other’s content. When two pages use each other’s content, choose the order that leaves the fewest uses of later content. For each use that remains, move the content to the page that comes first, or move the passage that uses the content to the page that comes second. When neither move works, keep a link that says where the content is. A page that only leads readers to the other pages can come first. When you move a page in the menu, look for a link that now leads to a later page, a paragraph that describes the old order, and a second menu that still has the old order.
- [Avoid forward references](../chapters/organizing-a-document.llms.md#avoid-forward-references): move the content ahead of the sentence that uses it.
- [Lead with what is true](../chapters/organizing-a-document.llms.md#lead-with-what-is-true): do not state a claim and then retract it.
- [State a rule in its general form](../chapters/organizing-a-document.llms.md#rule-before-case), then its scope, and then the case that prompted it. A lesson starts from a problem instead.
- Keep the narrative intact when you insert or remove content (see the [Keep the narrative intact when you insert or remove content](../chapters/organizing-a-document.llms.md#keep-the-narrative-intact-when-you-insert-or-remove-content) section): reread the text around the edit, and review the unchanged text around a diff, and open an example whose definition or result moved away with a linked statement of it. Reread the sentence after a reworded passage too, because an opening such as “For example” can stop following from it.
- Make each paragraph follow from the one before (see the [Make each paragraph follow from the one before](../chapters/organizing-a-document.llms.md#make-each-paragraph-follow-from-the-one-before) section): open each paragraph from an idea that the reader already has, and move from there to the new idea. Each paragraph answers a question that the text before it raised. Each exercise or example comes after every table, figure, term, and dataset that it needs. An exercise that leads into a definition or theorem, as the [rule to ask before defining](../chapters/exercises.llms.md#ask-before-defining) requires, uses the idea without the term or theorem that the following div states. Write “the question” or “the examples” only after the text states the question or the examples. Across pages, put content on the earliest page, in reading order, that needs it. Before moving content, count the earlier links and plain mentions that the move would turn into forward references. State that count, with the reason for the move, in the comment or issue that proposes the move and in the pull request description. Read the page top to bottom as a student meeting it for the first time.
- [Give each paragraph one topic, and state it in the first sentence](../chapters/organizing-a-document.llms.md#begin-a-paragraph-with-its-topic-sentence). Start that sentence from an idea that the reader already has. To check a draft, read only the first sentence of each paragraph.
- [Compare the document’s statements with each other](../chapters/organizing-a-document.llms.md#check-for-contradictions): numbers with each other, general statements with the numbers that they cover, confident statements with the stated limitations, and each new passage with the old text on the same subject.
- [Put each link to a video or other media right after the text that it supports](../chapters/organizing-a-document.llms.md#links-to-videos-and-other-media), not in a list at the end of the document. When the media support several sections, but not the topic of the whole document, put the link after the first of them. When the media cover the topic of the whole document, put the link in Further reading. When the text is a question with its answer, put the link after the answer. When you break up an old list of links, move a link that has no place in the document to an outtakes file instead of deleting it. Link public sites, even a course site that posts the solutions to its own exercises. Do not link private repositories.

# 4 Papers and presentations

## 4.1 Structure of a paper

- [Follow the standard structure](../chapters/paper-organization.llms.md#standard-paper-structure) of a research paper, with [its sections in the usual order](../chapters/paper-organization.llms.md#put-the-sections-in-the-usual-order): Introduction, Methods, Results, and Discussion.
- [Choose one contribution for the paper](../chapters/paper-organization.llms.md#one-contribution), and state it in the title. Outline the paper with one sentence for each paragraph before you draft it.
- [Answer the question on the first page](../chapters/paper-organization.llms.md#analysis-reports) of a data analysis report, with the uncertainty and with what the data cannot settle. Give each question its own section, and put code, diagnostic plots, and full tables in an appendix. List there each analysis that you tried and dropped, and say in the main text how many there were.
- [Organize the Results section](../chapters/paper-organization.llms.md#organizing-the-results-section) to fit the design of the study.
- When you analyzed several outcomes separately, [finish each outcome before the next one](../chapters/paper-organization.llms.md#how-to-organize-by-outcome): its descriptive statistics, main analysis, sensitivity analyses, and any subgroup analyses. [Do not group the results by type of analysis](../chapters/paper-organization.llms.md#what-to-avoid). If the same descriptive statistics apply to all the outcomes, give them once, at the start.

## 4.2 Results of a study

### 4.2.1 Figures and tables

- [Show a result in a figure when you can draw it](../chapters/figures-and-tables.llms.md#sec-show-in-a-figure), and say in the text what to look at. Use a table when readers need exact values.
- [Place each figure and table near the text that describes it](../chapters/figures-and-tables.llms.md#figures-and-tables) in a reading copy, such as a website, a preprint, or a draft for coauthors. Number figures and tables in order, refer to each one before it appears, and give each one a caption that lets a reader understand it without the main text.
- [Make each figure clear without the text](../chapters/figures-and-tables.llms.md#sec-scientific-figures):
  - Open the caption with what the figure shows, and do not rely on another figure’s caption.
  - Label each axis in plain words, and put its ticks in the original units.
  - Give the figure alt text, and put its key to colors, shapes, and line types at the bottom, unless you have a reason to put the key elsewhere.
  - On a website or in slides, draw a graph as an interactive figure where you can, and draw a static version for the other formats.
- [Plot a quantity that depends on another variable against that variable](../chapters/figures-and-tables.llms.md#plot-against-the-input), such as a conditional mean against its input, or against the input that the text discusses when a model has many.
- [Key every style a figure uses](../chapters/figures-and-tables.llms.md#key-every-encoding), diagrams included: say on the figure or in its caption what each line type, color, and weight means.
- [Draw a layer of a figure only when the figure’s message needs it](../chapters/figures-and-tables.llms.md#sec-needed-layers):
  - State the figure’s message in one sentence. Then ask of each layer, such as dots, a line, or a band, what it shows that the reader would miss without it. The axes, their labels, and the key are not layers in this sense, because the reader needs them to read every layer.
  - Leave out a layer that repeats another one.
  - Leave out a layer that is about something other than the message, such as one that needs several caption sentences that are not about the message. If the reader needs that other subject, give it a figure of its own.
  - Explaining a layer in the key or the caption does not show that the figure needs it.
  - Keep [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) under the line of a [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model), a [confidence band](https://en.wikipedia.org/wiki/Confidence_and_prediction_bands) that shows how precise the line is, and a second cue, such as a line type or a direct label, that repeats a color. Keep simulated values beside exact ones when the message is how close they are.
- [Match the lengths, areas, and positions in a figure to the numbers](../chapters/figures-and-tables.llms.md#sec-misleading-scales): include zero on the axis of every ratio variable, plot a small difference itself, give compared panels the same limits, scale a circle’s area, not its radius, by the value, and use bars or dots, not a pie chart, to compare parts.
- [Pick the kind of color map by the kind of data](../chapters/figures-and-tables.llms.md#sec-color-maps): sequential for low to high, diverging around a midpoint, and qualitative for unordered categories. Avoid the classic rainbow map for values that run from low to high.
- [Label variables in plain words](../chapters/figures-and-tables.llms.md#label-variables-in-plain-words) in figures and tables.
- [Show each variable’s role in a figure of a model](../chapters/figures-and-tables.llms.md#sec-variable-roles): say in the axis titles which variable is the input and which is the output, draw a [classifier](https://morrison-lab.github.io/sds/classification.html#def-classification-rule)’s decision boundary in its own style, and label what the classifier predicts on each side.
- [Attach a numbered caption to every figure and table](../chapters/figures-and-tables.llms.md#captions-are-captions-not-headings) with your writing tool’s caption feature, never as a heading.
- [Describe what the reader sees](../chapters/figures-and-tables.llms.md#sec-describe-what-is-visible) in a caption’s first sentence, not only a property of the model or the method:
  - In a graph, describe the points, lines, bars, or panels. In a diagram, describe the boxes and arrows. In a table, describe the rows and columns.
  - To test the sentence, point at the place that shows the sentence’s main claim. Rewrite a main claim that has no such place, or move it to a later sentence or to the text.
  - Describe the same feature of every panel, in the same grammatical form and in the order of the panels. If the panels have subcaptions, put the descriptions in the subcaptions, and open the main caption with the comparison that the panels show together. If one caption covers all the panels, name each panel by its tag.
- [Make each subfigure in a parent figure div one plot](../chapters/figures-and-tables.llms.md#sec-combine-panels), since a chunk with a `fig-subcap` list inside a parent div fails the PDF build.
- [Give a figure no subfigures or at least two](../chapters/figures-and-tables.llms.md#sec-no-lone-subfigure), and give a table no subtables or at least two. Count the subfigures or subtables in each tab of a language tabset. When a figure or table div wraps the tabset, give the chunks in its tabs labels without `fig-` or `tbl-`.
- When each panel has R and Python versions, [put a language tabset inside each subfigure](../chapters/figures-and-tables.llms.md#subfigures-with-language-tabsets), not the subfigures inside one tabset.
- [Put tables with the same rows into one table](../chapters/figures-and-tables.llms.md#subtables), with a header over each group of columns. Use subtables for tables that a reader compares side by side but whose rows differ.
- Lay out separate panels as Quarto subfigures by default. When `ggplot2` panels share an axis or a legend, [combine them with `patchwork`](../chapters/figures-and-tables.llms.md#combine-several-figures-with-patchwork) and label each panel.
- [Pair a contour or level-set plot with a 3D plot of its function](../chapters/figures-and-tables.llms.md#sec-3d-graphs), and in the 3D plot draw the plane at the level, so the reader sees the level set as a slice of the surface.
- [Give a summary table one column per group](../chapters/figures-and-tables.llms.md#summary-table-by-group), and one for all the groups together, when the text compares the groups. Show the number of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s in each column’s heading, and give the table its own label and caption.
- [Line up the numbers in a table for comparison](../chapters/figures-and-tables.llms.md#comparable-numbers): align them to the right, with the same number of decimal places down a column, and separate thousands with a comma. Order the rows by the numbers, unless the rows have an order of their own, their differences could be due to chance, or the rows are groups by race, ethnicity, sex, or gender, and keep one order in every table that lists the same groups.

### 4.2.2 Reporting statistics

- [Write each estimate in one consistent format](../chapters/reporting-statistics.llms.md#format-each-number), such as “0.82 (95% CI, 0.71 to 0.95)”, and describe it as an estimate. Report an exact [*P* value](https://morrison-lab.github.io/sds/inference.html#def-p-value), but write “*P* \< .001” for any value below .001 (a genome-wide association study is an exception), give no more decimal places than the data support, and generate every number with code.
- [Give each measurement its unit](../chapters/reporting-statistics.llms.md#quantities-with-units), with a space before the unit. Put no space before “%” or the marks for an angle. Give a mean, an SD, and a [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) their units too. Use a standard symbol or a full name, and never a mix of the two, except in a [rate](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) over time such as “5 mg/kg per day”. Use the name, or define the symbol, for readers who may not know it. Keep the capital letters of a symbol, and use a symbol only after a number or in a label, where the unit goes in parentheses. Divide only once in a unit. Repeat the unit in a product, as in “51 mm × 25 mm”, but let the numbers in a list or a range share one unit. Describe the quantity in words, not inside the unit. Keep the zero in “0.25 s”, but not in a *P* value.
- [Change the unit before you write a power of ten](../chapters/reporting-statistics.llms.md#powers-of-ten), unless your field expects one. Aim for a number between 0.1 and 1,000 in a unit that your readers know, or count in thousands or millions, and give all the values that you compare in one unit. For an international audience, avoid “billion” and larger number words. When you need a power of ten, write “$3.2 \times 10^{-5}$”, not “3.2e-05”, use the same power for the numbers that the reader compares, and keep it out of table headings and axis titles. Show which zeros at the end of a large number were measured.
- [Convert a value to another unit](../chapters/reporting-statistics.llms.md#convert-units) before you round it, and keep the fewest digits whose rounding error is no larger than that of the original value. Use your readers’ units, and add a second unit only if some readers need it. Use the factor alone to convert a difference, an SD, or the width of a [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval): a rise of 1.5 °C is a rise of 2.7 °F. Square the factor for a [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance), and convert a slope with the factors for both of its units.
- When you summarize data with a mean, [describe how much the data vary with the SD, not the standard error](../chapters/reporting-statistics.llms.md#sd-not-se), and write “mean (SD)”, not “mean ± SD”.
- [Say which analyses were planned and which are exploratory](../chapters/reporting-statistics.llms.md#planned-or-exploratory), how outliers were treated, whether each test was one-sided or two-sided, and, when you can state it, the smallest effect that would matter in practice.
- [Name the group that each percentage is a percentage of](../chapters/reporting-statistics.llms.md#percentage-of-what). If you counted the group’s members yourself, also give the count behind the percentage and the size of the group. When several percentages in a row describe parts of the same group, name the group once, before the first of them, and name the new group as soon as the group changes. In a table, name the group in the caption or in a heading. Choose the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) that answers your question:
  - To say how common an outcome is in each group, divide by the size of each group.
  - To say who the people with the outcome are, divide by the number of people with the outcome.
  - To give a change or a difference, divide it by the value that you compare with, and say what that value is.

  When some values are missing, say whether the denominator includes them.
- [Give the number](../chapters/reporting-statistics.llms.md#probability-words) beside a word such as “likely”, and say what the number counts. If you are unsure of the number, give a range.
- [Protect each typed word that depends on a computed number](../chapters/reporting-statistics.llms.md#words-around-numbers), such as “fell” or “most”. For a word that the document argues from, add a check that stops the build if the word is false. In a routine report, let code choose the word. If you replace a number by hand, reread the whole sentence.
- [Reverse the signs of a confidence interval’s ends, and swap the ends](../chapters/reporting-statistics.llms.md#reverse-the-interval), when you report a negative estimate as a reduction.
- [Report each estimate with its interval, and its *P* value if you computed one](../chapters/reporting-statistics.llms.md#significance), and do not sort findings into significant and nonsignificant.
- [Give the rate or risk in each group](../chapters/reporting-statistics.llms.md#absolute-and-relative) beside a ratio, and [say whether a change is in percentage points or in percent](../chapters/reporting-statistics.llms.md#percentage-points).
- [Describe a confidence interval by its method](../chapters/reporting-statistics.llms.md#interval-misreadings), not as the probability that it holds the true value or as a list of the only possible values. Judge how much uncertainty an estimate has by the interval’s width, not by whether it includes the null value. Compare two groups with an interval for their difference, not by whether their intervals overlap.
- [Report the model, the priors, the computation, the posterior, any decision rule, and the sensitivity to the priors](../chapters/reporting-statistics.llms.md#bayesian-analysis) of a Bayesian analysis, and share the code and the data. Call its interval a credible interval.
- [Report the aims, the data-generating processes, the estimands, the methods, and the performance measures](../chapters/reporting-statistics.llms.md#simulation-study) of a [simulation study](https://morrison-lab.github.io/sds/simulation-studies.html#def-simulation-study). Say why you chose each [parameter](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population-parameter) value, sample size, and method, and which value of each performance measure would be ideal. Give the number of [replications](https://morrison-lab.github.io/sds/simulation-studies.html#def-replication) and the reason for it. Give a [Monte Carlo standard error](https://morrison-lab.github.io/sds/simulation-studies.html#def-monte-carlo-standard-error) for each performance estimate, or the largest one in the caption if they would crowd a table. For each method and each process, say how many replications gave no usable answer, and what you did with those replications. Share the code and the [seed](https://morrison-lab.github.io/sds/simulation-studies.html#def-seed), and name the software and its version. Limit each conclusion to the processes that you simulated, and report the ones where the method that you recommend did worse as well as the ones where it did better.

### 4.2.3 Study participants

- [Say in the Methods why you report each characteristic](../chapters/study-participants.llms.md#why-each-characteristic) of the participants, such as race, ethnicity, sex, or gender. If you did not record race or ethnicity, say so and give the reason.
- [Write “sex” or “gender” to match what the study recorded](../chapters/study-participants.llms.md#sex-and-gender). Quote the question and its answer choices, and count every answer, missing ones included. Name the groups to match: “female” and “male” for sex, “man”, “nonbinary”, and “woman” for gender. If the question mixed the two, say that you cannot tell which one a person answered about. If the study includes only one sex or gender, say so in the title and the abstract, and give the reason. Give each group’s results, or explain your strong reason for leaving them out. If the study did not plan the comparison, put them in the supplement and do not present a difference as a finding. Leave out results that could identify someone, and say that you did.
- [Say how each person’s category was decided](../chapters/study-participants.llms.md#who-assigned): who chose it, what the choices were, where the choices came from, and which groups you combined. If you do not know one of these facts, say so. In a new study, ask the participants, or someone who knows a participant who cannot answer. Do not report a category that you worked out from a name, a photograph, or a voice as the person’s own.
- [Name every group](../chapters/study-participants.llms.md#name-every-group):
  - say who is in “other”, and keep “unknown” separate from it;
  - compare named groups, not “White” with “non-White”, unless you give a reason and list the groups that you combined;
  - count people who chose several categories;
  - list the groups in alphabetical order, with “other” and “unknown” last, unless the categories have an order of their own;
  - if you hide or combine a small count that could identify someone, say so.
- [Use words that describe people](../chapters/study-participants.llms.md#words-for-people):
  - “Black patients”, not “Blacks”;
  - “race and ethnicity”, not “race/ethnicity”;
  - “White”, not “Caucasian”;
  - the groups’ names, not “minorities”.

  If a source uses a word that you would not, quote it once and say which word replaces it.
- [When guides disagree about a term, state your choice](../chapters/study-participants.llms.md#disputed-terms) in the Methods. Keep the name of a recorded category, unless the guides agree to avoid it, as with “Caucasian”. For everything else, follow the journal, then the participants’ own word, then one published guide.
- [Explain differences between groups without assuming a biological cause](../chapters/study-participants.llms.md#explain-group-differences). Name the causes that the data do not record, do not use race or ethnicity in place of income or ancestry, and say why you chose the [reference group](https://morrison-lab.github.io/sds/categorical-tests.html#def-reference-group). For sex and gender, say whether the data can separate biological causes from social ones.

## 4.3 Literature reviews

- [Choose the kind of review that your question needs](../chapters/literature-reviews.llms.md#kind-of-review): a systematic review for one specific question that someone will act on, or a narrative review for a wide topic. First look for a review that already answers the question. Follow the checklist for your kind of review.
- [Say how you looked for studies](../chapters/literature-reviews.llms.md#report-the-search): where, with which words, when, what you kept, and how many you found. Report all of it in a systematic review, and a short paragraph in a narrative one. In the background of a paper, give an account only when a claim depends on the search. Search again before you submit, and when you revise.
- [Enter every study in one table](../chapters/literature-reviews.llms.md#study-table) before you write about any of them. Fill the same columns for each, from the study itself, and include your own studies.
- [Organize the review by question, not by study](../chapters/literature-reviews.llms.md#organize-by-question). Begin each paragraph with the answer, and cite the studies as evidence for it. Use the order of the dates only when the history is the question, and give one study its own paragraph only when it decides the answer.
- [Compare the studies’ estimates, not their significance](../chapters/literature-reviews.llms.md#compare-estimates). Do not count significant studies against nonsignificant ones. You can say how many estimates point in each direction. Give the lowest and the highest estimate, and a combined estimate when one number is meaningful. Call a reason for the differences between studies a possible one.
- [Say what the studies leave unanswered](../chapters/literature-reviews.llms.md#state-the-gap), and why the answer matters. Say whether nobody asked, the studies covered other people or places, the estimate has too much uncertainty, or the studies disagree. Write “we found no study” with where and when you searched, not “no study exists”.

## 4.4 Manuscript for a journal

- [Put each sensitivity analysis right after the main analysis that it checks](../chapters/manuscript-submission.llms.md#put-the-results-in-order). When you analyzed several outcomes separately, put each outcome’s sensitivity analyses before the results for the next outcome. Give the main finding of each sensitivity analysis, and say whether that finding changes the paper’s answer. Put the full output of each sensitivity analysis in the supplement.
- Follow the [journal’s conventions for a manuscript](../chapters/manuscript-submission.llms.md), and check the [submission checklist](../chapters/manuscript-submission.llms.md#submission-checklist) before you submit.
- [Assemble the manuscript in the usual order](../chapters/manuscript-submission.llms.md#document-order): title page, abstract, main text, back matter, references, tables, figures, and supplement.
- [Say in the title what was studied](../chapters/manuscript-submission.llms.md#title-page): the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population), the exposure, the outcome, and the design where it fits. Leave out abbreviations, questions, and puns. List as authors only the people who meet all four [ICMJE criteria](https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html) for authorship.
- [Structure the abstract with the journal’s headings](../chapters/manuscript-submission.llms.md#structured-abstract). Give the sample size and the main estimates with their [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval)s, and report the primary outcome first.
- [Keep the Introduction to about three short paragraphs](../chapters/manuscript-submission.llms.md#introduction): what is known, what is missing, and the aim. Preview the results only if recent articles in the journal do.
- [Give enough detail in the Methods for another analyst to reproduce the analysis](../chapters/manuscript-submission.llms.md#methods), including the [estimand](https://morrison-lab.github.io/sds/estimation.html#def-estimand), the model’s assumptions, and the software versions.
- [Report the results in the order that the Methods introduced them](../chapters/manuscript-submission.llms.md#put-the-results-in-order). Start with the analytic sample. Cite each table and each figure in the text. Save interpretation for the Discussion.
- [Open the Discussion with the principal findings](../chapters/manuscript-submission.llms.md#order-of-the-discussion), without repeating the numbers. Then compare the findings with earlier work, interpret them, and state the limitations. End with what the findings mean for practice, policy, or research.
- [Write the Conclusions in two to four sentences](../chapters/manuscript-submission.llms.md#conclusions) that the data support, with no new results.
- [Follow the reporting guideline for the study’s design](../chapters/manuscript-submission.llms.md#reporting-guidelines) while you write, such as STROBE for an observational study.
- [Make each table self-contained](../chapters/manuscript-submission.llms.md#tables): the caption above it, units in the column headers, horizontal rules only unless the journal allows others, and notes that define every abbreviation.
- [Put each figure’s legend, the text that explains it, below the figure](../chapters/manuscript-submission.llms.md#figures), and explain there the panels, symbols, error bars, and abbreviations. Size the figure for the page, so that all its text is about 8 points or larger.
- [Hold the supplement to the standard of the main text](../chapters/manuscript-submission.llms.md#supplement). Number its items, and cite each one from the main text, in order.
- [Define each abbreviation at its first use](../chapters/manuscript-submission.llms.md#abbreviations) in the abstract and again in the main text, and in each table footnote and figure legend. Abbreviate only a [term](../chapters/defining-terms.llms.md#def-term) that appears several times, and check the journal’s list of abbreviations that need no definition.
- [Generate the reference list from a `.bib` file](../chapters/manuscript-submission.llms.md#reference-list). Check that each reference exists, supports its sentence, and has not been retracted.
- [Write what you did and found in the past tense](../chapters/manuscript-submission.llms.md#prose), and write established knowledge and the meaning of the findings in the present tense. Keep file names, variable names, and process notes out of the main text.
- [Include the statements that the journal requires](../chapters/manuscript-submission.llms.md#required-statements), such as funding, conflicts of interest, ethics approval, and the availability of data and code.
- [Render the manuscript from its source every time](../chapters/manuscript-submission.llms.md#rendering-and-layout-in-quarto), and never edit the output file by hand.
- In a manuscript that you submit to a journal, [put the main text’s figures and tables after the references](../chapters/manuscript-submission.llms.md#sec-submission-layout) and before the supplement, unless the journal says otherwise. Start the supplement on a new page, and keep each caption on the same page as its figure or table.
- [Page through the rendered manuscript](../chapters/manuscript-submission.llms.md#check-the-rendered-layout) before you call it reviewed, and check its captions, page breaks, and figure placement.
- [Write the cover letter for the editor](../chapters/manuscript-submission.llms.md#cover-letter), on one page, and follow the journal’s instructions for it. Put in the manuscript too every fact that a reader needs to judge the study.
  - Name the manuscript, the type of article, the journal, and the editor. If the journal has several editors, name the one who handles your topic. If another journal rejected the manuscript, remove any text from the old letter that names that journal or its editor.
  - State the question and the main finding in new sentences. If the finding has a main number, give it with its interval. Make the same claim as the manuscript, with its limits.
  - Give a reason for choosing this journal that would not be true of another one.
  - Tell the editor about overlapping work and conflicts of interest. Cite the overlapping work in the manuscript, and send the editor a copy.
  - Tell the editor about any concern that an institution or a regulator has raised about how you did the study, and about any correction that one of them recommended.
  - Say how you used AI tools, in the letter and in the manuscript, as the journal’s policy asks. If the journal has no policy, follow this guide’s [rule on AI tools](../chapters/quoting-and-crediting.llms.md#say-when-ai-drafted).
  - Say that every author approved the manuscript and that no other journal is considering it.
  - Leave out of the letter a disclosure that the journal’s form already asks for, unless the journal asks you to repeat it in the letter.
  - Leave out praise, and any claim about the study that the manuscript does not make.
  - If the journal lets you suggest reviewers, name people who know the topic or the methods, and say what each one works on. Do not suggest a colleague, a collaborator, a friend, or anyone else who has a conflict of interest. If you ask the editor not to use someone, give a factual reason, and do not criticize the person.
- [Write a plain-language summary](../chapters/manuscript-submission.llms.md#plain-language-summary) as a new text. Keep to the length that the journal sets, say why the question matters before what you found, give the main number with its meaning, make the same claim as the paper with the same certainty, and ask someone from outside the field to read it.
- [Report each regression model](../chapters/manuscript-submission.llms.md#regression-models) for its purpose: to describe, to predict, or to estimate a causal effect.
  - For a comparison, give the estimate for the variable of interest with its interval, and name the other variables and how each was coded.
  - When the model predicts, say how well it predicts new data, and give the whole model.
  - Put the full model in the supplement, and do not interpret the [coefficients](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) of the other variables as findings.
- [Report the missing data](../chapters/manuscript-submission.llms.md#missing-data): how many values are missing and why, which records lack them, what you did about them, what you assumed, and whether another method or assumption changes the answer. Give both answers in the Results, and explain in the Discussion why they differ and which one you trust more.
- [For each limitation](../chapters/manuscript-submission.llms.md#limitations), say what the problem was in this study and which finding it affects. Give the likely direction and size of the error, and say what you did about it. Put the most serious limitation first, and in the abstract too if it could change the main finding. Leave out a limitation that every study shares. Then change the Conclusions to fit.
- [Call a causal aim causal](../chapters/manuscript-submission.llms.md#causal-claims), with the assumptions that it needs, and report the association in the Results as an estimate. If the study did not randomize, use a causal verb there only in a sentence that names the assumptions.

## 4.5 Review and correction of a paper

### 4.5.1 Peer reviews

- [Accept only a review that you can do well](../chapters/peer-reviews.llms.md#accept-only-if-able): you know enough, can meet the deadline, have no conflict of interest, and can keep the manuscript confidential. Ask the editor before a colleague helps you, and do not upload the manuscript to an AI tool unless you can be sure that the tool keeps it confidential. Follow the journal’s policy on AI tools, or ask for permission if you find none. Check what the tool writes, and tell the journal that you used it.
- [Read the whole manuscript](../chapters/peer-reviews.llms.md#read-the-whole-manuscript) before you write any comments. Then read it again with a list of questions, and say which parts you could not judge.
- [Open a review with a summary of the manuscript](../chapters/peer-reviews.llms.md#summarize-the-manuscript) in your own words, then what it does well, then your main concern and whether the authors could fix it.
- [Separate major comments from minor ones](../chapters/peer-reviews.llms.md#important-comments-first). A major comment is about a problem that could change a main claim, or that keeps a reader from judging one. Put the most serious major comment first, and give the minor ones in page order. Number the comments, and make one request in each. Say how much each major comment matters to your judgment. If the main claim cannot be saved, explain why in full, and leave out the comments on wording. When you review a revision, raise any problem that the revision caused. Raise a problem that you missed the first time only if it is a major one, and say that you missed it.
- [In each major comment, give the place, the problem, the reason, and a remedy](../chapters/peer-reviews.llms.md#answerable-comments). If the reason is your own opinion or preference, say that it is. A minor comment needs the place and the problem, and the reason and a remedy only when they are not obvious. Cite the earlier work when you say that a finding is already known or that the authors missed earlier work.
- [Ask only for work that a claim in the manuscript needs](../chapters/peer-reviews.llms.md#needed-work-only), and say whether a weaker claim would do instead. Call any other work optional, or leave it out. Suggest your own papers only for a scientific reason that you give.
- [Make the manuscript, not its authors, the subject of each criticism](../chapters/peer-reviews.llms.md#comment-on-the-manuscript). Say what you did not understand, do not guess at who the authors are or at their motives, experience, or first language, and do not hide a serious problem in a mild phrase. Reread the review as if you were the author. If the journal hides reviewers’ names, check that the review does not reveal yours.
- [Give the editor the same judgment as the authors](../chapters/peer-reviews.llms.md#same-judgment-to-the-editor). Put every reason for your recommendation in the report to the authors, except a suspicion of misconduct. Tell only the editor about that suspicion, do not accuse the authors in the report, and do not investigate it yourself unless the journal asks you to. If the journal asks for a recommendation, give a clear one, and leave the decision to the editor. Tell the editor also about your own conflicts of interest or bias, and about anyone who helped you.

### 4.5.2 Response to reviewers

- [Start a response to reviewers with an overview](../chapters/answering-reviewers.llms.md#lay-out-the-response). Copy every comment in full, with your answer directly under it, and give comments, answers, and quoted text different styles.
- [Leave no reviewer’s request unanswered](../chapters/answering-reviewers.llms.md#answer-each-request). Open with the answer, quote the new text, and say which text is new.
- [Revise a sentence that a reviewer misread](../chapters/answering-reviewers.llms.md#decide-what-to-change), even when you believe that it was clear.
- [Run an analysis that a reviewer asks for](../chapters/answering-reviewers.llms.md#decide-what-to-change) when it is feasible, and report it in the paper as an analysis that you did not plan. Give your reason when you disagree or decline.
- [Stay polite to every reviewer](../chapters/answering-reviewers.llms.md#decide-what-to-change), and write to the editor separately about a reviewer who seems unfair. If a review makes you angry, write the response twice, and send only the later version.

### 4.5.3 Corrections to a published paper

These rules cover honest errors in a paper that you wrote. Follow the journal’s own policy wherever it differs from them.

- [Tell the editor as soon as you confirm the error](../chapters/published-corrections.llms.md#tell-the-editor), before you have found everything that it changes. If you cannot check it because the data or the code is gone, tell the editor what is missing. Tell your coauthors before the editor, but do not wait for a coauthor who disagrees or does not answer. Give the paper, the error, its effect so far, and whether all the authors agree. Ask for a remedy if you know enough to choose one:
  - If the main findings keep their direction and what they imply stands, ask for a [correction notice](../chapters/published-corrections.llms.md#def-correction-notice), even when many numbers change.
  - If an honest error makes a major change to a main finding or a conclusion, but the study’s methods are still sound, ask the journal to retract the paper and publish a corrected version.
  - If the study can no longer support its findings, ask for a [retraction](../chapters/published-corrections.llms.md#def-retraction).
  - If nothing was wrong when you published, but new data or a better method changed your answer, report the new answer in a letter or a new paper instead.
  - If you cannot tell which case fits, describe the change to the editor, and ask which remedy fits.
- [Find everything that an error in your published paper changes](../chapters/published-corrections.llms.md#find-what-the-error-changes). Keep a copy of the published data, code, and output. If the error is in the data or the code, run the whole analysis again. Compare every number, table, and figure with the correct output, and reread each sentence that rests on a number that changed. Include the abstract and the supplement. Look for other errors, also in other work that used the same data or code, and ask someone who did not write the code to repeat the main analysis. If part of the data or the code is missing, tell the editor which numbers you could not check.
- [Word a correction notice so that a reader can replace the error](../chapters/published-corrections.llms.md#word-the-notice). If the publisher made the error, ask to check the notice that the journal writes. If the journal has a form, use it, and add whatever this entry asks for that the form leaves out. Cite the paper, name the cause, and give the place, the old text, and the right text of each change. If the paper gave an estimate with an interval, correct the estimate and the interval. Say which conclusions change, which ones stand, and why. If a main estimate is now much smaller or its interval now includes zero, choose the remedy again, and if a correction notice still fits, say in the notice that the evidence for the conclusion is weaker. Say what else you checked, and where the corrected data and code are. Thank the person who found the error, if that person is not an author, and give the name only with permission. Do not call the error minor, blame a person, or apologize in more than one sentence. Check every number and quotation in the notice. If the journal asks you to write or check a retraction, say that readers should no longer rely on the paper, give the same items as far as they apply, say which findings the study cannot support, and why, and cite the corrected version if there is one.
- [Correct every copy that you control](../chapters/published-corrections.llms.md#correct-every-copy). Examples are a preprint, a shared dataset, a web page, and another of your papers. Mark each copy as wrong at once, and add a link to the notice when the journal publishes it. Leave the old data and code in place, with a warning, unless they must not be public. Date the change on a web page. Send the notice to the people who you know have used the finding, and say which of their sentences it affects. Cite the corrected version from then on, and cite a retracted paper only to discuss its retraction, in a sentence that says it was retracted.

## 4.6 Research proposals

- [Answer each review criterion of a funder’s call](../chapters/research-proposals.llms.md#answer-the-call) in a direct sentence that uses the criterion’s own words. First check that the work fits the call, and list every requirement. Ask for any criteria that are not published.
- [Write a proposal’s one-page summary first](../chapters/research-proposals.llms.md#summary-page): the problem, your solution, the aims, and what will change. Open with the specific problem. Then ask a scientist who does not know the topic to tell you what the page says.
- [Name what each aim of a proposal will produce](../chapters/research-proposals.llms.md#aim-products) and what you will work with. Start the aim with a verb that has an end point, such as “estimate” or “build”. Propose only what the time and the money allow.
- [Let each aim succeed without the others](../chapters/research-proposals.llms.md#independent-aims). Give a dependent aim a second route, turn the first aim into a comparison, or leave the dependent aim for the next study.
- [Say what each piece of your earlier data implies for an aim](../chapters/research-proposals.llms.md#preliminary-data), and include data that count against the plan. Say how precise the answer will be, and why that is precise enough. Give every number that the study size depends on, and do not plan as if your earlier estimate were the truth.
- [Say what you would conclude from each possible answer](../chapters/research-proposals.llms.md#each-possible-answer). Choose aims for which every clear answer would teach the reader something. If an aim estimates a difference or a percentage, say which estimates would not settle the question. Name the problem most likely to stop each aim, how you would notice it, and what you would do instead.
- [Describe the same plan in every document of an application](../chapters/research-proposals.llms.md#same-plan-everywhere): the same aims, the same numbers, and a budget that pays for each promise. When you apply again, say at the start what you changed, answer each criticism with facts, and do not argue that the earlier review was wrong.

## 4.7 Other audiences

### 4.7.1 Instructions

- [List what the reader needs before the first step](../chapters/instructions.llms.md#before-the-first-step):
  - the purpose, and when not to use the instructions;
  - every item that the task uses, with its size or amount, and with its maker and model unless you know that another one would work as well;
  - how many people the task needs, and what they must already know how to do;
  - how long the task takes, with each long wait;
  - what must be done earlier, and how much earlier.

  Compare the list with the steps. Turn a condition that can only be checked during the task into a step, and say what to do if the condition fails.
- [Give every detail that could change the outcome](../chapters/instructions.llms.md#details-that-matter). Replace a word that hides a choice, such as “briefly”, with one of these:
  - a number and its unit;
  - the smallest and the largest value that you accept;
  - a sign that the reader can see, hear, or feel.

  Leave out a detail that could not change the outcome. If a reader may be tempted to skip a detail, give the reason for it. If you do not know whether a detail matters, say what you did, and say that you have not tried anything else. If the reader may choose between two ways, say what decides the choice.
- [Put a warning before the step that it is about](../chapters/instructions.llms.md#warn-before-the-step). Say what can go wrong and how to prevent it. If the warning covers more than the next step, say which steps it covers. Label a warning only where ignoring it could hurt someone or spoil the work, and give warnings of the same kind the same label. If a danger lasts for the whole task, or if the reader needs protective equipment, say so above the first step too.
- [Say how the reader can tell that a step worked](../chapters/instructions.llms.md#signs-of-success), and what to do if it did not, for each step that can fail without the reader noticing. List the problems that you have seen, with their causes and remedies. Where the reader can stop and continue later, say how long the work can wait and how to store it. At the end, say how the reader knows that the task is finished, and what to write down.
- [Watch someone follow the instructions](../chapters/instructions.llms.md#watch-a-reader) who has your readers’ training but has never done the task. Give that person the instructions and nothing else, and do not help, except to prevent harm. If a mistake could hurt someone or waste something that you cannot replace, have the person talk through the steps or practice with harmless materials first. Change the instructions wherever the person stops, asks, goes back, guesses, or does something that you did not intend. Test the new version on someone else.
- [Give each version a number and a date](../chapters/instructions.llms.md#number-each-version), and name its author. Say what changed and why. Mark the old version as out of date. Put the version number on each data form. If someone does a step differently, record what they did and why. In the paper, name the exact version, and say where a reader can find it. Credit the instructions that you adapted.

### 4.7.2 Talks and posters

- [Write a conference abstract that stands alone](../chapters/slides-posters-figures.llms.md#conference-abstract): a reader can judge it without the talk, the poster, or a paper. Read the conference’s instructions first, and follow them. Then follow the rules for a structured abstract, and for a randomized trial, the CONSORT for Abstracts checklist.
  - State the main finding, and if it has a main number, give that number with its interval. Never write “results will be discussed”.
  - If the results are not final, say how much of the data they cover, how much you plan to have, and what could change.
  - If a randomized trial has not reached its planned primary analysis, leave out its results unless its data monitoring committee has agreed to release them. Give the design and the number of people enrolled instead.
  - If you have no results, say so and describe the plan, provided that the conference accepts such work. Otherwise submit a part that is finished, or wait for a later conference.
  - State the finding in the title only if the results are final and the conference allows it. Otherwise name the question and the design, and say if the results are early.
  - If the abstract is too long, cut the background first, and never the number of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s, the interval, or a limitation that could change the main finding.
  - Get every author’s approval before you submit.
  - If the main number has changed in the talk, the poster, or the paper, or another number that affects the finding, give the old number, the new number, and the reason for the change.
  - Cite the abstract in the paper, and tell the editor about it.
- [Plan a talk around one message](../chapters/slides-posters-figures.llms.md#plan-a-talk): the one sentence that you want each listener to remember.
  - For a finished study, the message is the main finding. For a method or software, it is what a listener can now do. For unfinished work, it is the question and how far the work has come. If you show early results, say what they cover and what could change, and follow the rule above on a randomized trial that has not reached its planned primary analysis.
  - Find out whether your time includes the questions. If it does, subtract the minutes for them. Plan at most one slide for each minute that remains.
  - Write one sentence for each slide before you make any. Cut the slides that do not help a listener understand the message or judge it.
  - If the message is a finding, keep the design, the number of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s, the uncertainty, any limitation that could change the finding, and the finding of each analysis that you planned for the same question.
  - Repeat the message on the closing slide. Put the details that a question could need on backup slides after it.
  - Thank people at the start, or on the slide that shows their work.
- [State each slide’s point in its title](../chapters/slides-posters-figures.llms.md#sec-slide-deck-guidelines), as a sentence that is true to the numbers on the slide. A backup slide’s title can name its content instead.
- [Answer the audience’s questions](../chapters/slides-posters-figures.llms.md#audience-questions) with the answer first, then the one reason that matters most. Then stop.
  - Before the talk, list the questions that you expect, and make a backup slide for each one that needs a figure or a table.
  - Repeat a question that the room may not have heard.
  - Say whether you checked the answer or are guessing. If you do not know, say so, and call a guess a guess.
  - If someone finds a possible mistake, do not defend the work before you check it.
  - Move a long discussion to after the session.
  - Afterward, send each answer that you promised. If the posted slides were wrong, correct them, and say on them what changed.
- [Open a talk with the problem](../chapters/slides-posters-figures.llms.md#sec-slide-deck-guidelines), in words that every listener can follow. Say what each figure is meant to show, then what its axes show, and then what pattern to look for. Before each equation, explain the data. Then say what the equation is for, what its symbols mean, and how it relates them. On the slide, write words instead of symbols where you can.
- [Finish a talk on time, and post its slides](../chapters/slides-posters-figures.llms.md#sec-slide-deck-guidelines) at one short address that the closing slide shows.
- [State a poster’s main finding in one large, plain sentence](../chapters/slides-posters-figures.llms.md#sec-poster-guidelines). Choose the content for what you want from the visitor, cut the text, show the reading order, and print an email address and a short link. Keep the methods and the limitations beside the main finding, and use no type smaller than 24 points.

### 4.7.3 Public writing

- [Open with the finding](../chapters/public-writing.llms.md#open-with-the-finding): what you found, then whom you studied and how, then what the finding does not show, and last why you asked. A plain-language summary opens with the question instead.

- [Keep the headline within what the study shows](../chapters/public-writing.llms.md#headline-within-the-study). Use a verb such as “lowers” in the headline only if the study randomized and the paper makes the same causal claim. Do not give advice that the paper does not give. When the study used animals, cells, or a simulation, name them in the headline. Do not rely on a softer verb such as “might”. If the study cannot show a cause, say so in a sentence of its own.

- [Give a risk as a count of people](../chapters/public-writing.llms.md#risk-as-a-count) out of the same round number for every group and every outcome, over a stated time. Choose a number large enough that the rarest outcome is at least 1. Include the count without the treatment or the exposure. Describe benefits and harms in the same form, and put any relative change after the counts.

- [Say what you do not know in the main text](../chapters/public-writing.llms.md#say-what-you-do-not-know), beside the finding: how far off the number could be, which question the study could not answer, and whom it did not cover. Do not write “more research is needed” in place of these limits, and leave out technical words such as “statistically significant”.

- [Say who checked the study, who paid for it, and how it compares with earlier ones](../chapters/public-writing.llms.md#where-the-study-stands). Name the kind of study and whom or what it studied. Link the paper, and warn the reader about any charge. Do not rely on the word “preprint”. Include the earlier studies that disagree with yours. If the study is the first of its question, say that one study does not settle it. A plain-language summary printed beside its paper can leave these facts out.

- [Put the facts that a journalist needs in the press release](../chapters/public-writing.llms.md#press-release-contents):

  - a headline that stays within the study;
  - the finding with its main number, and with counts for a risk;
  - who or what was studied, how many, and for how long;
  - the harms of a treatment;
  - the limits;
  - who checked the study, who paid for it, and how it compares with earlier ones;
  - the paper;
  - an author who will answer questions;
  - the time when journalists may publish.

  Hold a quotation to the same standard as the text. Ask the journal before you send anything.

- [Compare every edited version with the paper](../chapters/public-writing.llms.md#check-edited-versions) before you approve it, starting with the headline. Fix each difference that changes a claim or drops a limit. In a written answer to a journalist, make each sentence true on its own, and repeat the limit beside the finding. If an error appears, send the journalist the correct sentence and its source, and correct your own text openly.

### 4.7.4 Survey questions

- [Ask only what respondents can answer](../chapters/survey-questions.llms.md#answerable-questions). Name the analysis that will use each question, or leave the question out. Ask about what people do or what they think, whichever you study. Ask for facts that they know, in the units that they use, and about a shorter time for small injuries than for serious ones.
- [Ask one question at a time](../chapters/survey-questions.llms.md#one-question-at-a-time). Split a question if a person could answer its parts differently. Look for “and”, a reason inside an opinion, a condition inside a yes-or-no question, and two time frames. Ask about a condition first, and ask the second question only of the people whom it fits. A list of items may stay in one question when you need only one answer about “any of these”.
- [Use words that every respondent knows](../chapters/survey-questions.llms.md#respondents-words). Replace technical words, vague words, abbreviations, and symbols, and keep the question short. Reword a question in which “yes” would mean “no”. Put every instruction and definition before the question mark.
- [Do not suggest an answer](../chapters/survey-questions.llms.md#no-suggested-answer). Do not open with “Don’t you”. If people can be for or against a plan, name both sides. Choose words that carry neither approval nor blame, or describe what the policy does. Give several different examples or none, say that others count, and test them.
- [Ask for an amount, not for agreement](../chapters/survey-questions.llms.md#amount-not-agreement): “How important is it?”, not “Do you agree that it is important?” Label about five choices in words, from the least to the most or from the most negative to the most positive. Agreement may be the better choice when you compare with earlier answers to the same sentence, or when the sentence says what people should do.
- [Give every answer exactly one place among the choices](../chapters/survey-questions.llms.md#one-place-for-each-answer): no overlaps, no gaps, and defined amounts. Offer “never”, “I don’t know”, “does not apply”, or “no opinion” where one could be true, and keep the last three apart from the middle of a scale. If more than one choice can be true, say “Choose all that apply” before the question. If respondents know the number and would not refuse to give it, ask for it instead.
- [Try the questions on people like your respondents](../chapters/survey-questions.llms.md#try-the-questions). Ask them to answer, to restate the question, and to say how they arrived at the answer. Change or delete each question that they read differently from you, and test the changed ones on new people. Then try the whole survey on a small group. Test borrowed and translated questions too.
- [Keep the wording and the order the same when you compare answers](../chapters/survey-questions.llms.md#same-wording-and-order). If a better question exists, decide whether it or the comparison matters more, and report your choice. If you need both, assign each version to some people at random. To balance the effects of order, assign the order at random in every group, and record which order each person got. Put questions that may embarrass or upset people near the end, unless you must match an earlier survey.
- [Report the exact questions](../chapters/survey-questions.llms.md#report-the-questions), with their choices, order, language, dates, and source, how people answered them, what you changed in them, how you tested them, and how many people you invited and how many answered each one. Report what people said, not what you conclude about them.

# 5 The writing process

- [Write the question down first](../chapters/writing-to-think.llms.md#write-the-question-down-first): write each question or idea down as it comes, before you search for an answer or ask anyone.
- [Send a written question that gives the reader the context to answer it](../chapters/writing-to-think.llms.md#send-a-written-question).
- [Write notes while you read a source](../chapters/writing-to-think.llms.md#write-while-you-read): decide what role each passage plays before you mark it, then close the source and write what it says from memory. When you copy a passage into your notes, put quotation marks around it, and record the citation and the page number.
- [Draft the plan before you run the analysis](../chapters/writing-to-think.llms.md#keep-writing-as-the-work-grows).
- [Finish the analysis plan](../chapters/writing-to-think.llms.md#analysis-plan), which is part of that draft, before you see the outcomes. Make it specific enough that a colleague would run the same analysis. Report each departure from it, with the reason.
- [Give each revision pass one main job](../chapters/writing-to-think.llms.md#revise-in-passes): the argument first, then the paragraphs, and then the sentences. Ask someone who has not seen the draft to read it.
- [Choose a writing tool](../chapters/writing-tools.llms.md#start-from-what-the-document-needs) by the journal, the coauthors, and whether the numbers come from code.
- [Restart a notebook and run all its cells](../chapters/writing-tools.llms.md#let-code-write-the-numbers) before you share it or copy a number from it.
- [Force a new run of stored Quarto output](../chapters/writing-tools.llms.md#let-code-write-the-numbers) before you submit.
- [Keep one current copy of a draft](../chapters/writing-tools.llms.md#share-one-copy), and make accepted changes in the source, not in the output.
- Give each sentence of a plain-text source [its own line](../chapters/writing-tools.llms.md#start-each-sentence-on-its-own-line), and break a long sentence at a clause, so that a comparison shows only the changed sentence.
- [Convert a one-page draft](../chapters/writing-tools.llms.md#test-every-conversion-early) to the format that the journal or a coauthor needs, in the first week of writing.
- [Keep references in a reference manager](../chapters/writing-tools.llms.md#keep-references-in-a-manager), check each imported entry against its source, and let one person at a time insert citations in a shared document.

# 6 Teaching materials

## 6.1 Notes for students

- [Build the lecture from exercises and solutions](../chapters/teaching.llms.md#build-the-lecture-from-exercises-and-solutions).
- Order each page from its problem to its answer (see the [Order each page from its problem to its answer](../chapters/teaching.llms.md#order-each-page-from-its-problem-to-its-answer) section): open the page with a real motivating problem as an exercise, before the first section heading. Open each section with the question that it answers, and end it with what its [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) leaves open. Carry one running example through the page. Go from the concrete case to the general idea and back. Close the page by answering the motivating problem, not with a recap.
- [Start the course with one whole analysis](../chapters/teaching.llms.md#start-the-course-with-a-whole-analysis) that answers a real question in the first lesson.
- [Choose data that every student quickly understands](../chapters/teaching.llms.md#choose-data-that-every-student-can-picture): its rows, its columns, and its question.
- [Give each group one private Git repository](../chapters/teaching.llms.md#group-repository) for a group project. Wait until the second half of the course to teach Git to students who have not programmed before.
- [Give the reason for an odd feature of a tool](../chapters/teaching.llms.md#explain-the-odd-parts-of-a-tool), with a source.
- [Type code live in class](../chapters/teaching.llms.md#prepare-the-notes-for-live-coding), and put the finished code in the notes.
- [Present a derivation](../chapters/defining-terms.llms.md#presenting-a-derivation-exercise-solution-theorem-proof) as an exercise and solution, then the theorem and its proof. A proof that only [cites the solution just before the theorem](../chapters/theorems.llms.md#cite-results-not-solutions) is enough.
- [Give each defined term its own div](../chapters/note-units.llms.md#give-each-defined-term-its-own-div).
- [Put each block in a div or leave it as unboxed prose](../chapters/note-units.llms.md#choose-unboxed-prose-or-a-div) by its type: a div or callout for a definition, [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), proof, example, exercise, remark, recall, figure, table, or custom type, and unboxed prose for text that opens a section, motivates a whole topic, or places it in the course. Put text that joins blocks in a `::: notes` div, which has no frame on the page and is speaker notes on slides.
- [Use a remark for commentary on the math](../chapters/note-units.llms.md#choose-a-remark-or-a-callout-by-what-the-block-is-about), and use a callout for guidance to the reader.
- [Give a comment a block of its own](../chapters/note-units.llms.md#move-comments-out-of-results), outside the definition, result, or example that it comments on. Choose its new block from what it says: a result with a proof for a new claim, a definition for the meaning of another term, an example for one concrete case, a callout for a common mistake or software advice, and a remark for a comment that adds no claim. A restatement in words or symbols, a synonym, the credit for the source, and the working of an example stay in the div.
- [Introduce each term in a definition and each general rule in a result](../chapters/note-units.llms.md#introduce-each-term-in-a-definition-and-each-rule-in-a-result). An example, exercise, solution, or remark introduces neither, and a result introduces no term except its own name. An exercise and its solution can lead up to a rule when the next block states it.
- [Build each unit from smaller pieces](../chapters/note-units.llms.md#build-every-unit-from-smaller-atomic-units): one idea per display, one definition per div, and one point per remark or other titled div. Split a div whose title joins two topics with a comma and “and”.
- [Keep reasoning out of a theorem’s statement](../chapters/note-units.llms.md#build-every-unit-from-smaller-atomic-units), and keep every theorem out of a remark, including a claim that a remark argues for in words, with no equation.
- [Finish every unit that you start](../chapters/note-units.llms.md#finish-each-unit-completely), so the reader never has to complete a sentence, a step, or an exercise for you.
- [Ask whether each block does its job](../chapters/note-units.llms.md#judge-whether-each-block-does-its-job). Change a block if a reader who has the idea wrong could read it and not notice. When a block does not fit the larger narrative of the page, find out why before you choose a fix: move, rewrite, split, merge, retype, or cut it, or join it to its neighbors with a `::: notes` div. Then apply the [test for its type of block](../chapters/note-units.llms.md#tbl-block-tests).
- [State the notation and its alternatives](../chapters/note-units.llms.md#state-the-notation-and-its-alternatives) in the definition div rather than in a separate remark or callout.
- [Lead with the simplest correct form of a definition](../chapters/note-units.llms.md#lead-with-the-simplest-correct-form-of-a-definition).
- [Reuse one written version of each result](../chapters/note-units.llms.md#reuse-one-written-version-of-each-result).
- [Use real data and compute every number](../chapters/teaching-illustrations.llms.md#use-real-data-and-compute-every-number).
- [Invent numbers](../chapters/teaching-illustrations.llms.md#invent-numbers-only-when-real-data-cannot-make-the-point) only when real data cannot make the point. There are three such cases: the steps have to be worked by hand and you found no real rows with values simple enough, the datasets that the course and its reference texts use do not have the pattern, or the pattern is too weak to see in them, even in another variable or in part of a dataset. The work of finding and loading a real dataset is not a reason. If you choose a variable or part of a dataset because it shows the pattern, tell the reader. Say that invented numbers are invented, unless they have no real-world meaning. Do not attach them to a real study, place, or product. Choose the few values yourself. Values drawn from a random number generator are simulated data, which have [their own rule](../chapters/teaching-illustrations.llms.md#use-real-data-and-compute-every-number). Give a real-data version too. Leave it out only when no real dataset that you checked shows the pattern, and say so in the text.
- [Check whether a dataset is simulated](../chapters/teaching-illustrations.llms.md#use-real-data-and-compute-every-number) before presenting it as real, and give a classification example an outcome whose classes are recorded in the data, not classes cut from a continuous variable.
- [Show the data where the text first mentions it](../chapters/teaching-illustrations.llms.md#use-real-data-and-compute-every-number), and show a toy dataset as a table.
- [Pair exploratory data analysis with plots](../chapters/teaching-illustrations.llms.md#pair-exploratory-data-analysis-with-plots).
- [Keep a list of like items in a data file](../chapters/teaching-illustrations.llms.md#store-structured-data-in-structured-formats), and build the page’s table from that file. A short list that no other page reads can stay as prose.
- [Use the datasets of the reference texts](../chapters/teaching.llms.md#match-datasets-and-assignments-to-the-reference-texts), and say why when you use a different one.
- [Describe each dataset once](../chapters/teaching.llms.md#describe-each-dataset-once), in a dataset callout that other passages link.
- Show each idea applied and in a figure (see the [Show each idea applied and in a figure](../chapters/teaching-illustrations.llms.md#show-each-idea-applied-and-in-a-figure) section), with one example per div: an example that illustrates two divs is split, each half after its own div.
- [Give nearly every example a figure](../chapters/teaching-illustrations.llms.md#show-each-idea-applied-and-in-a-figure) inside its div. Place each figure directly after the sentence that first refers to it, and say in the prose what the reader should see in it.
- [Draw each structure](../chapters/teaching-illustrations.llms.md#draw-each-structure) that a definition or example names when it has a standard picture, such as a Venn diagram, an arrow diagram, a graph, a call tree, or a growth plot.
- [Refute common misconceptions](../chapters/teaching.llms.md#refute-common-misconceptions) where the concept is defined or first used.
- [Introduce a particular case as one case](../chapters/teaching.llms.md#introduce-a-specific-case-as-a-specific-case), with “Consider a …” or “Suppose a …”. Use “a” with a bare verb only for a statement that holds in every case.
- [State the idea and link its term](../chapters/teaching.llms.md#talk-about-the-ideas-not-the-notes), instead of writing about [which page or which notes define it](../chapters/conciseness.llms.md#write-about-the-ideas-not-the-document).
- [Name what a back-reference reuses](../chapters/teaching.llms.md#talk-about-the-ideas-not-the-notes), such as the data, the variables, or the model of an earlier exercise.
- [Make figures accessible](../chapters/teaching-illustrations.llms.md#make-figures-accessible).
- [Place each topic on the earliest page whose readers need it](../chapters/teaching.llms.md#put-each-topic-where-its-readers-first-need-it): define it once on the earliest page that needs it, link to it from later pages, and choose the page by the topic, not by the course that uses it.
- [Write your own version of another course’s material](../chapters/teaching.llms.md#credit-other-courses-without-summarizing-them), and [credit the course](../chapters/quoting-and-crediting.llms.md#adapting-another-courses-material) in a collapsed “Source” callout, not in running prose.
- [Say what you adapted](../chapters/quoting-and-crediting.llms.md#adapting-another-courses-material): the content, the structure, or both, and any difference a reader would want to know.
- [Do not formally acknowledge material borrowed from your own work](../chapters/quoting-and-crediting.llms.md#material-from-your-own-work), and remove any existing credit to your own work, but keep what that work itself credits.

## 6.2 Page layout

- [Open each page with a list of its prerequisites](../chapters/teaching-layout.llms.md#open-each-page-with-its-prerequisites), each linked to the div that states it.
- [Aim for about five sibling headings](../chapters/teaching-layout.llms.md#keep-sibling-headings-to-about-five) under one parent heading, and split or group the headings when there are more than seven.
- [Fold a section of one short paragraph](../chapters/teaching-layout.llms.md#fold-a-one-paragraph-section-into-its-neighbor) into the section that it qualifies or follows.
- Follow the [Structure slides for the reader](../chapters/teaching-layout.llms.md#structure-slides-for-the-reader) section, and aim to fit each slide on one screen, even in a deck that can scroll. Do not force it: split a slide, shrink a figure, or trim prose only where that improves the slide, and otherwise leave it long, with a reason.
- [Keep a deck’s text at the default size of its theme, or larger](../chapters/teaching-layout.llms.md#keep-slide-text-at-its-default-size). Do not set Quarto’s `smaller: true` for a deck, do not give one slide the `.smaller` class, and do not lower the base font size in a custom theme, even to make a dense slide fit. Text that the theme itself sets smaller, such as a figure caption or a callout, can stay as it is. Before and after you change a deck’s text size, look at every slide of the rendered deck, in a light palette and a dark one, and count the slides that scroll.
- [Give each row of a note sheet one formula](../chapters/teaching-layout.llms.md#give-each-concept-in-a-note-sheet-its-own-row) and one short label.
- [Put the most complex section of a note sheet first](../chapters/teaching-layout.llms.md#order-a-note-sheet-from-complex-sections-to-atomic-rows), and put the most atomic row of each table first.

## 6.3 Exercises for students

- [Ask the question before giving the definition](../chapters/exercises.llms.md#exm-exercise-before-definition).
- [Pose every calculation, proof, or data analysis as an exercise](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution), and put the steps or the code in the solution.
- [Give each exercise its own solution](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution), and give each exercise one task.
- [Give each exercise its background](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution), and say why the reader should care.
- [Open an instruction with the verb for the task](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution), such as “Derive” or “Compute”, and never with “Write the …”.
- [Give every exercise a hint](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution) that links to the sections it draws on and does not give the answer.
- [End each exercise with its question or instruction](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution), in a paragraph of its own.
- [Restate each result that a solution first derives](../chapters/exercises.llms.md#pair-each-exercise-with-its-solution) in a theorem-type div after the exercise.
- [Say what a “Yes” or “No” means](../chapters/exercises.llms.md#say-what-a-yes-or-no-answer-means) in the words of the question.
- [Answer each question of a prompt](../chapters/exercises.llms.md#give-each-questions-answer-its-own-paragraph) in its own paragraph.
- [Put an example only after a definition or result](../chapters/exercises.llms.md#keep-each-question-an-exercise-and-give-examples-to-definitions-and-results), and pose a question for the reader as an exercise.
- [Give each example a practice exercise](../chapters/exercises.llms.md#follow-every-example-with-an-exercise-and-solution), with its solution, right after the example.
- [Give several exercises on each skill](../chapters/teaching.llms.md#vary-the-practice-on-one-skill), each with a case that changes what the student must do. Where code can check an answer, supply the check.
- [Practice a hard step on its own](../chapters/teaching.llms.md#practice-the-hard-step), and then return to the whole analysis. To check understanding, ask for the method on a question from another subject.
- [Fade worked examples into exercises](../chapters/exercises.llms.md#fade-worked-examples-into-exercises) within a unit.
- [Limit the versions that repeat one example or exercise](../chapters/exercises.llms.md#limit-the-repeats-of-one-example-or-exercise). Such versions teach the same idea in the same way, with other numbers or data. Keep at most two such versions in the notes: a worked example and an exercise, or two exercises when the first illustrates no definition or [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result). A faded series may keep a third. The next version may be a lab exercise, if the course has a lab on the topic. Move all other versions, with their solutions, to a bank of questions for homework and exams. Leave no copy of a moved version in the notes. Never reuse an example or exercise from the notes in a lab, and change the numbers or data before you grade a version whose solution the notes once showed.
- [Leave a step to the reader only as an exercise](../chapters/exercises.llms.md#leave-a-step-to-the-reader-only-as-an-exercise).
- [Revisit earlier units in later exercises](../chapters/exercises.llms.md#revisit-earlier-units-in-later-exercises).

## 6.4 Code for students

- [Write labs in both R and Python](../chapters/teaching-code.llms.md#write-labs-for-both-languages-and-any-computer) that run on any computer.
- [Tell students where to get the data](../chapters/teaching-code.llms.md#write-labs-for-both-languages-and-any-computer), and send them only to places that they can open.
- [Make a lab section’s exercises apply the method in its heading](../chapters/teaching-code.llms.md#write-labs-for-both-languages-and-any-computer): fit and interpret the model that the heading names, after any data loading and exploration.
- Keep definitions and results out of labs: a lab links to the definitions and results that it uses, as the [Keep expository content out of labs](../chapters/teaching-code.llms.md#keep-expository-content-out-of-labs) section explains.
- [State the condition before an optional step](../chapters/teaching-code.llms.md#phrase-optional-steps-as-conditions), as in “If you use another language, …”.
- [Write one code chunk for each step](../chapters/teaching-code.llms.md#keep-each-steps-code-in-one-chunk-and-put-parallel-chunks-in-a-language-tabset), and put the R and Python versions of a step in one language tabset.
- [Show R results with modern packages](../chapters/teaching-code.llms.md#present-r-results-with-modern-packages), such as `parameters` and `ggplot2`, and not with base R output.
- [Manipulate data frames with `dplyr`](../chapters/teaching-code.llms.md#manipulate-data-with-dplyr-not-base-r), and not with base R indexing.
- [Keep one source file for repeated code](../chapters/teaching-code.llms.md#include-code-from-files-instead-of-copying-it), and include that file wherever the code is shown.
- [Comment each code chunk](../chapters/teaching-code.llms.md#comment-every-code-chunk-to-say-what-and-why) with what the code does and why.
- [Introduce each package function in a primer](../chapters/teaching-code.llms.md#introduce-every-function-in-a-programming-primer) before the course’s chapters use it.
- [Explain each piece of code notation at its first use](../chapters/teaching-code.llms.md#explain-or-link-each-piece-of-code-notation-at-its-first-use), and later link it to the notes’ definition or the language’s documentation.
- [End each visible chunk with a result](../chapters/teaching-code.llms.md#show-a-result-from-each-visible-chunk): a figure, a table, or console output. Show loaded data with `head()`, except in a dataset callout, where you print the dataset itself.
- Hide a chunk that checks the page’s own claims with `#| include: false`, and show the analysis itself (the [Hide a chunk that checks the page](../chapters/teaching-code.llms.md#hide-a-chunk-that-checks-the-page) section).
- [Fix the cause of a warning or message](../chapters/teaching-code.llms.md#show-output-without-warnings-or-messages), instead of hiding it. Hide a warning only when it is expected and understood. Hide a message only when it cannot be avoided and tells the reader nothing.
- [Set `code-fold` to `show`](../chapters/teaching-code.llms.md#set-code-fold-by-what-the-code-does-and-whether-the-prose-mentions-it) when the prose mentions the code, and to `true` when it does not.
- [Give a full command its own code block](../chapters/teaching-code.llms.md#put-a-full-command-in-a-code-block-not-in-inline-code), so the reader can copy it with one click.

## 6.5 Assessments

- [Name a task that you can see and grade](../chapters/assessment.llms.md#state-each-learning-objective-as-a-task) in every objective. Say what counts as an acceptable answer, and what the student may use.
- [Draft the exam or project first](../chapters/assessment.llms.md#draft-the-final-questions-before-the-lesson), then plan practice that builds toward its questions, and add only the notes that the practice needs. Give a short check of understanding every 10 to 15 minutes of class.
- [Fix the parts of a project that the rubric grades](../chapters/teaching.llms.md#limit-a-project-so-that-one-rubric-fits), and let students choose the question.
- [Hold an assessment that must be secure](../chapters/teaching.llms.md#match-datasets-and-assignments-to-the-reference-texts) in a setting that the instructor controls, because a take-home problem cannot be secure.
- [Pair every question with an objective](../chapters/assessment.llms.md#match-each-question-to-an-objective) and with practice that the course gave. Add a question for an objective that no assessment tests, or drop the objective. Cut a question that has no objective, or add the objective and its practice.
- [Give each question part one task](../chapters/assessment.llms.md#ask-for-one-task-per-question) and its own points, and say what form the answer takes.
- [Supply a new number](../chapters/assessment.llms.md#ask-for-one-task-per-question) when one part needs the answer to an earlier part.
- [Write the solution and its rubric](../chapters/assessment.llms.md#ask-for-one-task-per-question) with the question.
- [Write a rubric as a checklist](../chapters/assessment.llms.md#write-grading-rubrics-as-checklists), with one item, and its points, for each criterion that a grader can observe.
- [Turn a rubric into a peer-review checklist](../chapters/assessment.llms.md#turn-a-rubric-into-a-peer-review-checklist) by removing the points and any item that gives away an answer.
- [Leave room for a complete answer](../chapters/assessment.llms.md#match-the-space-to-the-answer), and check it in the rendered student PDF. Start each question on its own page by default.
- [Work the exam from the student copy](../chapters/assessment.llms.md#work-the-exam-as-a-student) before you give it, then compare your answers with the key, and ask a colleague to review the questions.
- [State on the cover which calculator the exam allows](../chapters/assessment.llms.md#state-which-calculator-the-exam-allows), or that it allows none, and tell students before the day of the exam. If the course’s own instructions allow only a simpler calculator, or none, write questions that students can answer without a scientific calculator. If the exam allows a scientific calculator, a question may need any key that a scientific calculator has. Do not choose an easier number, or print a root or a function value, only to spare students the calculator. On such an exam, print no value that gives away a scored step. Supply each value that needs a table or software, or the table or output itself when finding the value is part of the task. Say which [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) you mean. Test the exam with a calculator that the cover allows.
- [Tie each wrong option to a mistake](../chapters/assessment.llms.md#give-each-wrong-option-a-specific-error) that students make. Two good wrong options are enough, and more help only when each one matches a mistake. Allow for guesses when you set the pass mark.
- [Remove wording that gives the answer away](../chapters/assessment.llms.md#remove-clues-to-the-answer), such as a correct option that is longer than the others, an option that does not fit the grammar of the question, “all of the above”, “always”, or “never”. Check that no question helps to answer another, and vary the position of the correct option.
- [Ask each multiple-choice question in full](../chapters/assessment.llms.md#remove-clues-to-the-answer), without a negative such as “not true” and without information that no option needs.
- [Count how often students chose each option](../chapters/assessment.llms.md#learn-from-the-wrong-answers), then explain common mistakes in class and in the notes. Replace a wrong option that almost no one chose, or drop it. Check the key, and then the wording, of a question that strong students missed as often as the others did.
- [Compare the alignment plan with the course](../chapters/assessment.llms.md#learn-from-the-wrong-answers) when most students missed every question on one objective.

# 7 Software text

- [Say what changed and why](../chapters/software-text.llms.md#say-what-changed-and-why) in a pull request or commit message.
- [Answer each question that a review, a reply, or a status note raises](../chapters/software-text.llms.md#settle-each-question-you-raise). When you cannot check the answer, say what you did not check, why, and who will check it.
- [Report a problem with what a reader needs to reproduce it](../chapters/software-text.llms.md#report-a-problem), in this order, and leave out only what does not apply or what the reader already has:
  - a title that names the command or feature that went wrong and says what it did
  - what you are trying to do, in one sentence
  - a minimal reproducible example, or numbered steps if the problem involves no code
  - the whole output as text, with the stack trace if the error message does not say which function failed
  - a picture only if the problem is how something looks, with words that say what is wrong in the picture
  - what you expected instead, and why
  - the versions of the programs and packages, and the operating system
  - what you read, and the outcome of each change that you tried
  - your question, unless you only report a fault

  Call a guess about the cause a guess, and report one problem at a time. Replace data about real people with invented data or a public dataset. Take passwords and personal names out of the code and the output, and out of folder names. In the output, mark each place where you took something out. In the code, put a placeholder where it cannot run without the private part, and say what the reader must fill in. Before you send the report, copy its example into a new session and fill in any placeholder, or follow its steps again, and confirm that the problem appears. If the problem comes and goes, say how many times you tried and how many times the problem appeared. If you solve the problem later, add the solution where you reported the problem. In a request for a new feature, describe the task that you cannot do now before the change that you propose.
- [Comment why, not what](../chapters/software-text.llms.md#comment-code-sparingly).
- [Answer a newcomer’s questions in the README](../chapters/software-text.llms.md#readme), in this order:
  - what kind of project it is and what it does, in one sentence, with a link to its website or paper if it has one
  - what problem it solves, and how it differs from the alternatives
  - whether it is being developed, finished, or no longer maintained
  - how to start: the installation commands and a short example with output for software, the first file to open or run for a dataset or an analysis, or a link to the published version of a book or a website
  - where to find the full documentation, get help, and report a problem
  - who maintains it, its license, and how to cite it and contribute

  Keep it short, and link longer documents. Before you publish its commands, run them in a fresh clone on a computer or in a container that has never run the project. Update it in the same pull request as the change that makes it wrong. For the analysis behind a paper, also say how to get the data, the order of the scripts, which script makes each table and figure, and the software versions. For a dataset, also say who collected it, when, where, and how, how the files were made from the raw data, and what each file holds, and link its data dictionary.
- When you share a dataset, [describe each variable in a data dictionary](../chapters/software-text.llms.md#data-dictionary):
  - Say what one row of the data is, and which columns identify it.
  - Say which values are wrong, doubtful, or not comparable with the others.
  - Give each column of the data a row of its own.
  - Copy each column’s name from the file, and say what was measured, and where, when, and how, not only the name in other words.
  - For a measurement, give the units, with the smallest and largest value that you expect, or the ones in the data if the data are final, and say which of the two you give.
  - For a category, give the meaning of each code.
  - Give each missing-value code with its reason.
  - For a column that you computed, give the formula and the columns that it uses.
  - Say which of these facts you do not know.

  Before you share the dictionary, ask someone who has never worked with the data to explain one row in full sentences. Keep the dictionary in its own file beside the data, and update both in the same commit.
- [Write release notes by their effect on the user](../chapters/software-text.llms.md#write-release-notes-for-the-user).
- [Take each choice of writing style from this book](../chapters/software-text.llms.md#decide-writing-style-here-not-by-imitation), not from a neighboring page. When the book does not cover the choice, open an [issue on psw](https://github.com/Morrison-Lab/psw/issues) with your recommendation.
- [Check CRAN, its archive, and Bioconductor](../chapters/software-text.llms.md#check-cran-before-you-name-an-r-package) before you propose a name for an R package.
- [Split a long Quarto document into files that follow its headings](../chapters/software-text.llms.md#nest-document-source-files-by-heading-level). A file holds the headings below its own section’s heading, never that heading itself. Apply this rule to a page when you edit it, and leave the other pages as they are.

Back to top
