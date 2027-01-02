# Citations and evidence

Code

Published

Last modified: 2027-01-02 00:35:13 (PST)

> **NOTE:**
>
> Two AI tools drafted this chapter. GitHub Copilot drafted the first version. The text that remains from it is in these sections:
>
> - “What makes a citation relevant”
> - “What makes a source trustworthy”
> - “Best practices”
> - “Common citation errors to avoid”
> - “Examples”
> - “Conclusion”
>
> Claude, an AI model made by Anthropic, drafted the rest. It also revised some of the text by Copilot. The author reviews each change to the chapter before it is published.

> **NOTE:**
>
> **Definition 1 (Citation)**  
>
> In a text, a **citation** is a short label that points the reader to a source’s details in a note or in a list of references ([Wiktionary contributors 2026a](#ref-wiktionary_citation); [Wikipedia contributors 2026a](#ref-wikipedia_citation)).

> **NOTE:**
>
> **Example 1 (A name and a year)**  
>
> In “Jergas and Baethge (2015) reviewed 28 studies of medical journals”, the names and the year are a [citation](#def-citation). This citation leads to one entry in the list of references. That entry gives the title and the journal.

> **NOTE:**
>
> **Example 2 (A name alone)**  
>
> In a text that cites by author and year, “Jergas and Baethge reviewed 28 studies of medical journals” credits the authors, but the sentence has no [citation](#def-citation). The sentence leaves out the year, so the reader cannot tell which of the authors’ publications to look up.

A [citation](#def-citation) can also be a number in brackets. This book calls the entry in the list of references a “bibliography entry” or a “reference”. Wiktionary contributors ([2026a](#ref-wiktionary_citation)) also list the entry as a meaning of “citation”.

> **NOTE:**
>
> **Definition 2 (Evidence)**  
>
> **Evidence** for a claim is one or more facts or observations that give a reason to believe that the claim is true ([Wiktionary contributors 2026b](#ref-wiktionary_evidence); [Wikipedia contributors 2026b](#ref-wikipedia_evidence)).

> **NOTE:**
>
> **Example 3 (A finding that supports a claim)**  
>
> Take the claim “some references in medical journals are cited for statements that the references do not fully support”. A review of 28 studies that checked such references estimated that about one in four references was cited for a statement that the reference did not fully support ([Jergas and Baethge 2015](#ref-jergas2015quotation)). This finding is [evidence](#def-evidence) for the claim.

> **NOTE:**
>
> **Example 4 (A fact that shows only why a claim matters)**  
>
> “Readers use references to check what a paper says” is true, and this fact shows why the claim about references in medical journals matters. The fact is not [evidence](#def-evidence) for that claim, because the fact gives no reason to believe that any of the references fall short.

A [citation](#def-citation) is not itself [evidence](#def-evidence). The citation tells the reader where to look. The reader must still check whether the source gives evidence for the claim.

Cite a source that a reader can find and trust for each claim that rests on someone else’s work. The [Supporting claims](../chapters/supporting-claims.llms.md) chapter says which claims need support, and what counts as support besides a citation. The [Quoting and crediting sources](../chapters/quoting-and-crediting.llms.md) chapter says how to use a source’s words and how to credit the people whose work you use.

# 1 Choose a source that supports the claim

Choose a source that is about the claim and that the reader can trust, tell the reader when such sources disagree, and name the source instead of pointing to unnamed authors or studies.

## 1.1 What makes a citation relevant

A relevant citation is one that actually supports the specific claim you are making.

### 1.1.1 Match the source to the claim

Common problems with citation relevance include:

- **Citing review papers indiscriminately**: While review papers are valuable for general background, cite the original research when making specific claims about particular findings
- **Citing papers that don’t address the claim**: Ensure the cited work actually discusses the point you’re making
- **Over-generalizing from narrow studies**: Don’t cite a study with limited scope to support a broad general claim
- **Using outdated sources**: When current knowledge has superseded older findings, cite more recent work
- **Claiming more than the source shows**: Make the claim no stronger than what the cited work reports. A report of a prototype that was built and dropped supports “a model was built for hiring”, not “models take part in hiring”. A study of scores used before trial supports a claim about pretrial decisions, not one about sentencing. Weaken the claim to what the source shows, or find a source for the stronger claim (lds#3728, a review of the ethics chapter’s citations, 2026-12-04).

A review of 28 studies of medical journals estimated that about one in four references was cited for a statement that it did not fully support ([Jergas and Baethge 2015](#ref-jergas2015quotation)).

To ensure relevance:

- Read the papers you cite (at least the relevant sections), and [read the passage that reports a finding](#read-the-results) before you cite the finding
- Verify that the cited work actually supports your specific claim
- Cite the most direct source available
- When citing for general background versus specific claims, make the distinction clear

### 1.1.2 Read the results before you cite a finding

Use an abstract to decide whether to read a paper. Before you cite the paper for a finding, read the passage that reports the finding. The only exception is a paper that you cannot get.

In most research articles, that passage is in the Results section or in a table or figure. In a paper with no Results section, find the passage that supports the finding, such as a theorem with its conditions and its proof.

An abstract is short, so it leaves out most of what the paper reports. It may give one average and not say that some groups differed from it. An abstract can also disagree with the paper: the [Check each summary against the text it summarizes](../chapters/supporting-claims.llms.md#check-summaries) section cites a study that found such abstracts in six medical journals.

How much to read depends on what you claim:

- **What the paper is about:** the abstract is enough for a sentence such as “Two studies have measured sleep in night-shift nurses”.
- **A finding:** read the passage that reports the finding, the methods that say who was studied and what was measured, and the limitations that the authors state.
- **A number:** find the sentence, table, or figure that gives the number, and read what was counted or measured, in which group, and how uncertain the number is.

Then compare your sentence with what you read, using the [list of comparisons for a summary](../chapters/supporting-claims.llms.md#check-summaries).

If you cannot open the full paper, try these steps until one of them gets you the paper:

- look for a free copy;
- ask a library;
- write to the authors.

If you still cannot read the paper, claim no more than the abstract says, and name the abstract in the [citation](#def-citation), as in `[@key, Abstract]`. The reader then knows which part of the paper your claim rests on.

> **NOTE:**
>
> **Example 5 (Citing a study of retracted papers)**  
>
> A writer wants to say how an early [retraction](../chapters/published-corrections.llms.md#def-retraction) changes how often a paper is cited. The writer finds a study of more than 3,000 retracted papers. The study matched them with papers from the same journals and years that were not retracted. Its abstract says that retraction lowered the average number of [citation](#def-citation)s per year from about 5 to 2.
>
> > ❌ When a paper is retracted soon after it is published, its citations fall from about five per year to about two ([Kühberger et al. 2022](#ref-kuhberger2022self), Abstract).
> >
> > ✅ Papers retracted less than two years after they were published were cited more often after the retraction than before it: 1.53 times per year on average, up from 0.62. For matched papers that were not retracted, the average rose much further, from 0.57 to 5.09 ([Kühberger et al. 2022, Results and discussion](#ref-kuhberger2022self)).
>
> The abstract is accurate, but its average covers all the retracted papers. The “Results and discussion” section also reports the early retractions separately. For those papers, the average rose instead of falling. The ❌ sentence gives the average for all the retracted papers as if it described the early retractions. The ✅ sentence uses the numbers for the papers that the writer is describing.

### 1.1.3 Keep the unit that the source counted

When you restate a number from a source, keep its unit: the kind of item that the source counted, such as papers, patients, or clinic visits. For a percentage, also keep the group that it is a percentage of. One paper can report many [p-values](https://morrison-lab.github.io/sds/inference.html#def-p-value), so “half of the papers” and “half of the p-values” are different claims, and a source that supports one may contradict the other. The unit often changes when a writer shortens the source’s sentence.

If you need the number in another unit, look for it in the source, or compute it from the source’s data. Do not get it by changing the noun.

The rule to [check each summary](../chapters/supporting-claims.llms.md#check-summaries) asks for the same care with the numbers in your own text.

> **NOTE:**
>
> **Example 6 (Restating a result about papers)**  
>
> Nuijten et al. ([2016](#ref-nuijten2016prevalence)) used a program to recalculate the [p-values](https://morrison-lab.github.io/sds/inference.html#def-p-value) in papers from eight psychology journals.
>
> > ❌ About half of the p-values did not match the [test statistic](https://morrison-lab.github.io/sds/inference.html#def-test-statistic) and degrees of freedom printed beside them.
> >
> > ✅ In about half of the papers where the program found test results, at least one p-value did not match the test statistic and degrees of freedom printed beside it.
>
> The study found a mismatch in 49.6% of those papers, but in only 9.7% of the p-values. The ❌ version puts the first percentage on the second noun, so it overstates the share of p-values about fivefold.

## 1.2 What makes a source trustworthy

Not all sources are equally reliable. Consider these factors when evaluating trustworthiness:

### 1.2.1 Peer review

Peer-reviewed publications in reputable journals have undergone expert scrutiny. This doesn’t guarantee correctness, but it provides a baseline level of quality control.

### 1.2.2 Reputation of authors and institutions

Work from recognized experts and well-regarded institutions tends to be more reliable, though this should not be the sole criterion.

### 1.2.3 Replication and consensus

Findings that have been replicated by independent groups or that represent scientific consensus are more trustworthy than isolated claims.

### 1.2.4 Transparency and reproducibility

Studies that:

- Clearly describe their methods
- Share their data and code
- Disclose potential conflicts of interest
- Have been successfully reproduced by others

are more trustworthy than those lacking these features.

### 1.2.5 Preprints and non-peer-reviewed sources

Preprints can be valuable for accessing cutting-edge research, but they have not undergone peer review. When citing preprints:

- Note that they are preprints
- Check whether a peer-reviewed version has since been published
- Exercise extra scrutiny of the methods and conclusions

### 1.2.6 Sources to generally avoid

Some sources typically lack the rigor needed for scientific writing:

- Wikipedia and general encyclopedias as the only source for a claim (cite them beside the primary source, as [Cite Wikipedia, beside the primary source](#cite-wikipedia-beside-the-primary-source) explains)
- Popular press articles about scientific findings (cite the original research instead)
- Blogs and social media posts (unless discussing public discourse or documenting specific claims made in those venues)
- Predatory or pay-to-publish journals without genuine peer review
- Papers with a [retraction](../chapters/published-corrections.llms.md#def-retraction)

## 1.3 Show each side when sources disagree

Sometimes sources that you trust disagree about a claim that you make or a practice that you recommend. Tell the reader about the disagreement, and say which side you take and why. If you cite only your own side, a reader who knows the other one cannot tell whether you rejected it or never saw it.

Do not rely on the citations in other papers to show you every side. A review that combined earlier studies of citations found that articles whose authors concluded that the evidence supported their hypothesis were cited 2.7 times as often as other articles (95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), 2.0 to 3.7) ([Duyx et al. 2017](#ref-duyx2017citations)). The evidence for this preference was strongest in the biomedical sciences and weakest in the natural sciences.

When you write about a question that others have argued over:

- **Look for the other side.** Read some of the papers that cite your source. Search for its topic together with a word such as “criticism” or “debate”.
- **Check that the sources disagree.** Two sources may answer different questions, or advise different readers. If so, say which case each one covers.
- **Give each position its best reason.** Take the reason from a source that holds the position, not from a critic’s summary of it.
- **Weigh the reasons, not the number of sources.** Ask what each position rests on: data, an argument, experience, or habit. Independent studies that reach the same finding add evidence, as the [Replication and consensus](#replication-and-consensus) section says. Ten guides that repeat one older guide do not. Question the source that you agree with as hard as the one that you do not.
- **Say what you conclude.** Name the position that you follow, and the reason that decided it. If the reasons do not settle the question, say so, and tell the reader how to choose.

Give each position the space that its evidence earns. Equal space suggests that the evidence is evenly split. Boykoff and Boykoff ([2004](#ref-boykoff2004balance)) studied how four large newspapers in the United States covered global warming from 1988 to 2002. The authors concluded that balanced reporting had biased the coverage, because the scientific evidence was not balanced. When the evidence clearly favors one position, say that first, and give the other position a sentence.

Leave out a disagreement in only two cases:

- It does not affect your claim or your advice.
- The evidence clearly favors one position, and your readers are unlikely to have met the other.

For examples in this guide, see the sections on [the order of a data analysis report](../chapters/paper-organization.llms.md#analysis-reports), [causal words](../chapters/manuscript-submission.llms.md#causal-claims), and [the main finding on a poster](../chapters/slides-posters-figures.llms.md#sec-poster-guidelines).

> **NOTE:**
>
> **Example 7 (Reporting a disagreement about multiple comparisons)**  
>
> Suppose a trial compares a new reading program with the usual lessons on four test scores. Before the trial, the school district decides to adopt the program if any one of the four scores improves. The authors must choose whether to [adjust the four p-values](https://morrison-lab.github.io/sds/multiple-testing.html#def-adjusted-p-value).
>
> > ❌ We adjusted the [p-values](https://morrison-lab.github.io/sds/inference.html#def-p-value), because multiple comparisons require an adjustment ([Bender and Lange 2001](#ref-bender2001adjusting)).
> >
> > ✅ Published advice about adjusting p-values disagrees. Rothman ([1990](#ref-rothman1990no)) advises against it as a general policy, because an adjustment misses more of the associations that are real. Bender and Lange ([2001](#ref-bender2001adjusting)) require it in a study like ours, which tests claims stated in advance and combines several tests in one decision, because it protects against a wrong conclusion. We adjusted the p-values. A chance difference in any one of the four scores would change how the district teaches reading. We also report the unadjusted p-values, so that readers can see how much the adjustment changed each one.
>
> The ❌ version cites only the side that the authors took, and turns advice about one kind of study into a rule for every study. The ✅ version gives the reason for each position, says which kind of study the second one covers, and names the fact about this trial that decided the choice.

## 1.4 Cite Wikipedia, beside the primary source

Wikipedia is free to every reader, and its articles on definitions, theorems and methods are usually reliable enough to orient a newcomer. So cite the Wikipedia article for each definition, theorem or named method whenever one exists: the citation gives readers a second, free presentation without leaving them to search for it.

The Wikipedia citation adds to the traditional reference and never replaces it. Cite it through the bibliography like any other source, with a `@misc` entry in `references.bib` (author `{Wikipedia contributors}`, the article’s URL, the access date) keyed `wikipedia_<article_title>`, and put the citation right after the content it covers, as `[@wikipedia_poisson_distribution]`. Cite the article the same way when the content is the name of a concept you define, at the end of the sentence that defines it, as the [Cite the Wiktionary or Wikipedia entry for a defined name](../chapters/naming-terms.llms.md#cite-defined-name-entries) section describes. Keep the primary source’s citation beside the claim it supports. Never list a Wikipedia article in a Further reading section. Wikipedia appears only as a citation beside the content it covers. A Further reading section lists primary sources, textbooks, courses and other resources instead.

- Cite the article for the specific concept, not a broader article that mentions it.
- Read the article’s definition before citing it, because notation and conventions vary, and a reader who follows the link should find the same concept you defined. If the article’s convention differs from yours, say how.
- Use a stable URL for the article, not a search result.
- Cite an article once where its [term](../chapters/defining-terms.llms.md#def-term) is defined, not at every use; later uses link to your own definition.

> **NOTE:**
>
> **Example 8 (Citing a definition’s Wikipedia article)**  
>
> > ❌ A *Poisson random variable* counts events in a fixed interval.
> >
> > ✅ A *Poisson random variable* counts events in a fixed interval ([Wikipedia contributors 2026d](#ref-wikipedia_poisson_distribution)).
>
> A reader who wants another presentation of the Poisson distribution now has one, and the definition itself still comes from your own text and its traditional reference.

## 1.5 Name the source of every attribution

Name the person, book, paper, or site that makes a claim. Do not write phrases such as these:

- “some authors”, “some people”, or “many researchers”
- “studies have shown” or “experts agree”
- “it is well known” or “it is commonly said”
- “instructors often observe” or “in practice, people find”

Each of these phrases tells the reader that a source exists and withholds it, so the reader can neither check the claim nor read further.

When a claim has no source in your draft, find one. Start with where the claim came from, such as a paper, another author’s slides, or a source that an earlier version of the page cited, because that origin is often the right source to cite. If the origin does not support the claim, search the books and papers that the project already cites, then the literature, and cite what you find with a locator.

The search takes work, so it is tempting to use a word that weakens the claim instead:

> **NOTE:**
>
> **Definition 3 (Hedge)** A **hedge** is a word or phrase that softens a claim or marks uncertainty about it ([Wiktionary contributors 2026c](#ref-wiktionary_hedge); [Wikipedia contributors 2026c](#ref-wikipedia_hedge_linguistics)).

> **NOTE:**
>
> **Example 9 (“May” as a hedge)**  
>
> In “the drug may reduce pain”, “may” is a [hedge](#def-hedge): it marks uncertainty about whether the drug works. “Suggests” and “possibly” often do the same job.

> **NOTE:**
>
> **Example 10 (“May” as permission)**  
>
> In “participants may leave the study at any time”, “may” is not a [hedge](#def-hedge): it gives permission.

Do not delete the claim or [hedge](#def-hedge) it to avoid the search: the claim was worth writing, so it is worth the work of sourcing it.

If, after searching, no source states the claim, write it in your own voice (“I expect”, “the example below shows”) instead of attributing it to others.

> **NOTE:**
>
> **Example 11 (Naming the author who uses a word)**  
>
> > ❌ Some authors call the part of the error that no model can remove “irreducible”.
> >
> > ✅ James et al. ([2021, 18](#ref-james2021islr2)) call the part of the error that no model can remove the “irreducible error”.
>
> The ✅ sentence names the authors and gives a page, so a reader can check the wording and the claim against the book.

# 2 Point the reader to the source

A link or a citation takes the reader to the right place without a search.

## 2.1 Link liberally

A link lets a reader check a claim or learn more without searching for the source themselves. When in doubt, add the link; leave one out only for a specific reason. Link these things whenever they appear:

- a [term](../chapters/defining-terms.llms.md#def-term) to the place where it is defined, in the same document or another one;
- a result to the theorem, equation or section that establishes it;
- a definition, theorem or named method to its [Wikipedia](https://www.wikipedia.org/) article, when one exists (see [Cite Wikipedia, beside the primary source](#cite-wikipedia-beside-the-primary-source));
- a cited source to its [DOI](https://www.doi.org/) or official URL;
- software, packages and datasets to their documentation or home page;
- a person named in the text, such as an instructor, an author, or the originator of a method, to their faculty or personal page, or to their [Wikipedia](https://www.wikipedia.org/) article when they have no page of their own, on the first mention in each page (Ezra, 2026-12-03);
- a mention of another course, such as a prerequisite in a syllabus, to that course’s page in a course catalog or course explorer (Ezra, 2026-11-12);
- a set of notes, a book, or a website named in the text, such as “the CSCI 481 notes”, to its home page, even when the same sentence links to one of its pages;
- a related section elsewhere in the document, instead of repeating its content;
- a back-reference, such as “as defined above” or “the model from the previous section”, to the content that it points back to.

A reader who skipped the earlier section, or who opened the page from a link to its middle, can jump to the content that a back-reference points to only if the back-reference is a link. Put the link on the words that name the target, once per paragraph. Where you can, use the target’s name instead of “above” or “earlier”, since a word that names a position becomes wrong when a later edit moves the content (see [Avoid forward references](../chapters/organizing-a-document.llms.md#avoid-forward-references)).

> **NOTE:**
>
> **Example 12 (Linking a reference back to earlier content)**  
>
> > ❌ The likelihood of the logistic regression model from the previous chapter is a product of Bernoulli probabilities.
> >
> > ✅ The likelihood of the [logistic regression](https://morrison-lab.github.io/lds/chapters/logistic-regression.html#def-logistic-regression) model is a product of Bernoulli probabilities.
>
> In the ✅ version, the link takes the reader to the model’s definition.

In [Quarto](https://quarto.org/docs/authoring/cross-references.html), use a cross-reference such as `@def-confidence-interval` for a definition or result in the same document, so the link updates when numbering changes (see [Defining terms clearly](../chapters/defining-terms.llms.md)). For a target on another page, use an ordinary link to that page’s anchor.

A sentence saying that the notes already did something, such as “these notes have already fit this model” or “we showed earlier that the [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) is unbiased”, makes a claim about the notes themselves. Link the words that name the work to the place that did it, and read that place to confirm that it did what the sentence says (Ezra, 2026-11-12). If no place did it, the claim is false, and no link can repair it. Rewrite the sentence to state the fact or the assumption directly.

> **NOTE:**
>
> **Example 13 (Correcting a claim about a model that no page fits)**  
>
> An [exercise on support vector machines](https://morrison-lab.github.io/lds/chapters/svms.html#exr-linear-refresher) in the [DATA 571 notes](https://morrison-lab.github.io/lds/) opened with this claim:
>
> > ❌ Everything in this lecture is built on a linear (strictly, affine) classifier these notes have already fit. A logistic regression on two inputs returned …
> >
> > ✅ Everything in this lecture is built on a linear (strictly, affine) classifier, such as a logistic regression. Suppose a logistic regression fit on two inputs returned …
>
> No page of the notes fit a model with the [coefficients](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) that the exercise went on to list, so a reader who went looking for the fit would not find one. The ✅ version poses the coefficients as an assumption, which is all that the exercise needs (lds#2356).

Leave a link out only for a reason such as one of the following:

- the target is private, such as a repository of graded homework;
- the same target is already linked earlier in the same paragraph;
- the target is unstable, and a stable alternative such as a DOI exists.

> **NOTE:**
>
> **Example 14 (Adding links a reader would use)**  
>
> > ❌ We fit the model with the lme4 package and report a 95% confidence interval for each fixed effect.
> >
> > ✅ We fit the model with the [lme4](https://cran.r-project.org/package=lme4) package and report a 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) for each fixed effect.
>
> A reader who does not know lme4, or wants the exact meaning of “confidence interval” in this guide, can now follow the link instead of searching.

> **NOTE:**
>
> **Example 15 (Linking a prerequisite course)**  
>
> > ❌ Prerequisites: MATH 341 and MATH 342, or instructor permission.
> >
> > ✅ Prerequisites: [MATH 341](https://morrison-lab.github.io/swc/course/MATH-341.html) and [MATH 342](https://morrison-lab.github.io/swc/course/MATH-342.html), or instructor permission.
>
> A student who has not taken a listed course can see what it covers and when it is offered before deciding whether to enroll.

A link to one page of a site does not show readers where the whole site starts. So link the site’s name to its home page, and link the page’s title to the page. When the two links would touch, put a word between them, because two links side by side look like one.

> **NOTE:**
>
> **Example 16 (Linking the name of a set of notes)**  
>
> > ❌ The CSCI 481 notes explain vanishing gradients in the chapter [Training Deep Networks](https://morrison-lab.github.io/dds/chapters/training-deep-networks.html).
> >
> > ❌ The [CSCI 481 notes](https://morrison-lab.github.io/dds/) [Training Deep Networks](https://morrison-lab.github.io/dds/chapters/training-deep-networks.html) chapter explains vanishing gradients.
> >
> > ✅ The [CSCI 481 notes](https://morrison-lab.github.io/dds/) explain vanishing gradients in the chapter [Training Deep Networks](https://morrison-lab.github.io/dds/chapters/training-deep-networks.html).
>
> The first ❌ version names the notes and gives no link to them. In the second, the two links touch, so a reader cannot see that they lead to different places.

In course notes, link courses the text does not mention too: list in each topic’s Further reading the courses at your own institution that cover that topic, under every department prefix that teaches it, each linked to its catalog page (Ezra, 2026-12-04, on mds#967). A student who wants more of a topic then sees where to take it next.

Order each list of resources from the most introductory item to the most advanced (Ezra, 2026-12-19, psw#860). The rule covers every Further reading section. It also covers every other list of books, videos, courses, or similar resources. A reader often stops partway down such a list, so the first item should be the one that most readers can use next. Judge each item’s level by the background it assumes. Neither an item’s fame nor its publication date sets its place. No script can tell which of two books is harder, so writers and reviewers check the order by reading each item.

> **NOTE:**
>
> **Example 17 (Ordering a Further reading list on additive models)**  
>
> > ❌ Further reading: the original monograph on additive models, a book-length treatment with R code, an introductory textbook chapter, a graduate textbook chapter.
> >
> > ✅ Further reading: an introductory textbook chapter, a graduate textbook chapter, a book-length treatment with R code, the original monograph on additive models.
>
> The corrected list begins with the chapter most readers of the notes can follow and ends with the research monograph.

A phrase whose topic none of your own notes covers still gets a link. “There is no page of ours to link to” is not a reason to leave it out. Choose one of two targets for it (Ezra, 2026-12-09):

- an external reference, when the topic lies outside what your notes teach: the official documentation for a phrase that names a specific API, command, or language feature, such as Java’s [`Arrays.binarySearch`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Arrays.html#binarySearch(int%5B%5D,int)), the [`du` command](https://www.gnu.org/software/coreutils/manual/html_node/du-invocation.html), or a [Python keyword](https://docs.python.org/3/reference/lexical_analysis.html#keywords), and the [Wikipedia](https://www.wikipedia.org/) article for a general concept;
- a new page or new notes site of your own, when your notes will keep needing the topic, for example because a course you teach covers it or because several pages already mention it.

Leaving the phrase without a link is not a third choice. When you start a new page for the topic, link the phrase to that page in the same change.

> **NOTE:**
>
> **Example 18 (Linking a term that no notes site covers)**  
>
> > ❌ Every Ubuntu download mirror publishes a file listing the SHA-256 hash of each installer file.
> >
> > ✅ Every Ubuntu download mirror publishes a file listing the [SHA-256 hash](https://en.wikipedia.org/wiki/SHA-2) of each installer file.
>
> The sentence comes from an exercise in discrete-math notes, whose topics do not include cryptography. A new notes page on hashing would serve only this one sentence, so the Wikipedia article is the better target.

## 2.2 Link the words, not a trailing citation

When a source backs the name of a theorem, method, or dataset that a sentence uses, and the source has a stable web page, hyperlink the words themselves to that page. The name of a concept that a definition defines is the exception: cite its sources normally, at the end of the defining sentence, as the [Cite the Wiktionary or Wikipedia entry for a defined name](../chapters/naming-terms.llms.md#cite-defined-name-entries) section describes (Ezra, 2026-12-16). Do not write the words and then add a numbered citation or a parenthetical link after them. A trailing number such as \[3\] makes the reader leave the sentence to find out what it points to, and it separates the link from the words it supports. A parenthetical such as `(see the Wikipedia article)` has the same fault. A dataset reference follows the same rule (Ezra, 2026-11-04): link the dataset’s name to the dataset’s description, as in `` Use the [`Smarket` data](#dat-smarket). ``, not `` Use the `Smarket` data (@dat-smarket). ``, whose cross-reference renders as a parenthetical “(Dataset 1)” after the name.

Link the longest phrase that names the thing, in the sentence that uses it. Choose a direct hyperlink over a pointer sentence wherever a phrase can carry the link (Ezra, 2026-11-10). A pointer sentence, such as “See the Wikipedia article for more.” or “See `@sec-x` for details.”, makes the reader leave the claim to find the link, and it names the target without saying what the target shows. Link the maximal phrase in the sentence that makes the claim, and drop the pointer. Keep a pointer sentence only where no phrase in the passage can carry the link, such as a pointer to a result as a whole. Keep the numbered `[@key]` citation for a claim that no phrase names, for a source without a stable page, such as a book, and for a locator such as `p. 5`. Where a link replaces the citation, the link is the credit, so the page needs no bibliography entry. A manuscript for a journal does need one, as the [Datasets](../chapters/manuscript-submission.llms.md#cite-datasets) section explains.

> **NOTE:**
>
> **Example 19 (Linking a named theorem to its Wikipedia article)**  
>
> > ❌ `By the central limit theorem [@wikipedia_central_limit_theorem], the sample mean is approximately normal.`
> >
> > ✅ By the [central limit theorem](https://en.wikipedia.org/wiki/Central_limit_theorem), the [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) is approximately normal.
>
> The second version gives the reader the article from the word they were already reading.

> **NOTE:**
>
> **Example 20 (Linking the claim instead of pointing to it)**  
>
> > ❌ `Bias and variance trade off against each other. See the Wikipedia article for more.`
> >
> > ✅ [Bias and variance trade off against each other](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff).
>
> The second version makes the claim itself the link, so it needs no second sentence.

When a link credits or supports one part of a long web page, such as a section of a syllabus, link that part’s anchor, not the top of the page (Ezra, 2026-12-15). A link to the top of the page leaves the reader to search for what you used, which is the job a locator does for a printed source. Put the link on the words that name the part, so the anchor and its name stay together. Prefer the page’s own heading id, such as `#grading`, to a text fragment, such as `#:~:text=...`. A heading id survives edits to the passage’s wording, while a text fragment that no longer matches drops the reader at the top of the page with no warning. Use a text fragment only when the page gives the passage no id.

> **NOTE:**
>
> **Example 21 (Crediting one section of another course’s syllabus)**  
>
> > ❌ `(Adapted from the "Grading" section of the [CS 103 syllabus](https://example.edu/cs103/syllabus).)`
> >
> > ✅ `(Adapted from the ["Grading" section](https://example.edu/cs103/syllabus#grading) of the CS 103 syllabus.)`
>
> The second version takes the reader straight to the section it names.

When you link to a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), figure, or section in another online document, write the item’s name. Do not type its number. A tool such as [Quarto](https://quarto.org/) numbers these items by their order in the document. When the document’s author adds, moves, or removes an item, the number of the item that you cite can change. Your sentence keeps the old number. A link checker reports no error if the link still opens the right item. If the item has no name, say what the item states or shows.

A name also helps a reader who meets a broken link, because the reader can search for the name.

A number is safe in two cases:

- **The source is a fixed version.** Examples are a published paper and one edition of a book. The numbers in a fixed version do not change, so cite the source with the number as a locator, such as `Theorem 2.1`. If you need a number from a document that can change, link a saved version of the document, such as a tagged release or an archived copy.
- **The item is in the document that you are writing.** Use a cross-reference, such as `@thm-log-prod`. Quarto then prints the current number each time it builds the document.

For an item on another page of your own website, link to the item’s anchor and write the item’s name.

On the lab’s notes sites, a reference such as `@mds:thm-log-prod` links to an item on another site and prints a label such as “Theorem 3 in Exponentials and Logarithms (Math for Data Science)”. You do not type that number. A filter that these sites add to Quarto looks up the number when your site is built, so the number can be out of date until your next build. To avoid an out-of-date number, type the name as the link text, as in `[logarithm of a product](@mds:thm-log-prod)`.

> **NOTE:**
>
> **Example 22 (Naming a theorem in another set of notes)**  
>
> The documentation of the [serocalculator](https://ucd-serg.github.io/serocalculator/) R package [once cited a theorem](https://github.com/Morrison-Lab/ai-config/blob/main/shared/writing/citations.md#cite-an-external-result-by-name-never-by-its-rendered-number) in the [Regression Models for Epidemiology](https://morrison-lab.github.io/rme/) notes as “Theorem 15”. A sentence that uses the theorem can cite it by number or by name:
>
> > ❌ By [Theorem 15](https://morrison-lab.github.io/mds/algebra-exponentials.html#thm-log-prod), the logarithm of 6 is the sum of the logarithms of 2 and 3.
> >
> > ✅ By the [logarithm of a product](https://morrison-lab.github.io/mds/algebra-exponentials.html#thm-log-prod) theorem, the logarithm of 6 is the sum of the logarithms of 2 and 3.
>
> The theorem later moved to the [Math for Data Science](https://morrison-lab.github.io/mds/) notes, which gave the theorem a new address and a new number. The links in both versions open the theorem at the new address. On 2026-12-25 the theorem was Theorem 3 on its new page, and that page had no Theorem 15. The theorem’s title on the new page was “Logarithm of a product”, so a reader who knew only the name could still find the theorem.

## 2.3 Number bracketed citations

On the lab’s notes sites, a bracketed citation, `[@key]`, prints as a number, such as \[1\] or \[1, p. 5\]. An in-text citation, `@key`, prints the author name and the number, such as “Hastie et al. \[2\]”. Write `[@key]` when the source supports a claim, and `@key` when the author is the subject of the sentence. Never start a sentence or a list item with a bare `@key` unless the author is its subject. The author list becomes the subject, so a list of such items prints the same author name, such as “Wikipedia contributors \[3\]”, again and again. Write the description first, and end the sentence with the bracketed `[@key]`. The sites get this from the shared citation style and filter in [Morrison-Lab/macros](https://github.com/Morrison-Lab/macros/blob/main/citations/README.md).

## 2.4 Let the citation name the source

Keep a citation short, and let its markup print what it can. An in-text citation, `@key`, prints the author names, so do not also type them in the sentence around it, and do not add “a figure in” or “the book by” to point to the source. To point to a part of the source, put a locator in brackets after the key, such as `@key [Figure 6.7]` or `@key [p. 18]`.

> **NOTE:**
>
> **Example 23 (Citing the figure that a layout follows)**  
>
> > ❌ `The figure follows the layout of a figure in James et al. [@james2021islr2, Figure 6.7].`
> >
> > ✅ `The figure follows the layout of @james2021islr2 [Figure 6.7].`
>
> The first version types the author names by hand and adds “a figure in”, so it spends six words on what the citation already says. Typed names can drift from the bibliography entry, and an author-year style prints them twice. On the notes sites, the second version prints as “The figure follows the layout of James et al. \[2, Figure 6.7\].”

## 2.5 Place a citation right after the claim it supports

Place citations immediately after the claim or claims they support. A citation at the end of a sentence reads as support for the whole sentence, so when it supports only one claim in it, put it beside that claim. When one source supports every claim in a sentence, the end of the sentence is right after the claims.

> **NOTE:**
>
> **Example 24 (Placing a citation after a definition)**  
>
> > ❌ A *Poisson random variable* ([Wikipedia contributors 2026d](#ref-wikipedia_poisson_distribution)), or *Poisson count*, counts events in a fixed interval.
> >
> > ✅ A *Poisson random variable*, or *Poisson count*, counts events in a fixed interval ([Wikipedia contributors 2026d](#ref-wikipedia_poisson_distribution)).
>
> The article presents the definition, and the definition is the claim, so the citation follows the definition rather than interrupting it after the [term](../chapters/defining-terms.llms.md#def-term).

## 2.6 Cite a source once per passage

### 2.6.1 Cite once, at the claim

Cite a source once in each div or passage, at the claim it supports. A second citation of the same source in the same div adds a number that the reader must look up again and tells them nothing new. Cite again only when the second claim rests on a different part of the source, and then give a locator, such as `[@key, p. 5]`. The rule to cite a Wikipedia article once, where its [term](../chapters/defining-terms.llms.md#def-term) is defined, is a case of this one.

> **NOTE:**
>
> **Example 25 (Citing one source once in a definition)**  
>
> > ❌ A *Poisson random variable* counts events in a fixed interval ([Wikipedia contributors 2026d](#ref-wikipedia_poisson_distribution)). Source: Wikipedia contributors ([2026d](#ref-wikipedia_poisson_distribution)).
>
> > ✅ A *Poisson random variable* counts events in a fixed interval ([Wikipedia contributors 2026d](#ref-wikipedia_poisson_distribution)).
>
> Both versions credit the same article. The second one does it once, at the end of the sentence that the article supports.

### 2.6.2 Cite at the end of the sentence, not in a “Source:” line

When a citation only credits the source of a definition or a [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), put it at the end of the sentence that it supports, as `[@key]`. Do not move it to a separate `Source: @key.` line. The line restates what the citation already does, and it makes a reader ask why the source is credited twice.

> **NOTE:**
>
> **Example 26 (Crediting the source of a definition)**  
>
> > ❌ A *theorem* is a statement that has been proved. Source: Wikipedia contributors ([2026e](#ref-wikipedia_theorem)).
> >
> > ✅ A *theorem* is a statement that has been proved ([Wikipedia contributors 2026e](#ref-wikipedia_theorem)).
>
> Both versions credit the same article. The second one is shorter, and its citation sits beside the claim that the article supports.

This rule covers a citation that only credits a source. A page that adapts another course’s material still credits it in a collapsed “Source” callout, as the [Adapting another course’s material](../chapters/quoting-and-crediting.llms.md#adapting-another-courses-material) section asks.

### 2.6.3 Find the pages again after you split a cited sentence

A page range beside a sentence covers everything in that sentence. It does not say which part of the sentence is on which page. So when you split a cited sentence in two, or turn it into a list, the old page range may be wrong for each new part.

Open the source again, find each part, and give it its own pages. If two parts rest on the same page, cite it once, after the second part. Do not divide the old page range among the parts by guessing.

If the parts are the items of a list in the source, count the source’s items too. A bulleted list looks complete, so say when it leaves some of them out.

> **NOTE:**
>
> **Example 27 (Splitting a sentence about grid search)**  
>
> A draft covered two points in one sentence, cited to pages 282–283 of Bergstra and Bengio ([2012](#ref-bergstra2012random)). The writer splits the sentence:
>
> > ❌ The number of trials in a grid search grows exponentially with the number of hyperparameters (pp. 282–283). Grid search is simple to implement, and it is reliable when there are only one or two hyperparameters (pp. 282–283).
> >
> > ✅ The number of trials in a grid search grows exponentially with the number of hyperparameters (p. 282). Grid search is simple to implement, and it is reliable when there are only one or two hyperparameters (p. 283).
>
> The paper makes the first point on page 282 and the second on page 283. The ❌ version copies the old page range to both sentences, so the reader has to search two pages for each point.

## 2.7 Cite an alias directly

When a source uses another name for a defined [term](../chapters/defining-terms.llms.md#def-term), write the alias in bold and cite the source after it, as in `also called the **alias** [@key, section]`. The citation already says that the source uses the name, so do not add a sentence such as “The source uses that name”.

> ❌ `also called the **alias**. The cited textbook uses that name.`
>
> ✅ `also called the **alias** [@key, section]`

# 3 Keep citations and claims accurate

Check each citation before you share the text, and mark the claims that time can make false.

## 3.1 Best practices

To effectively support your claims:

1.  **Cite as you write**: Add citations immediately when making claims, rather than planning to “add references later”
2.  **Use citation management tools**: Zotero and Mendeley store your sources and format your citations, and BibTeX formats references for LaTeX, as the [Keep references in a reference manager](../chapters/writing-tools.llms.md#keep-references-in-a-manager) section explains
3.  **Check your citations**: Before submitting, verify that every citation supports its associated claim
4.  **Provide context**: Help readers understand why a source is relevant (for example, “Smith et al. (2020) demonstrated that…” rather than just “(Smith et al., 2020)”)
5.  **Balance primary and review sources**: Use primary sources for specific findings, reviews for general background
6.  **Stay current**: Supplement foundational older references with recent work showing the current state of knowledge
7.  **Cite diverse sources**: When possible, include work from different research groups and perspectives

## 3.2 Copy organization names from their source

When a bibliography entry names an organization, copy the name from the organization’s own page (its about page, README or footer) rather than expanding an acronym from memory.

## 3.3 Verify each bibliography entry

Check each detail of a bibliography entry against an official source. Look the work up through [Crossref search](https://search.crossref.org/) or its [REST API](https://api.crossref.org/), check the title, volume, issue and pages against the record, and add the DOI. Then open the DOI, and check that the title and the authors on the page match the entry. A DOI can open without an error and still belong to a different work. Check a constant in a cited theorem, such as the factors in an inequality, against a second free, official source, and say in the pull request what you checked against what.

## 3.4 Date a claim that can change

Some claims are true only for a while. The world can change and make the sentence false without anyone editing the sentence. Such claims include:

- what a software package, tool, or service does, supports, or sets by default;
- which version, release, or model is the latest;
- counts, prices, and who maintains or owns something;
- anything you checked by looking it up.

Give each such claim the date on which it was true, as in “as of 2026-07-24” or “(checked July 2026)”. A reader who meets the claim later can see how old it is and check it again before relying on it. An undated claim reads as a fact that will not change, so readers repeat it long after it has stopped being true.

Write the date itself, not a word relative to the time of writing, as [Give a date or a version instead of a time-relative word](../chapters/word-choice.llms.md#give-a-date-or-a-version-instead-of-a-time-relative-word) explains.

A claim that cannot change needs no date. A mathematical identity, a definition, a statement about a named version of a language or package, and the date of a past event stay true. A vendor’s distinction between two of its own features is not in this group: the vendor can merge or rename the features in any release.

> **NOTE:**
>
> **Example 28 (Dating a claim about a package)**  
>
> > ❌ The package is not on CRAN, so install it from GitHub.
> >
> > ✅ The package was not on CRAN as of 2026-03-01, so install it from GitHub.
>
> A reader months later cannot tell from the ❌ sentence whether it is still true. The ✅ sentence shows when it was checked, so the reader knows to look at CRAN before following the advice.

## 3.5 Common citation errors to avoid

- **Citation needed**: Making claims without any supporting citation or evidence
- **Vague attribution**: Using phrases like “studies have shown” or “some authors” without naming the studies or authors (see [Name the source of every attribution](#name-the-source))
- **Appeal to obviousness**: Using “obviously”, “clearly”, or “as everyone knows” in place of a [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation) or a citation (see the [Do not substitute flippancy for support](../chapters/supporting-claims.llms.md#do-not-substitute-flippancy-for-support) section)
- **Circular citation**: Citing a paper that doesn’t contain the claimed information but cites another paper that does (cite the original source)
- **Redundant citation**: Citing the same source more than once in one div or passage (see [Cite a source once per passage](#cite-once-per-passage))
- **Citation padding**: Adding citations that don’t actually support your claims just to appear well-referenced
- **Selective citation**: Only citing work that supports your position while ignoring contradictory evidence (see the [Show each side when sources disagree](#weigh-conflicting-sources) section)
- **Ghost authorship**: Failing to cite work that directly influenced your ideas

# 4 Examples

## 4.1 Poor (unsupported claim)

> Machine learning models often perform poorly on small datasets.

**Problem**: This claim is stated as fact without any support.

## 4.2 Better (citation provided)

> Machine learning models often perform poorly on small datasets ([Vapnik 1998](#ref-vapnik1998); [Hawkins 2004](#ref-hawkins2004)).

**Improvement**: The [citation](#def-citation)s point the reader to sources that give [evidence](#def-evidence) for the claim.

## 4.3 Best (citation with context)

> Machine learning models often perform poorly on small datasets. Vapnik (1998) showed that the generalization error of learning algorithms typically decreases as training set size increases, and Hawkins (2004) demonstrated that complex models are particularly prone to overfitting when trained on limited data ([Vapnik 1998](#ref-vapnik1998); [Hawkins 2004](#ref-hawkins2004)).

**Improvement**: The specific support each citation provides is explained.

## 4.4 Poor (irrelevant citation)

> Python is the most popular programming language for data science ([Knuth 1984](#ref-knuth84)).

**Problem**: Knuth’s 1984 paper on literate programming doesn’t address Python or data science.

## 4.5 Better (relevant citation)

> Python is the most popular programming language for data science ([Stack Overflow 2024](#ref-stackoverflow2024)).

**Improvement**: The citation is to a current survey of programming language usage.

# 5 Conclusion

Supporting claims with appropriate citations and evidence is not optional—it is essential to scientific communication. It allows readers to verify your claims, understand the foundation of your arguments, and locate resources for further learning. Always ask yourself: “How does my reader know this is true?” If your text does not answer that question, add a citation or present direct evidence.

Back to top

## References

Bender, Ralf, and Stefan Lange. 2001. “Adjusting for Multiple Testing—When and How?” *Journal of Clinical Epidemiology* 54 (4): 343–49. <https://doi.org/10.1016/S0895-4356(00)00314-0>.

Bergstra, James, and Yoshua Bengio. 2012. “Random Search for Hyper-Parameter Optimization.” *Journal of Machine Learning Research* 13: 281–305. <https://www.jmlr.org/papers/v13/bergstra12a.html>.

Boykoff, Maxwell T., and Jules M. Boykoff. 2004. “Balance as Bias: Global Warming and the US Prestige Press.” *Global Environmental Change* 14 (2): 125–36. <https://doi.org/10.1016/j.gloenvcha.2003.10.001>.

Duyx, Bram, Miriam J. E. Urlings, Gerard M. H. Swaen, Lex M. Bouter, and Maurice P. Zeegers. 2017. “Scientific Citations Favor Positive Results: A Systematic Review and Meta-Analysis.” *Journal of Clinical Epidemiology* 88: 92–101. <https://doi.org/10.1016/j.jclinepi.2017.06.002>.

Hawkins, Douglas M. 2004. “The Problem of Overfitting.” *Journal of Chemical Information and Computer Sciences* 44 (1): 1–12. <https://doi.org/10.1021/ci0342472>.

James, Gareth, Daniela Witten, Trevor Hastie, and Robert Tibshirani. 2021. *An Introduction to Statistical Learning: With Applications in r*. 2nd ed. Springer. <https://doi.org/10.1007/978-1-0716-1418-1>.

Jergas, Hannah, and Christopher Baethge. 2015. “Quotation Accuracy in Medical Journal Articles—a Systematic Review and Meta-Analysis.” *PeerJ* 3: e1364. <https://doi.org/10.7717/peerj.1364>.

Knuth, Donald E. 1984. “Literate Programming.” *Comput. J.* (USA) 27 (2): 97–111. <https://doi.org/10.1093/comjnl/27.2.97>.

Kühberger, Anton, Daniel Streit, and Thomas Scherndl. 2022. “Self-Correction in Science: The Effect of Retraction on the Frequency of Citations.” *PLOS ONE* 17 (12): e0277814. <https://doi.org/10.1371/journal.pone.0277814>.

Nuijten, Michèle B., Chris H. J. Hartgerink, Marcel A. L. M. van Assen, Sacha Epskamp, and Jelte M. Wicherts. 2016. “The Prevalence of Statistical Reporting Errors in Psychology (1985–2013).” *Behavior Research Methods* 48 (4): 1205–26. <https://doi.org/10.3758/s13428-015-0664-2>.

Rothman, Kenneth J. 1990. “No Adjustments Are Needed for Multiple Comparisons.” *Epidemiology* 1 (1): 43–46. <https://doi.org/10.1097/00001648-199001000-00010>.

Stack Overflow. 2024. *Stack Overflow Developer Survey 2024*. <https://survey.stackoverflow.co/2024/>.

Vapnik, Vladimir N. 1998. *Statistical Learning Theory*. Wiley. <https://www.wiley.com/en-us/Statistical+Learning+Theory-p-9780471030034>.

Wikipedia contributors. 2026a. *Citation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Citation>.

Wikipedia contributors. 2026b. *Evidence — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Evidence>.

Wikipedia contributors. 2026c. *Hedge (Linguistics) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Hedge_(linguistics)>.

Wikipedia contributors. 2026d. *Poisson Distribution — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Poisson_distribution>.

Wikipedia contributors. 2026e. *Theorem — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Theorem#Terminology>.

Wiktionary contributors. 2026a. *Citation — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/citation>.

Wiktionary contributors. 2026b. *Evidence — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/evidence>.

Wiktionary contributors. 2026c. *Hedge — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/hedge>.
