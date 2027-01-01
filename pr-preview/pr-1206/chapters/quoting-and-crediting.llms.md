# Quoting and crediting sources

Code

Published

Last modified: 2027-01-01 07:59:05 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

This chapter gives the rules for using the words, the [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result)s, and the materials of other people, and for reusing your own earlier work. They cover four subjects:

- how to copy, paraphrase, or quote a source, and how to put its content before its author;
- how to trace each passage of a draft to its origin, and how to check the draft against its sources;
- how to say that an AI tool drafted some of the text;
- how to credit the people whose results and materials you use, and when to leave out a credit.

The [Citations and evidence](../chapters/citations-evidence.llms.md) chapter says how to choose a source for a claim and where to put its citation or its link.

# 1 Use a source’s own words carefully

Decide which words to take from a source, check them against it, and present them without drawing attention away from the content. When an AI tool drafted some of your text, say so.

## 1.1 Copy-paste with caution

Copying exact wording — whether from another writer or from your own earlier work, and even with a citation — can cause problems: plagiarism, if the wording is not clearly marked as a quotation, and a shift in voice that makes the text harder to read.

### 1.1.1 Decide whether to copy

A few guidelines:

- **Do not copy-paste prose from anyone who is not a coauthor** of the document you are currently writing. If you must reproduce someone else’s exact words, mark them as a direct quotation and cite the source.
- **Prefer paraphrasing over quoting.** Restating an idea in your own words, with a citation, usually reads better than a block quotation, and it shows that you understand the idea.
- **Do not recycle your own published text without thought.** Reusing passages from your earlier papers (self-plagiarism) can violate journal policies; cite the earlier work instead of repeating it.

A related case is repetition *within* your own document. When a passage you are tempted to copy already appears elsewhere, cross-reference it instead of repeating it: this keeps a single source of truth and improves [conciseness](../chapters/conciseness.llms.md#def-conciseness), which a later chapter defines.

### 1.1.2 Paraphrase in your own sentence structure

Rewording a source sentence by sentence is still copying. A sentence that keeps the source’s structure and trades its words for synonyms is the source’s sentence, not yours. A citation does not make the copy acceptable: the citation credits the idea, and readers still take the wording to be your own. Copying of this kind can go unrecognized. In a study of 262 students, tested before a class activity on plagiarism, only about one in five recognized a reworded copy with a correct citation as plagiarism ([Zwick et al. 2019](#ref-zwick2019), Evidence of student learning).

To paraphrase a source:

1.  Read the passage until you can explain it without looking at it.
2.  Close the source.
3.  Explain the idea from your notes, the mathematics, or the data, in sentences that you build yourself.
4.  Reopen the source. Check that your version keeps the meaning and does not repeat the wording.
5.  Cite the source, with a locator such as a section or page number.

Keep the source’s technical [term](../chapters/defining-terms.llms.md#def-term)s. A near-synonym for a technical term can change the claim. When the source’s exact words matter, [quote them](#quote-the-original) instead. Quote only the words that matter, and explain the rest yourself. When a passage follows the source’s order of ideas for more than a sentence, say so in a [source note](#adapting-another-courses-material), whether the source is a paper, a book, or another course.

> **NOTE:**
>
> **Example 1 (Paraphrasing a sentence about plagiarism)**  
>
> Suppose that two writers need the claim in this quotation:
>
> > Unintentional plagiarism frequently occurs in undergraduate writing assignments because students are unaware of the complexity of correct paraphrasing and citation rules. ([Zwick et al. 2019](#ref-zwick2019), Abstract)
>
> Each writer restates the sentence and cites the abstract (this example leaves out the repeated citations):
>
> > ❌ Accidental plagiarism often happens in college writing assignments because students do not know how complicated proper paraphrasing and citation rules are.
> >
> > ✅ Many undergraduates do not realize how many conditions a correct paraphrase or citation must meet, so their coursework often contains plagiarism that they did not intend.
>
> The ❌ version replaces words one at a time and keeps the order of every phrase in the source. The ✅ version makes the same claim in a sentence of its own, starting from the students instead of the plagiarism.

### 1.1.3 Trace every passage to its origin

For every passage in your draft, be able to say where it came from: your own reasoning, your own data, a source that you can name, or [common knowledge](../chapters/supporting-claims.llms.md#common-knowledge) in your field. A passage that you can neither derive nor trace is a warning sign. The passage may be another author’s sentence that you copied into old notes without a citation.

Text from an AI writing assistant may also contain another author’s sentences. A language model can memorize parts of the text that it was trained on: by querying one model, GPT-2, in a deliberate attack, researchers extracted hundreds of verbatim text sequences from its training data ([Carlini et al. 2021](#ref-carlini2021), Abstract). If a model returns a memorized sentence to you, the sentence itself does not show that it is a copy.

When you cannot trace a passage, do one of these:

- find the source, read it, and rewrite the passage from it with a citation;
- derive the claim yourself, and show the [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation) or the data;
- cut the passage.

> **NOTE:**
>
> **Example 2 (Replacing a claim that nobody can trace)**  
>
> A draft about hospital waiting times, which are strongly skewed, contains a sentence that no coauthor remembers writing:
>
> > ❌ A sample size of 30 is large enough for the usual [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) for a mean.
>
> The authors cannot find where the sentence came from, so they test the claim with a simulation:
>
> > ✅ We simulated 10,000 samples of size 30 from an [exponential distribution](https://morrison-lab.github.io/pds/random-variables.html#def-exponential), chosen because it is strongly skewed, like our waiting times. With 10,000 samples, the [Monte Carlo standard error](https://morrison-lab.github.io/sds/simulation-studies.html#def-monte-carlo-standard-error) of an estimated coverage is at most 0.5 percentage points. The 95% t interval for the mean contained the true mean in 93% of the samples (Monte Carlo standard error 0.3 percentage points), so for data this skewed, 30 [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) give slightly less than the stated coverage. The R code, the version of R, and the random [seed](https://morrison-lab.github.io/sds/simulation-studies.html#def-seed) are in Supplement S1.
>
> The ❌ sentence sounds familiar, but familiarity is not a source. The ✅ sentences report what the authors did, and the shared code lets a reader repeat the simulation.

### 1.1.4 Compare a draft with its sources before sharing it

Before you share a draft, compare it with every source that you used, including web pages. Look for wording that you copied without noticing. For a short draft, read each passage beside its source. For a longer draft, use text-matching software, which lists the wording that a draft shares with other documents. Your university may provide such software, so ask your library which program you can use.

Read each match yourself, and decide what it needs:

- **Copied wording that you can replace:** explain the idea again [in your own sentences](#paraphrase-in-your-own-structure), with a citation.
- **Copied wording that must stay exact:** [quote it](#quote-the-original), with a citation.
- **A passage that is already quoted, with a citation:** leave it.
- **Wording that any author would use, such as a method’s name:** leave it.

Do not make a match disappear by swapping words. The reworded sentence is still the source’s sentence, and the software no longer warns you about it.

Do not judge a draft by its similarity percentage. Software finds similar text, but it cannot determine whether the text is plagiarized. In a test of 15 web-based programs, some programs helped to find plagiarism, but they missed some of it and sometimes flagged text that was not plagiarized ([Foltýnek et al. 2020](#ref-foltynek2020), Abstract).

A report with no matches does not show that a draft is original. A program can match only the documents that it searches, and it can miss a close paraphrase ([Foltýnek et al. 2020](#ref-foltynek2020), Disguising technique-based coverage). To check whether a program searches one of your sources, copy a sentence from the body of that source into a test file, and submit the file. A sentence from the abstract is a weaker test, because abstracts are often public when the full text is not. If the program does not match the sentence to that source, compare your draft with the source by hand. Repeat the test for each of your main sources.

A service can store the documents that it receives and share them with others ([Foltýnek et al. 2020, Conclusions and recommendations](#ref-foltynek2020)). Before you upload an unpublished draft, read the service’s storage policy and ask your coauthors whether they agree to the upload.

> **NOTE:**
>
> **Example 3 (Reading a similarity report)**  
>
> An author submits a draft about plagiarism software to a text-matching program. The program’s report gives a similarity of 2%, and it lists three matches with Foltýnek et al. ([2020](#ref-foltynek2020)):
>
> 1.  The draft says “The paper reports on a collaborative test of 15 web-based text-matching systems”, with a citation but no quotation marks.
> 2.  The draft quotes the words “clearly do not find all plagiarism”, with quotation marks and a citation.
> 3.  The draft uses the phrase “plagiarism detection”, which is in the paper’s title.
>
> Two authors respond to the report:
>
> > ❌ The similarity is only 2%, so I changed nothing.
> >
> > ✅ I rewrote the first passage as “To learn how much copying the software would report, the authors ran documents in eight languages through 15 text-matching programs”, and I kept its citation. I left the second passage, which is a marked quotation. I left the third, which is the usual name of the topic.
>
> The ❌ response relies on the percentage, so a copied sentence stays in the draft. The ✅ response gives a decision for each match.

### 1.1.5 Check bulk-drafted text before the rest of a draft

Some drafts contain long stretches of text that no current author wrote and that nobody has checked sentence by sentence. Examples are a chapter from an AI writing assistant, a set of old notes merged into a new document, and a section inherited from an earlier project. Check such text before the passages that you wrote yourself, because nobody on the team can say from memory where its wording came from. Finish the check before you build on the text.

To find such text, look in the document’s version history for long passages that were added all at once, and ask your coauthors how they drafted each section. For each passage:

1.  [Compare it with its likely sources](#compare-with-sources). If you do not know its sources, search the web for a few distinctive sentences in quotation marks.
2.  [Trace it to its origin](#trace-every-passage), even when the comparison finds no match.
3.  Rewrite copied wording, or quote it. Cite the source either way. A citation alone [does not make copied wording acceptable](#paraphrase-in-your-own-structure).
4.  Tell your coauthors about each copied passage that you found. Name the passage, its source, and how it entered the draft. Say which related text you have not checked yet.

The last step lets your coauthors look for other text with the same origin. If you already published a document that contains the copied passage, correct the published version too, and say there what you corrected. For a journal article, ask the editor to publish a correction. The [Correcting a published paper](../chapters/published-corrections.llms.md) chapter says how.

> **NOTE:**
>
> **Example 4 (Reporting a copied passage to coauthors)**  
>
> One author finds copied sentences in a report’s background section. The section was assembled from old meeting notes. The author fixes the paragraph and then writes to the team:
>
> > ❌ I cleaned up the background section.
> >
> > ✅ Paragraph 2 of the background section repeated two sentences from Foltýnek et al. ([2020](#ref-foltynek2020), Abstract) without quotation marks. The sentences came from the meeting notes that we merged in March. I rewrote the paragraph from the paper and cited it. Paragraphs 3 to 5 came from the same notes, and I have not checked them yet.
>
> The ❌ message hides the copying, so nobody knows to check the other paragraphs. The ✅ message names the passage, the source, and the origin, and it says which paragraphs still need a check.

## 1.2 Say when an AI tool drafted the text

When an AI tool drafted text, code, or a figure that you keep in a document, say so in that document. The notice tells readers whose words they are reading. It also helps your coauthors find the text to [check before the rest of the draft](#check-bulk-drafted-text).

State three facts:

- **The tool**: give its name, and its maker when the name does not show it.
- **The parts that it drafted**: name the sections, or say that it drafted all of them.
- **The check that a person made**: say who reviewed the drafted parts, or say that nobody has reviewed them yet.

The notice is a claim about your own work, so its wording must [match the facts](../chapters/avoid-cliches.llms.md#match-quantifiers-to-the-facts). Do not write that a tool “helped” when it wrote most of the text. Update the notice when the facts change, such as when a second tool drafts a new section.

> **NOTE:**
>
> **Example 5 (Naming the tools that drafted a chapter)**  
>
> A notice at the start of the [Supporting claims](../chapters/supporting-claims.llms.md) chapter could have been vague:
>
> > ❌ This chapter was prepared with the help of AI tools.
> >
> > ✅ Two AI tools drafted this chapter. GitHub Copilot drafted the introduction to “Why claims need support” and the kinds of claim in “What constitutes adequate support”. Claude, an AI model made by Anthropic, drafted the rest. The author reviews each change to the chapter before it is published.
>
> The ❌ notice names no tool, and “help” hides that the tools wrote the whole draft. The ✅ notice says which tool drafted each part and who reviews it.

Never list an AI tool as an author. An author must [answer for the work](../chapters/manuscript-submission.llms.md#title-page), and a tool cannot.

Where the notice goes depends on the document:

- In a manuscript, follow the journal’s policy. When the journal has none, put the notice in the acknowledgments.
- In a book, a website, or a set of notes, put it at the start of each chapter or page that holds anything a tool drafted or reworded, because many readers open one page and never see the preface. When several pages have the same notice, keep it in one file that each page includes, so that one edit corrects every copy.
- In a report or a talk, put it with the acknowledgments.

A tool can also revise sentences that a person wrote. Journals differ on whether authors must disclose that use, and Hosseini et al. ([2025](#ref-hosseini2025voluntary)) argue that each author should decide. Follow the policy that applies to your document. When none does, name a tool that reworded your sentences in the same notice, so that readers can judge for themselves, and leave out a tool that only corrected spelling, grammar, and punctuation.

## 1.3 Quote the original

Quote and cite the source that said it, not a later source that quotes it. Check the wording and the page against the original.

> ❌ Mitchell (1997), as quoted in Goodfellow et al. (2016), defines …
>
> ✅ “A computer program is said to **learn** from experience *E* with respect to some class of tasks *T* and performance measure *P*, if its performance at tasks in *T*, as measured by *P*, improves with experience *E*.” ([Mitchell 1997, 2](#ref-mitchell1997))

Never take a quotation or a citation from a secondary quotation, such as a blog post, a wiki, or a lecture that quotes the work, even with a note that it came from there, and never ask a reader or reviewer to check it against their own copy. Find the primary source instead: the book or paper itself, a library copy, or a preview from its publisher or Google Books, and read the passage there before you quote or cite it. If you cannot reach the primary source, leave the quotation out.

> ❌ Knuth’s finiteness requirement, quoted from a blog post and a wiki, with the note “taken from secondary quotations, so check it against your copy.”
>
> ✅ Knuth’s finiteness requirement, quoted after reading section 1.1 of *The Art of Computer Programming*, volume 1, in a preview of the book.

Credit a quotation to whoever speaks it in the primary source, even when the speaker is quoting someone else. When attribution is in doubt, read the primary source (a transcript, the original page) first. Uncertainty about who said a line is not evidence about who said it.

## 1.4 Mark each cut in a quotation

When you leave words out of the middle of a quotation, put an ellipsis (“…”) where the words were. A quotation tells readers that the source has these words in this order, with nothing between them. If you do not mark the cut, the quotation shows a run of words that the source does not contain.

A mark does not make every cut fair. A cut may drop a part that your readers do not need, such as one item of a list. The cut must not mislead readers about what the source says, for example by dropping a harm and keeping the benefit.

- **Keep each word or phrase that limits the claim**, such as “not”, “only”, “may”, or “in adults”.
- **Read the sentences around the quotation.** When one of them limits the quoted claim, quote that sentence too, or state the limit in your own words.
- **Mark a cut at the start or end of a quotation** when readers could take the quoted words for the whole sentence. A phrase that you quote inside your own sentence needs no mark at its start or end, because readers can see that it is only a phrase.
- **Follow your journal’s style for the ellipsis** when that style gives a different form or says where to omit the ellipsis.

To check a quotation:

1.  Search the source for the quoted words. When the quotation has a marked cut, search for each piece on its own. Each piece must be in the source word for word, apart from a change that you marked with square brackets, and the pieces must be in the same order. A search can miss words that are there, because the source may break a line or hyphenate a word. Search for a shorter run of words before you decide that a piece is missing. Rereading the quotation is not enough, because a sentence with an unmarked cut can read smoothly.
2.  Read the whole passage in the source. Then read only your quotation and your own sentences around the quotation. If this text could mislead a reader about what the passage says, put back any words that you cut, state the missing limit, or [paraphrase the passage](#paraphrase-in-your-own-structure).

> **NOTE:**
>
> **Example 6 (Shortening a sentence about *P* values)**  
>
> Suppose that a writer wants to quote one principle from the American Statistical Association’s statement on [*P* values](https://morrison-lab.github.io/sds/inference.html#def-p-value):
>
> > Scientific conclusions and business or policy decisions should not be based only on whether a p-value passes a specific threshold. ([Wasserstein and Lazar 2016](#ref-wasserstein2016asa), Principle 3)
>
> The writer needs only the part about scientific conclusions. Here are three versions, without the repeated [citation](../chapters/citations-evidence.llms.md#def-citation)s:
>
> > ❌ “Scientific conclusions should not be based only on whether a p-value passes a specific threshold.”
> >
> > ❌ “Scientific conclusions … should not be based … on whether a p-value passes a specific threshold.”
> >
> > ✅ “Scientific conclusions … should not be based only on whether a p-value passes a specific threshold.”
>
> The first ❌ version keeps the meaning, but it hides the cut after “conclusions”. The second ❌ version marks both of its cuts, but one of them removes the word “only”. Without that word, the quotation tells researchers never to base a conclusion on the threshold, while the source tells them not to rely on the threshold alone. The ✅ version marks its one cut, which drops the business and policy decisions and leaves the claim about scientific conclusions as the source made it.

## 1.5 Put the content first

Headings and sentences should name the topic, not its author: “A formal definition of machine learning”, not “Mitchell’s definition”. Follow a quotation with its citation alone, without commentary on who said it or where it was repeated. Do not narrate the source’s materials either, such as which slides or chapter the words open: set the quotation off as a block quote, end it with the citation, and go on with the content (Ezra, 2026-11-24). The citation already says who wrote the words and where.

> ❌ Hastie and Tibshirani open their slides on this topic with “The truth is never linear! Or almost never! But often the linearity assumption is good enough.” \[3, slide 1\].
>
> ✅
>
> > The truth is never linear! Or almost never! But often the linearity assumption is good enough. \[3, slide 1\]

# 2 Credit the people whose work you use

Tell the reader whose [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result)s and materials the text rests on. When you reuse material of your own, link to it instead of crediting it, but keep the credit of anyone outside your group who worked on it.

## 2.1 Cite the original for named results

When you present a result that carries a person’s name, or whose first appearance is well documented, cite the publication where it first appeared alongside a modern textbook that teaches it. The original shows readers where the result comes from and credits its authors. The textbook is where a student will actually learn it.

When the credit is only a citation, end the last sentence of the definition or theorem with the citation `[@key, locator]`, as in the [Crediting the source of a definition](../chapters/citations-evidence.llms.md#exm-cite-at-sentence-end) example. A reference adds no commentary to the statement, and a separate remark that holds only a citation is clutter. When the credit needs substantial prose about the source or history of the content, put that prose in a short remark after the statement and its proof, not inside the definition or theorem itself, so that each theorem div still holds one result.

Apply the rule to:

- named theorems, inequalities, and algorithms;
- definitions that a specific paper introduced;
- results whose usual name is not the whole story, such as Chebyshev’s inequality, which Bienaymé derived earlier.

Do not apply it to:

- routine lemmas;
- textbook exercises;
- results with no identifiable first source.

When the credit is disputed or the first source is unclear, say so in one sentence and cite a history of the result instead of naming a source you have not checked.

Check every detail of the original against an official source, such as:

- the publisher;
- the journal’s archive;
- a library such as [Numdam](https://www.numdam.org/).

Never cite an unauthorized copy, and never fill in a title, volume, or page number from memory.

> **NOTE:**
>
> **Example 7 (Crediting Chebyshev’s inequality)**  
>
> > ❌ Chebyshev’s inequality bounds the probability that …
> >
> > ✅ Chebyshev’s inequality bounds the probability that … Bienaymé derived the bound ([Bienaymé 1853](#ref-bienayme1853)), and Tchébychef proved a more general form ([Tchébychef 1867](#ref-tchebichef1867)). A modern treatment is in Blitzstein and Hwang ([2019](#ref-blitzstein2019introduction)).

## 2.2 Adapting another course’s material

When teaching material draws on another course, write your own version of the content rather than summarizing how that course presents it. Credit the source in a note at the start or end of the adapted section.

Put that note in a div, never in running prose. An attribution is not part of the argument, and a reader skimming the section should be able to tell it apart from the content it credits. In Quarto, use a collapsed `.callout-note` titled “Source”, which frames the credit and keeps it out of the way on the page. A `::: notes` div keeps the credit out of the slides, but on an HTML page it renders as a plain unstyled `<div>`, which looks like running prose; use it only on a site whose stylesheet sets `.notes` apart.

The same applies to license notices and to statements of how the adaptation differs from the source.

❌ A plain paragraph between the heading and the first definition:

``` markdown
This section is adapted from @zhou2024, used under the MIT License.
```

✅ The same credit in a collapsed callout:

``` markdown
::: {.callout-note collapse="true"}
#### Source

This section is adapted from @zhou2024, used under the MIT License.
:::
```

Say what you adapted. A credit names the content (definitions, [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result)s, examples, data, or wording), the structure (the order of topics and the section outline), or both. “Adapted from” alone does not tell a reader which parts follow the source, and a license that limits adaptation, such as ShareAlike or NonCommercial, applies differently to each. When the adaptation differs from the source in a way a reader would want to know, say how in a few words.

❌ A credit that does not say what was adapted:

``` markdown
This section is adapted from @zhou2024.
```

✅ The same credit, naming the structure, the content, and the change:

``` markdown
This section is adapted from @zhou2024:
it follows the source's order of topics and its examples,
with the code rewritten for R.
```

## 2.3 Material from your own work

Do not formally acknowledge material you borrow from yourself or your own group. “Your group” means you and the other members of the labs that maintain the work, such as the Morrison Lab and UCD-SERG. Link to it, but do not credit it, except for the credits and citations listed below. This covers:

- Material your group wrote that moves between repositories you maintain. When lecture notes move from one course repository to another, leave the sister-repository credit out of the new work. Material in those repositories that someone outside the group wrote keeps its credit (see below).
- Text, figures or code reused from work that you or your group wrote elsewhere, such as a lab manual your group maintains (the UCD-SERG lab manual, for example), your own papers, or your own software.
- A template or tool of your group’s that you built the site from.

A formal acknowledgment tells the reader the material came from someone else, so it does not belong on material that is your own, wherever that material is stored. A co-author outside your group is someone else: when you reuse a co-written paper or manual, the work itself gets no credit (a publisher-required citation aside, see below), but credit each outside co-author by name, in a sentence or an author line. The rule concerns acknowledging reuse of your own material. Citing a published paper or released software of yours as the original publication of a result, or as a tool you used, is ordinary citation and stays. A passage or figure reused from a published paper of yours follows the publisher’s reuse terms, which may require a citation; that is the only citation the reuse itself can require.

Do not cite your own course notes or sites as the source of a definition or result either. Instead, cite the original publication where you can identify one, and a modern textbook (see [Cite the original for named results](#cite-the-original-for-named-results)), and link to your own page as further reading.

❌ A citation of the group’s own notes as the source of a definition:

``` markdown
The Cauchy-Schwarz inequality bounds the inner product by the product of the norms [@morrison2026mds].
```

✅ The original source and a textbook, with a cross-reference link to the group’s page:

``` markdown
The Cauchy-Schwarz inequality bounds the inner product by the product of the norms [@original, sec. 2; @textbook, ch. 3].
See also the
[Cauchy-Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz)
in the sister notes.
```

Carry over what the source of your material itself credits:

- A book, paper or other work the material follows. For example, the Benjamin-Chung Lab Manual, which the UCD-SERG manual credits.
- A person outside your group whose lecture or notes that source adapted, credited by name. For example, the lds course credits Kameron Decker Harris, Brian Hutchinson and Logan Sizemore, so any repository that reuses those lectures credits them too.

A link to a sister site that sends the reader to further reading is a cross-reference, not an attribution, so it stays.

When you find an existing credit to your own work, remove it and add or keep a link to it.

Back to top

## References

Bienaymé, Irénée-Jules. 1853. “Considérations à l’appui de La Découverte de Laplace Sur La Loi de Probabilité Dans La Méthode Des Moindres Carrés.” *Comptes Rendus de l’Académie Des Sciences* 37: 309–24. <https://www.numdam.org/item/JMPA_1867_2_12__158_0/>.

Blitzstein, Joseph K., and Jessica Hwang. 2019. *Introduction to Probability*. 2nd ed. Chapman; Hall/CRC. <https://doi.org/10.1201/9780429428357>.

Carlini, Nicholas, Florian Tramèr, Eric Wallace, et al. 2021. “Extracting Training Data from Large Language Models.” *30th USENIX Security Symposium (USENIX Security 21)*, 2633–50. <https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting>.

Foltýnek, Tomáš, Dita Dlabolová, Alla Anohina-Naumeca, et al. 2020. “Testing of Support Tools for Plagiarism Detection.” *International Journal of Educational Technology in Higher Education* 17 (1): 46. <https://doi.org/10.1186/s41239-020-00192-4>.

Hosseini, Mohammad, Bert Gordijn, Gregory E. Kaebnick, and Kristi Holmes. 2025. “Disclosing Generative AI Use for Writing Assistance Should Be Voluntary.” *Research Ethics*, ahead of print. <https://doi.org/10.1177/17470161251345499>.

Mitchell, Tom M. 1997. *Machine Learning*. McGraw-Hill.

Tchébychef, P. L. 1867. “Des Valeurs Moyennes.” *Journal de Mathématiques Pures Et Appliquées*, 2nd series, vol. 12: 177–84. <https://www.numdam.org/item/JMPA_1867_2_12__177_0/>.

Wasserstein, Ronald L., and Nicole A. Lazar. 2016. “The ASA’s Statement on p-Values: Context, Process, and Purpose.” *The American Statistician* 70 (2): 129–33. <https://doi.org/10.1080/00031305.2016.1154108>.

Zwick, Melissa, Melanie L. Springer, Julia K. Guerrero, Daniella DiVentura, and Karen P. York. 2019. “An Activity to Promote Recognition of Unintentional Plagiarism in Scientific Writing in Undergraduate Biology Courses.” *Journal of Microbiology & Biology Education* 20 (2): 70. <https://doi.org/10.1128/jmbe.v20i2.1751>.
