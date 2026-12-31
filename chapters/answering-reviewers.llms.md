# Answering reviewers

Code

Published

Last modified: 2026-12-31 13:33:13 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

When a journal asks for a revision, you return the revised manuscript with a response to the reviewers. The editor and the reviewers use the response to check whether the revision answers the reviews. So write a response that they can check without searching the manuscript. The rules in this chapter come from William Noble’s “Ten simple rules for writing a response to reviewers” ([Noble 2017](#ref-noble2017ten)), and the example is ours. The [Writing a peer review](../chapters/peer-reviews.llms.md) chapter covers the reviewer’s side. The [Correcting a published paper](../chapters/published-corrections.llms.md) chapter covers an error that you find after publication.

# 1 Lay out the response

- **Start with an overview.** Summarize the main changes, and name the concerns that several reviewers raised.
- **Copy every comment in full.** Put your answer directly under it.
- **Give the comments, your answers, and the quoted manuscript text different styles.** Explain the styles at the start.

# 2 Answer each request

- **Leave no request unanswered.** When one comment makes two requests, split it and answer each one.
- **Open with the answer.** Write “Yes”, “No”, or “We agree”, and then explain.
- **Quote the new text.** If you give line numbers, say whether they refer to the original or the revised manuscript.
- **Say which text is new.** The answer “The Methods section discusses the missing data” does not say whether you added that discussion.

> **NOTE:**
>
> **Example 1 (Answering a question about notation)**  
>
> The numbers below come from R’s [`ToothGrowth` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ToothGrowth.html), and the exchange is made up. A reviewer writes, “What does ± 1.0 mean in the first sentence of the Results?”
>
> > ❌ We thank the reviewer, and we have clarified the sentence.
> >
> > ✅ The number 1.0 was the standard error of the mean, and we agree that the sentence did not say so. We now report the [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) instead. The revised sentence reads, “The mean (SD) cell length was 18.8 (7.6).”
>
> The ❌ version sends the reader to look for the change. The ✅ version answers the question, says what changed, and quotes the new sentence.

# 3 Decide what to change

- **Treat a misreading as a problem with the text.** Another reader may misread the sentence in the same way, so revise it even when you believe that it was clear.
- **Run an analysis that a reviewer asks for** when it is feasible. Report the outcome in the response and in the paper, and say in the paper that a reviewer asked for the analysis, because you did not plan it. If it does not fit in the main text, put it in the supplement.
- **Say so when you disagree or decline a request.** Give your reason in the response, such as that the request goes beyond the scope of the paper. You can offer to make the change if the editor wants it.
- **Stay polite to every reviewer.** If you suspect that a reviewer is biased, write to the editor separately.
- **Write twice when you are angry.** Keep the first draft of the response to yourself, and write the version that you send on a later day.

Back to top

## References

Noble, William Stafford. 2017. “Ten Simple Rules for Writing a Response to Reviewers.” *PLOS Computational Biology* 13 (10): e1005730. <https://doi.org/10.1371/journal.pcbi.1005730>.
