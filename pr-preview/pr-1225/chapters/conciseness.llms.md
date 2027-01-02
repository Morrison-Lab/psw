# Conciseness

Code

Published

Last modified: 2027-01-02 04:21:27 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. Anthropic’s AI model Claude drafted later revisions and additions. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

> **NOTE:**
>
> **Definition 1 (Conciseness, concision)**  
>
> **Conciseness**, or **concision**, is the quality of a text that tells its reader what they need to know, and that cannot be shortened without losing part of that information or making it harder to understand ([Wiktionary contributors 2026a](#ref-wiktionary_conciseness), [2026b](#ref-wiktionary_concision); [Wikipedia contributors 2026a](#ref-wikipedia_concision)).

> **NOTE:**
>
> **Example 1 (A concise sentence)**  
>
> “We tested whether smoking is associated with lung cancer” shows [conciseness](#def-conciseness). Cutting “with lung cancer” would lose the name of the disease. Rewriting the sentence as “We ran a smoking lung cancer association test” would save a word, but a [noun string](../chapters/inclusive-writing.llms.md#rewrite-noun-strings-and-hidden-verbs) is harder to understand.

> **NOTE:**
>
> **Example 2 (A short sentence that is not concise)**  
>
> “We tested for an association” is short, but the sentence lacks [conciseness](#def-conciseness). The reader needs to know which two variables might be associated, and the sentence does not name them.

This book usually calls the quality [conciseness](#def-conciseness), not “concision”.

Every word should serve a purpose. Eliminate redundancy and verbosity. When you can express an idea in fewer words without losing meaning, do so.

# 1 Common ways to improve conciseness

- Remove redundant phrases
  - “in order to” → “to”
  - “due to the fact that” → “because”
  - “at this point in time” → “now”
  - “a large number of” → “many”
- Use the active voice (see [Write in the active voice](#write-in-the-active-voice))
  - “The experiment was conducted by the researchers” → “The researchers conducted the experiment”
- Eliminate unnecessary qualifiers
  - “very”, “really”, “quite” often add little meaning
- Replace wordy phrases with single words
  - “make a decision” → “decide”
  - “give consideration to” → “consider”
  - “is able to” → “can”
  - “the standardization of each feature” → “standardizing each feature” (see the [Rewrite noun strings and hidden verbs](../chapters/inclusive-writing.llms.md#rewrite-noun-strings-and-hidden-verbs) section)

Remember: [concise](#def-conciseness) writing is not about making every sentence as short as possible, but about removing words that do not contribute to meaning or clarity. Keep a clause or a technical [term](../chapters/defining-terms.llms.md#def-term) when removing it would lose meaning or precision, and never replace an honest [hedge](../chapters/citations-evidence.llms.md#def-hedge) with false confidence.

# 2 Cut what adds nothing

A word, a sentence, or a disclaimer belongs in the text only when the reader would miss it.

## 2.1 Make every word tell

Strunk’s rule 13 states the principle: “Vigorous writing is concise. A sentence should contain no unnecessary words, a paragraph no unnecessary sentences, for the same reason that a drawing should have no unnecessary lines and a machine no unnecessary parts.” He adds that this “requires not that the writer make all his sentences short, or that he avoid all detail and treat his subjects only in outline, but that he make every word tell” ([Strunk 1920](#ref-strunk1920elements), rule 13).

Strunk’s examples of expressions that waste words:

- “the question as to whether” → “whether”
- “used for fuel purposes” → “used for fuel”
- “in a hasty manner” → “hastily”
- “owing to the fact that” → “since” (but write “because” when the sentence could also state a time, as the [Replace “since”, “as”, or “while” when it has two readings](../chapters/word-choice.llms.md#since-as-while) section explains)
- “the fact that he had not succeeded” → “his failure”
- “His brother, who is a member of the same firm” → “His brother, a member of the same firm”

The same rule applies to statistical writing: “We conducted an analysis of the data to determine whether there is an association between smoking and lung cancer” becomes “We tested whether smoking is associated with lung cancer”.

The rule covers sentences as well as words. An interesting aside that does not serve the point costs the reader more than space. In experiments on a science lesson, adding such *seductive details* reduced what students recalled of the main explanation and how well they applied it to new problems ([Harp and Mayer 1998](#ref-harp1998)).

## 2.2 Do not rule out readings no reader would make

A definition says what a [term](../chapters/defining-terms.llms.md#def-term) means. It does not need to list the things the term does not mean, unless a reader is likely to confuse the two. A disclaimer against a reading nobody would make costs the reader a sentence and can plant the confusion it was meant to prevent.

> **NOTE:**
>
> **Example 3 (Dropping a needless disclaimer)**  
>
> > ❌ In this manuscript, TTE means target trial emulation. It does not mean effect of treatment on the treated.
> >
> > ✅ In this manuscript, TTE means target trial emulation.
>
> In causal inference, the average effect of treatment on the treated is usually abbreviated ATT, so a reader is unlikely to read “TTE” that way. The second sentence introduces a meaning that the reader would not otherwise have considered.

Keep a disclaimer when the confusion is real. For example, if “CI” could mean confidence interval or cumulative incidence in the same paper, say which one you mean each time.

A contrast you keep must not be a straw man. Say who holds the confusing reading, and cite a source that shows it, so the reader sees why the alternative needs ruling out. A bare “not X” leaves the reader to guess whether anyone reads the term as X. If you cannot find a source or a reader who holds the reading, the contrast fails the test above, so remove it.

> **NOTE:**
>
> **Example 4 (Explaining the contrast, or dropping it)**  
>
> > ❌ Statistics uses “predictor” for a feature, not for a model.
> >
> > ✅ Statistics uses “predictor” for a feature. Some machine learning texts use the same word for a fitted prediction function: Hastie, Tibshirani and Friedman call the averaged forest function “the random forest (regression) predictor” ([Hastie et al. 2009](#ref-hastie2009esl), equation 15.2). In these notes, “predictor” always means a feature.
>
> The first version rules out a reading without saying that anyone holds it. The second shows that the reading exists, with a source, and says which meaning the text uses. If no text used the word that way, the right revision would be to delete the clause “not for a model”.

The same test applies to explanations: explain what your intended readers do not already know, and leave out what they do. A methods section for statisticians does not need to define a p-value; a report for clinicians might.

## 2.3 Do not overexplain

Say what the reader needs, and stop. Cut a qualifier, a restatement or a reason that the words before it already imply.

> **NOTE:**
>
> **Example 5 (Cutting a clause the term already implies)**  
>
> > ❌ Estimated mean: the estimated value of the mean, whether or not it is a mean of an outcome.
> >
> > ✅ Estimated mean: the estimated value of the mean.
>
> The first version adds a clause that “the mean” already covers. The second is complete.

A sentence that announces what a page covers is overexplaining too, when the page’s title, headings, and first content already show it (Ezra, 2026-11-24).

> **NOTE:**
>
> **Example 6 (Cutting a sentence that announces a page’s scope)**  
>
> > ❌ This page treats one input; the additive models page treats several. The examples on this page fit the wages of workers against their ages.
> >
> > ✅ *(Cut.)*
>
> The ❌ lines come from a splines page whose list of methods, in the paragraph before them, already says that additive models handle several inputs, and whose next block is the wage dataset.

## 2.4 Let a self-describing link stand alone

A URL often shows the name of what it points to and where that thing lives. When it does, do not also spell out that name or host around the link. The reader would read the same facts twice.

> **NOTE:**
>
> **Example 7 (Dropping prose that repeats a URL)**  
>
> > ❌ For an example, see my public notes site Morrison-Lab/sds on GitHub (<https://github.com/Morrison-Lab/sds>).
> >
> > ✅ For an example, see <https://github.com/Morrison-Lab/sds>.
>
> The URL already says that the site is on GitHub and that the repository is `Morrison-Lab/sds`.

Keep a descriptive label when the URL does not show what it points to, such as a DOI or a shortened link.

# 3 Build sentences that read in one pass

The order and the shape of a sentence decide how much the reader has to hold in mind.

## 3.1 Write in the active voice

Use the [active voice](../chapters/defining-terms.llms.md#def-active-voice) unless you have a specific reason to use the passive. An active sentence names who did what, and it is usually shorter. A passive sentence can hide the actor, and the reader then has to guess who made the choice.

Choose the actor by who did the work:

- Use “I” for what the author did, such as a choice the author made or a step in the author’s analysis. With several authors, use “we”.
- Use “we” when the author and the reader work through an argument together, as in “we now compute the gradient”.

> ❌ The minimum was found exactly, and the model was chosen by eye.
>
> ✅ We found the minimum exactly, and we chose the model by eye. (The author and reader work through the example together.)
>
> ✅ I chose the model by eye, because the study had five points. (A single author reports a choice.)

Passive voice is the right choice in a few cases:

- The actor is unknown or does not matter, as in “The samples were contaminated.”
- The receiver of the action is the topic of the paragraph, and the sentence is easier to follow with it as the subject.
- The actor would be a vague “someone” or “one”, and no real person or group acts.

When none of these applies, rewrite the sentence with an active verb. Also [rewrite hidden verbs](../chapters/inclusive-writing.llms.md#rewrite-noun-strings-and-hidden-verbs), as in “the decomposition of the matrix” → “decomposing the matrix”.

## 3.2 Lead with the subject

Start a sentence with its subject, not a dependent clause or a fronted phrase. A leading clause makes the reader hold a condition before knowing what it conditions.

> ❌ When the sample size grows, the estimate becomes more precise.
>
> ✅ The estimate becomes more precise as the sample size grows.

A fronted phrase delays the subject in the same way. Move a phrase such as “in technical writing” or “in this study” after the noun it limits, unless it sets a scope that the whole paragraph depends on.

> ❌ In technical writing, a common cause of garden-path sentences is a missing *that*.
>
> ✅ A common cause of garden-path sentences in technical writing is a missing *that*.

Make the person or the object that acts the subject of the sentence, not a whole clause such as “whether the test passed” or “that the model overfits”. A clause as the subject makes the reader hold it until the verb arrives to say what the clause is for. It also tends to drop the actor: the sentence reports that a question is open and does not say who could close it. Move the clause after the verb, and name the actor as the subject.

> ❌ Whether the earlier findings are still open is not settled by this review.
>
> ✅ This review does not check whether the earlier findings are still open.
>
> ✅ The earlier findings on lines 12 and 40 are fixed. The finding on line 75 is still open.

The second ✅ pair answers the question instead of reporting that it is open. Prefer that form whenever the writer can settle the question, as the [Settle each question you raise](../chapters/software-text.llms.md#settle-each-question-you-raise) section explains.

A clause that sets a condition and ends in a comma, as in “Whether or not the test passes, we merge on Friday”, is not the subject. The first rule of this section covers that case.

## 3.3 Put the emphatic words at the end

The end of a sentence is the position the reader remembers. Strunk states the rule as “Place the emphatic words of a sentence at the end” ([Strunk 1920](#ref-strunk1920elements), rule 18). Put the claim you want the reader to keep last, and put the qualifications, the citation and the filler before it. Gopen and Swan call the end of a sentence its *stress position* ([Gopen and Swan 1990](#ref-gopen1990)).

> ❌ The estimate becomes more precise as the sample size grows, in general.
>
> ✅ In general, the estimate becomes more precise as the sample size grows.

## 3.4 Start a sentence from what the reader already knows

Open each sentence with information that the reader already has, and end it with the new information. Readers connect a sentence to the text before it through its opening words. They understand a sentence faster when its known part clearly matches something already said ([Haviland and Clark 1974](#ref-haviland1974)). Gopen and Swan call the start of a sentence its *topic position*, and they advise putting the old information there and the new information in the stress position ([Gopen and Swan 1990](#ref-gopen1990)). A sentence that opens with a new idea makes the reader hold that idea until the words that connect it to the previous sentence arrive.

> ❌ The lasso sets some coefficients exactly to zero. Variable selection is the name for removing predictors from a model in this way.
>
> ✅ The lasso sets some coefficients exactly to zero. Setting a coefficient to zero removes its predictor from the model, so the lasso also selects variables.

In the ✅ version, the second sentence opens with the idea that the first sentence ended on, and ends with the new idea, variable selection. The subject of a sentence usually carries the known information, so this rule and [Lead with the subject](#lead-with-the-subject) work together. The new information is usually also the part to emphasize, so [Put the emphatic words at the end](#put-the-emphatic-words-at-the-end) applies too.

A sentence that shares no known information with the text before it is a *non sequitur* (“it does not follow”): the reader cannot tell why it is there, and reads it as a change of subject or as a stray remark. Either connect it, by opening with the idea it follows from, or move it to the passage it belongs to.

> ❌ Please say whether you used an AI tool, and name it, on each homework. Naming the tool is a request, not a graded rule. I have used AI tools to help prepare some of the course materials.
>
> ✅ Please say whether you used an AI tool, and name it, on each homework. Naming the tool is a request, not a graded rule. I disclose my own use too: I have used AI tools to help prepare some of the course materials.

In the ❌ version, the third sentence turns from the student to the instructor with no link, so it reads as an aside. The ✅ version opens with the idea it shares with the request before it, disclosure.

## 3.5 Express coordinate ideas in parallel form

Items that play the same role in a sentence or a list take the same grammatical form. Strunk calls this parallel construction, and states the rule as “Express co-ordinate ideas in similar form” ([Strunk 1920](#ref-strunk1920elements), rule 15). [Put lists in bullet points](#put-lists-in-bullet-points) applies the rule to the items of a list. The rule also holds inside one sentence, where a series joins verbs, noun phrases or adjectives and each item should be the same kind of phrase.

> ❌ The model is fast, accurate and has been validated.
>
> ✅ The model is fast, accurate and validated.

## 3.6 Limit complex sentence structures

A sentence with several nested dependent clauses forces the reader to hold each unfinished clause in mind until the sentence finally resolves. Compound sentences joined by coordinating conjunctions (*and*, *but*, *or*) are usually fine, and an occasional dependent clause is fine too; the problem is piling several of them into a single sentence.

When a sentence becomes hard to follow, split it into shorter sentences, each carrying one main idea.

> **NOTE:**
>
> **Example 8 (Splitting an over-nested sentence)**  
>
> > ❌ Because the assay, which we had validated the previous year using samples that were collected before the outbreak began, produced results that, although noisy, were consistent with prior reports, we proceeded with the analysis.
> >
> > ✅ We had validated the assay the previous year, using samples collected before the outbreak began. Its results were noisy but consistent with prior reports, so we proceeded with the analysis.
>
> The revised version breaks one deeply nested sentence into two and restores the natural chronological order (validation, then results, then decision), so the reader can absorb each idea before moving on.

## 3.7 Do not interrupt a clause with an aside

Do not put an aside between parts of a clause that belong together, whether the aside sits in parentheses or between commas. The reader has to hold the unfinished clause open until the aside ends. The parts that belong together include:

- a subject and its verb;
- a verb and its object;
- two clauses joined by *and* or *so*.

Give the aside a sentence of its own, or move it after the clause it explains.

> ❌ The estimator, which assumes the errors are independent, is biased for these data.
>
> ✅ The estimator is biased for these data, because it assumes the errors are independent.

The rule also covers an [appositive](../chapters/grammar.llms.md#appositive-fronting) that renames the subject and stands between the subject and its verb.

> ❌ The control group, the 52 patients who received the placebo, reported more headaches than the treatment group.
>
> ✅ The control group consisted of the 52 patients who received the placebo. This group reported more headaches than the treatment group.

A long aside widens the gap further.

> ❌ The model has no minimizer (its second derivative is negative, so it decreases without limit as the step grows) and the theorem does not apply.
>
> ✅ The theorem does not apply, because it requires a positive second derivative. Instead, the model decreases without limit as the step grows, so it has no minimizer.

A short aside that only points to a source, such as “(Figure 2)”, can stay where it is.

# 4 Keep the topic in view

The reader came for the topic, so mention the document or its writer only where a sentence needs it.

## 4.1 Write about the ideas, not the document

A sentence about which part of the document holds a definition adds no content. State the idea and link the [term](../chapters/defining-terms.llms.md#def-term), as [Talk about the ideas, not the notes](../chapters/teaching.llms.md#talk-about-the-ideas-not-the-notes) explains. The ✅ example below omits the link only because this guide has no page for the term.

> ❌ The statistics notes define the training error as the average loss on the fitted data.
>
> ✅ The training error is the average loss on the data used to fit the model.

## 4.2 Write about the subject, not about the text

Some sentences describe the document instead of its subject. They do one of these things:

- announce that a point is coming;
- rank a point;
- comment on how a point changes what follows;
- describe the quoted or listed material before giving it, such as its length or quality.

Each one makes the reader read a sentence before reaching the content it promises. State the content directly. [Rhetorical reflexes](../chapters/avoid-cliches.llms.md#rhetorical-reflexes) lists related signpost phrases, such as “it is worth noting that”.

> **NOTE:**
>
> **Example 9 (Replacing a sentence about the text)**  
>
> > ❌ One trap worth naming: the sample excludes people who moved.
> >
> > ✅ The sample excludes people who moved.
> >
> > ❌ The most important point is that the survey was voluntary.
> >
> > ✅ The survey was voluntary.
> >
> > ❌ One documented detail changes how the rest of this section reads: the survey was voluntary.
> >
> > ✅ The survey was voluntary, so the estimates apply only to people who chose to respond.
>
> In the third pair, the rewrite states what the detail changes instead of saying that it changes something.
>
> > ❌ Its general principles are short enough to quote:
> >
> > - Contribute to society and to human well-being
> > - Avoid harm
> >
> > ✅ Its general principles include:
> >
> > - Contribute to society and to human well-being
> > - Avoid harm
>
> In the last pair, “short enough to quote” praises the list’s length, and the reader sees the length at once. The rewrite names the list and gives it.

A block that only points somewhere else says nothing about its subject. A remark whose whole body is “(see Figure 1)” makes the reader look at the figure without learning what to look for.

To test a remark, a callout, or a section, delete its pointers, such as “see Figure 1” or “details are in Section 4”. If no statement about the subject is left, use one of these two fixes:

- say what the reader should learn from the target, and cite the target in that statement;
- delete the block, and link the target from the phrase that names it (see the [Link the words, not a trailing citation](../chapters/citations-evidence.llms.md#link-the-words) section).

The test does not apply to a block whose purpose is to point:

- a list of further readings or a note that links a video;
- a source credit;
- a hint that sends students to the sections an exercise uses.

A caption has a stricter rule, in the [Scientific figures](../chapters/figures-and-tables.llms.md#sec-scientific-figures) section: its first sentence says what the figure or table shows.

> **NOTE:**
>
> **Example 10 (Replacing blocks that only point elsewhere)**  
>
> [A figure in the pds notes](https://morrison-lab.github.io/pds/distributions.html#fig-pois-pmf) graphs the probabilities of several [Poisson distribution](https://morrison-lab.github.io/pds/distributions.html#def-poisson)s, with one panel for each mean. Compare two versions of a remark beside that figure:
>
> > ❌ **Remark.** (see Figure 1)
> >
> > ✅ **Remark.** As the mean of a Poisson distribution grows, its probabilities spread over more counts and become more symmetric around the mean (Figure 1).
>
> The rewrite says what the figure shows, so the reader knows what to compare across its panels.
>
> > ❌ We filled in the missing blood pressures by multiple imputation.
> >
> > **Note.** See Wikipedia’s section on multiple imputation for details.
> >
> > ✅ We filled in the missing blood pressures by [multiple imputation](https://en.wikipedia.org/wiki/Imputation_(statistics)#Multiple_imputation).
>
> The note had nothing to add, so the rewrite deletes it and links the target from the phrase that names it.

## 4.3 Keep the writer out of the way

Mention yourself only where a sentence needs an actor, such as a request, an offer, or a decision you made. Elsewhere, make the subject of the sentence the thing the reader cares about. Extra references to the writer turn attention from the content to the person.

> **NOTE:**
>
> **Example 11 (Moving the focus from the writer to the subject)**  
>
> > ❌ I tested this in a small private project, and I found that CI works well.
> >
> > ✅ CI works well in a small private test project.
> >
> > ❌ My build and review tools run on cloud services.
> >
> > ✅ The build and review tools run on cloud services.
>
> A request still needs its actor: “Could the space be increased, or would you allow me to register my own runner?” keeps “me” because the request is about the writer’s runner.

# 5 Choose the plainest form

The plainest form that carries the full meaning asks the least of the reader.

## 5.1 Avoid double negatives

A double negative states a claim by denying its opposite, as in these phrases:

- “not uncommon”
- “not unlikely”
- “not inconsistent with”

The reader has to cancel the two negatives to recover the claim, and the result is often vaguer than the writer intended. State the claim directly. If you mean something weaker than the direct claim, say what the weaker claim is.

A single negative is fine. “We did not reject the null hypothesis” denies one thing, and it is the standard wording for a test result.

> **NOTE:**
>
> **Example 12 (Stating a claim directly)**  
>
> > ❌ The association was not inconsistent with a dose-response relationship.
> >
> > ✅ The association was consistent with a dose-response relationship.
> >
> > ✅ The data do not rule out a dose-response relationship, but they do not support one either.
>
> Writers usually choose “not inconsistent with” to [hedge](../chapters/citations-evidence.llms.md#def-hedge) “consistent with”. The first rewrite drops the hedge; the second says what the hedge was for. Choose the one you mean.

## 5.2 State a two-way outcome as two cases

When something has two possible outcomes, state each outcome with its condition (Ezra, 2026-12-30). “Otherwise” can stand for the second condition. Do not name the two outcomes together and then name a test that decides between them. The reader then has to work out which answer to the test gives which outcome.

> **NOTE:**
>
> **Example 13 (Defining a label with two values)**  
>
> > ❌ A car’s label is “high” or “low” by whether its mileage is above the median.
> >
> > ✅ A car’s label is “high” if its mileage is above the median, and “low” otherwise.
>
> The ❌ version never says which cars are “high”. The ✅ version says so, and it also says that a car whose mileage equals the median is “low”.

## 5.3 Put lists in bullet points

A list of three or more phrases, written inline and separated by commas, makes the reader count commas to find where each item ends. Write it as a bullet list instead, introduced by a sentence ending in a colon. Use a numbered list when the items are steps done in order.

A run of parallel sentences is a list too, even with only two items. The common case is a set of resources, such as videos or readings, where each sentence names one resource and links to it. Put each sentence in its own bullet, so the reader sees how many resources there are and where each one starts.

A series introduced by a colon is a list too, even with only two items, when the items hold math or links. Write each item as a bullet, and display any equation the reader must remember (see [Example 19](#exm-colon-series)).

A case analysis is a parallel run too. Write one bullet per case, and begin each with a bold label that names the case.

Say whether a list is exhaustive or exemplary. Ezra Morrison stated the rule on 2026-11-04:

> always specify whether a list is exhaustive (with a lead-in like “X consists of the following categories:”) versus exemplary (lead in with “for example:”, “including:”, end with “etc”, or similar).

Without a marker, the reader cannot tell whether an item left off the list is missing from the topic or only from the list (see [Example 20](#exm-exhaustive-exemplary)).

Bullet lists matter most on slides, where a reader scans a list rather than reading it as a sentence. The rule is one case of a broader preference for more structure: when content has a shape, show that shape in the markup.

Put a step that must come first above the list, not below it. A reader works down a list in the order it is written, so a prerequisite placed after the last item is read after the steps it gates are done (see [Example 17](#exm-prerequisite-before-list)). The same holds when you relay someone else’s steps: their order follows how they learned the facts, so reorder the steps for the reader who will use them.

A few mechanics to keep in mind when writing a bullet list:

- Keep the items grammatically parallel, so each one completes the introducing sentence the same way.
- Leave a blank line before the list; without it, Markdown reads the list as part of the paragraph above.
- Keep a short series of single words inline, such as “R, Julia, or Python”.

> **NOTE:**
>
> **Example 14 (Turning an inline list into bullet points)**  
>
> > ❌ Machine learning combines data to learn from, statistics to say what a finite sample of data supports, and optimization to find the model that fits the data best.
> >
> > ✅ Machine learning combines three components:
> >
> > - data to learn from;
> > - statistics to say what a finite sample of data supports;
> > - optimization to find the model that fits the data best.
>
> The revised version puts each component on its own line, so the reader sees at a glance that there are three.

> **NOTE:**
>
> **Example 15 (Turning a run of resource sentences into bullet points)**  
>
> > ❌ Hastie and Tibshirani [extend least squares to several predictors](https://www.youtube.com/watch?v=o9hoLdylWKo). Starmer explains [multiple regression](https://www.youtube.com/watch?v=zITIFTsivN8).
> >
> > ✅ Videos:
> >
> > - Hastie and Tibshirani [extend least squares to several predictors](https://www.youtube.com/watch?v=o9hoLdylWKo).
> > - Starmer explains [multiple regression](https://www.youtube.com/watch?v=zITIFTsivN8).
>
> For the video notes this example comes from, see the DATA 571 chapter on [linear regression](https://morrison-lab.github.io/lds/chapters/linear-regression.html). Each bullet holds one video, so the reader can pick one without parsing the paragraph.

> **NOTE:**
>
> **Example 16 (Turning inline steps into a numbered list)**  
>
> > ❌ k-means starts with $k$ group centers, assigns each point to its nearest center, moves each center to the mean of its points, and repeats until the assignments stop changing.
> >
> > ✅ k-means starts with $k$ group centers and repeats two steps until the assignments stop changing:
> >
> > 1.  assign each point to its nearest center;
> > 2.  move each center to the mean of its points.
>
> The numbers show the order of the steps, and the loop condition moves into the introducing sentence.

> **NOTE:**
>
> **Example 17 (Putting a prerequisite above the steps it gates)**  
>
> > ❌ To reproduce the analysis:
> >
> > 1.  read the data with `read_csv()`;
> > 2.  fit the model with `lm()`;
> > 3.  print the model summary.
> >
> > Before step 1, run `renv::restore()` to install the package versions the analysis used.
> >
> > ✅ Run `renv::restore()` to install the package versions the analysis used. Then reproduce the analysis:
> >
> > 1.  read the data with `read_csv()`;
> > 2.  fit the model with `lm()`;
> > 3.  print the model summary.
>
> In the ❌ version, a reader who follows the list in order reaches the instruction to install the packages after reading all three steps. In the ✅ version, the prerequisite comes first, and the list holds only the steps that follow from it.

> **NOTE:**
>
> **Example 18 (Turning a paragraph of cases into bullet points)**  
>
> > ❌ At $z = 0$ the slope is $\dexpitf{0} = 1/4$. At $z = 2$ it is $\dexpitf{2} \approx 0.105$. At $z = -2$ it is $\dexpitf{-2} \approx 0.105$.
> >
> > ✅ The slope $\dexpitf{z}$ at three values of $z$:
> >
> > - $z = 0$: $\dexpitf{0} = 1/4$.
> > - $z = 2$: $\dexpitf{2} \approx 0.105$.
> > - $z = -2$: $\dexpitf{-2} \approx 0.105$.
>
> The labels let the reader find a case at a glance, and the bullets show that there are three.

> **NOTE:**
>
> **Example 19 (Turning a colon series with math into bullet points)**  
>
> > ❌ Derive the other two formulations: minimizing the negative log-likelihood $\argmin_{\vcoef}\ \sb{-\llik(\vcoef)}$, and empirical risk minimization $\argmin_{\vcoef}\empriskf{\vcoef}$ with $\emprisk = \tfrac1\nobs\sum_i \lossf{\outvar_i, \prob_i}$.
> >
> > ✅ Derive the other two formulations:
> >
> > - minimizing the negative log-likelihood function, $\argmin_{\vcoef}\ \sb{-\llik(\vcoef)}$;
> > - empirical risk minimization, $\argmin_{\vcoef}\empriskf{\vcoef}$, with $$\emprisk = \tfrac1\nobs\sum_i \lossf{\outvar_i, \prob_i}.$$
>
> Each bullet holds one formulation, and the definition of the empirical risk is displayed rather than buried in the sentence.

> **NOTE:**
>
> **Example 20 (Marking a list as exhaustive or exemplary)**  
>
> > ❌ The metrics computed from a confusion matrix are:
> >
> > - accuracy;
> > - sensitivity;
> > - specificity.
> >
> > ✅ A confusion matrix for a binary classifier consists of the following four cells:
> >
> > - true positives;
> > - false positives;
> > - false negatives;
> > - true negatives.
> >
> > ✅ Metrics computed from a confusion matrix include:
> >
> > - accuracy;
> > - sensitivity;
> > - specificity;
> > - etc.
>
> The first lead-in reads as exhaustive, yet a confusion matrix yields more metrics than the three listed. The second lead-in says that the four cells are the whole set, and the third says that its list is a sample.

## 5.4 Write to communicate, not to impress

Many rules in this chapter serve one aim: the reader should reach your meaning without extra work. A long word, a nested sentence or a crowded paragraph can make a text sound more formal, but it can add work for the reader without adding to the meaning. So at each level of the text, choose the plainest form that still carries the full meaning:

- for words, see [Word choice](../chapters/word-choice.llms.md);
- for sentences, see [Limit complex sentence structures](#limit-complex-sentence-structures);
- for paragraphs, give each one a single topic, as [Keep a predictable structure](../chapters/inclusive-writing.llms.md#keep-a-predictable-structure) says;
- for mathematics, see [Making expressions concise](../chapters/notation.llms.md#making-expressions-concise).

> **NOTE:**
>
> **Example 21 (Rewriting a sentence written to sound formal)**  
>
> > ❌ It is imperative to acknowledge that, notwithstanding the methodological constraints that were encountered in the course of the study, the findings that were obtained are indicative of a substantial association between the exposure and the outcome.
> >
> > ✅ Despite the limits of the study’s methods, the results suggest a substantial association between the exposure and the outcome.
>
> The ✅ version drops “It is imperative to acknowledge that”, which only says that the next claim matters. It replaces “notwithstanding” with “despite” and “are indicative of” with “suggest”, as [Replacing unnecessary jargon](../chapters/word-choice.llms.md#exm-jargon) does for single words. It puts the noun phrases in plainer words too: “methodological constraints” becomes “the limits of the study’s methods”, and “findings” becomes “results”. It also removes the relative clauses “that were encountered in the course of the study” and “that were obtained”, because a study’s constraints are ones it faced, and its findings are ones it obtained.

## 5.5 Examples of concise writing

Many effective writers throughout history have exemplified the principle of [conciseness](#def-conciseness).

Julius Caesar’s *Commentarii* and phrases like “Veni, vidi, vici” demonstrate the power of brevity ([Wikipedia contributors 2026c](#ref-caesar_gallic)).

Ernest Hemingway was known for his spare, direct prose style. His short sentences and simple words conveyed complex ideas and emotions without unnecessary embellishment ([Wikipedia contributors 2026b](#ref-hemingway_style)).

Back to top

## References

Gopen, George D., and Judith A. Swan. 1990. “The Science of Scientific Writing.” *American Scientist* 78 (6): 550–58. <https://www.jstor.org/stable/29774235>.

Harp, Shannon F., and Richard E. Mayer. 1998. “How Seductive Details Do Their Damage: A Theory of Cognitive Interest in Science Learning.” *Journal of Educational Psychology* 90 (3): 414–34. <https://doi.org/10.1037/0022-0663.90.3.414>.

Hastie, Trevor, Robert Tibshirani, and Jerome Friedman. 2009. *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*. 2nd ed. Springer. <https://hastie.su.domains/ElemStatLearn/>.

Haviland, Susan E., and Herbert H. Clark. 1974. “What’s New? Acquiring New Information as a Process in Comprehension.” *Journal of Verbal Learning and Verbal Behavior* 13 (5): 512–21. <https://doi.org/10.1016/S0022-5371(74)80003-4>.

Strunk, William, Jr. 1920. *The Elements of Style*. Harcourt, Brace; Howe. <https://www.gutenberg.org/ebooks/37134>.

Wikipedia contributors. 2026a. *Concision — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Concision>.

Wikipedia contributors. 2026b. *Ernest Hemingway — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Ernest_Hemingway#Writing_style>.

Wikipedia contributors. 2026c. *Julius Caesar — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Julius_Caesar#Literary_works>.

Wiktionary contributors. 2026a. *Conciseness — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/conciseness>.

Wiktionary contributors. 2026b. *Concision — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/concision>.
