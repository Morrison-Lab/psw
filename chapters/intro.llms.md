# Introduction

Code

Published

Last modified: 2027-01-02 00:35:13 (PST)

> **NOTE:**
>
> This chapter was written with the assistance of GitHub Copilot, which expanded on outlined ideas and draft notes provided by the author. Anthropic’s AI model Claude drafted later revisions and additions. The content represents the author’s perspective and has been reviewed for accuracy, but the detailed prose was generated through AI assistance.

This book is a style guide for writing in science, technology, engineering, and mathematics (STEM). Most of its examples come from statistics and data analysis, because statistics and data analysis are the fields that I work in. Most of its rules apply to any writing that explains technical ideas.

# 1 What the book covers

Most chapters give rules for every kind of technical writing, such as a paper or a set of lecture notes. Each of the other chapters covers one kind of document:

- [Paper organization](../chapters/paper-organization.llms.md) and [Preparing a manuscript for submission](../chapters/manuscript-submission.llms.md) cover research papers.
- [Writing a peer review](../chapters/peer-reviews.llms.md) covers the report that a reviewer writes about someone else’s manuscript.
- [Answering reviewers](../chapters/answering-reviewers.llms.md) covers the response that goes with a revised paper.
- [Correcting a published paper](../chapters/published-corrections.llms.md) covers the message and the notice that follow when you find an error in a paper after a journal publishes it.
- [Writing a research proposal](../chapters/research-proposals.llms.md) covers proposals to a funder, a fellowship committee, or a thesis committee.
- [Writing instructions](../chapters/instructions.llms.md) covers laboratory protocols, field manuals, and setup guides.
- [Talks and posters](../chapters/slides-posters-figures.llms.md) covers research talks, posters, and the abstracts that conferences choose them from.
- [Writing for the public](../chapters/public-writing.llms.md) covers press releases, web pages about research, and answers to journalists.
- [Writing survey questions](../chapters/survey-questions.llms.md) covers the wording, the answer choices, and the testing of the questions in a survey.
- [Writing for teaching](../chapters/teaching.llms.md) covers lecture notes, slides, and problem sets.
- [Dividing notes into units](../chapters/note-units.llms.md) covers the definitions, [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result), remarks, and other blocks of lecture notes.
- [Illustrating teaching materials](../chapters/teaching-illustrations.llms.md) covers the data, examples, and figures in teaching materials.
- [Laying out teaching materials](../chapters/teaching-layout.llms.md) covers the pages, headings, slides, and note sheets of teaching materials.
- [Writing exercises](../chapters/exercises.llms.md) covers the exercises in teaching materials and their solutions.
- [Writing code for teaching](../chapters/teaching-code.llms.md) covers labs and the code in teaching materials.
- [Designing assessments](../chapters/assessment.llms.md) covers exam questions, including multiple-choice questions.
- [Writing for code review and software](../chapters/software-text.llms.md) covers pull requests, issues, commit messages, READMEs, data dictionaries, code comments, and release notes.

# 2 Who the book is for

I wrote this book for students and mentees who are learning to write about their research. I also wrote it for the AI writing assistants that draft and edit prose for me.

Many rules are stated as checks that a reader can apply to a single sentence, so a student and an AI assistant can apply them the same way. For example, the section on [demonstrative pronouns](../chapters/grammar.llms.md#demonstrative-pronouns) asks whether each “this” or “that” is followed by the noun that it refers to. A person or a program can answer that question without knowing what the paper is about.

# 3 The principle behind the rules

The rules in this book apply one idea from the philosopher Paul Grice. Grice observed that people in a conversation expect each contribution to serve the purpose of the exchange ([Grice 1975](#ref-grice1975)). He called this expectation the cooperative principle, and he divided it into four maxims ([Davis 2024](#ref-davis2024implicature)):

- **Quantity:** be as informative as required.
- **Quality:** say only what you believe true and can justify.
- **Relation:** be relevant.
- **Manner:** be clear, which includes avoiding obscurity and ambiguity, being brief, and being orderly.

A reader of technical writing expects the same cooperation from the author. A sentence that breaks a maxim makes the reader stop and guess what the author meant. Most rules in this book name one way to break a maxim and the fix.

The chapters serve the maxims as follows:

- **Quantity:**
  - “Not more than required”: [Conciseness](../chapters/conciseness.llms.md).
  - “Not less than required”: [Defining terms clearly](../chapters/defining-terms.llms.md) and the sections of [Word choice](../chapters/word-choice.llms.md) on naming the object a sentence refers to and following an abstract statement with an example.
- **Quality:** [Supporting claims](../chapters/supporting-claims.llms.md), which asks for support for each claim, [Citations and evidence](../chapters/citations-evidence.llms.md), which gives the rules for choosing, checking, and citing sources, [Quoting and crediting sources](../chapters/quoting-and-crediting.llms.md), which gives the rules for using a source’s words and crediting its authors, and [Avoiding clichés](../chapters/avoid-cliches.llms.md).
- **Relation:** the sections of [Conciseness](../chapters/conciseness.llms.md) on writing about the ideas and not about the document, and the layout of the Results section in [Paper organization](../chapters/paper-organization.llms.md).
- **Manner:**
  - Obscurity: [Word choice](../chapters/word-choice.llms.md).
  - Ambiguity: [Grammar](../chapters/grammar.llms.md).
  - Brevity: [Conciseness](../chapters/conciseness.llms.md).
  - Order: the sections on assumptions first in [Writing derivations](../chapters/derivations.llms.md), on forward references in [Organizing a document](../chapters/organizing-a-document.llms.md), and on giving the general definition before examples in [Defining terms clearly](../chapters/defining-terms.llms.md).

The maxims describe what a reader expects. They are not a checklist, because whether a sentence is relevant or informative enough depends on the reader and the purpose of the document. This book therefore states each rule as a check that does not depend on the reader, as the previous section describes, and uses the maxims to explain why each rule exists.

# 4 How the book is organized

The sidebar lists this Introduction and the Summary under “Overview”. The other chapters come in seven groups, followed by one chapter that is in no group:

- Terms:
  - [Defining terms clearly](../chapters/defining-terms.llms.md)
  - [Naming terms](../chapters/naming-terms.llms.md)
  - [Linking terms and making assumptions explicit](../chapters/referring-to-terms.llms.md)
  - [Naming statistical quantities](../chapters/statistical-terms.llms.md)
- Mathematics:
  - [Notation for functions and variables](../chapters/functions-variables.llms.md)
  - [Mathematical notation](../chapters/notation.llms.md)
  - [Writing derivations](../chapters/derivations.llms.md)
  - [Writing mathematics in sentences](../chapters/mathematical-writing.llms.md)
  - [Writing theorems and proofs](../chapters/theorems.llms.md)
  - [Describing an algorithm](../chapters/algorithms.llms.md)
- Claims and evidence:
  - [Supporting claims](../chapters/supporting-claims.llms.md)
  - [Citations and evidence](../chapters/citations-evidence.llms.md)
  - [Quoting and crediting sources](../chapters/quoting-and-crediting.llms.md)
- Words, sentences, and documents:
  - [Avoiding clichés](../chapters/avoid-cliches.llms.md)
  - [Word choice](../chapters/word-choice.llms.md)
  - [Writing for every reader](../chapters/inclusive-writing.llms.md)
  - [Grammar](../chapters/grammar.llms.md)
  - [Conciseness](../chapters/conciseness.llms.md)
  - [Organizing a document](../chapters/organizing-a-document.llms.md)
- Papers and presentations:
  - [Paper organization](../chapters/paper-organization.llms.md)
  - [Figures and tables](../chapters/figures-and-tables.llms.md)
  - [Reporting statistics](../chapters/reporting-statistics.llms.md)
  - [Describing study participants](../chapters/study-participants.llms.md)
  - [Writing a literature review](../chapters/literature-reviews.llms.md)
  - [Preparing a manuscript for submission](../chapters/manuscript-submission.llms.md)
  - [Writing a peer review](../chapters/peer-reviews.llms.md)
  - [Answering reviewers](../chapters/answering-reviewers.llms.md)
  - [Correcting a published paper](../chapters/published-corrections.llms.md)
  - [Writing a research proposal](../chapters/research-proposals.llms.md)
  - [Writing instructions](../chapters/instructions.llms.md)
  - [Talks and posters](../chapters/slides-posters-figures.llms.md)
  - [Writing for the public](../chapters/public-writing.llms.md)
  - [Writing survey questions](../chapters/survey-questions.llms.md)
- The writing process:
  - [Writing to clarify your thinking](../chapters/writing-to-think.llms.md)
  - [Choosing writing tools](../chapters/writing-tools.llms.md)
- Teaching materials:
  - [Writing for teaching](../chapters/teaching.llms.md)
  - [Dividing notes into units](../chapters/note-units.llms.md)
  - [Illustrating teaching materials](../chapters/teaching-illustrations.llms.md)
  - [Laying out teaching materials](../chapters/teaching-layout.llms.md)
  - [Writing exercises](../chapters/exercises.llms.md)
  - [Writing code for teaching](../chapters/teaching-code.llms.md)
  - [Designing assessments](../chapters/assessment.llms.md)
- [Writing for code review and software](../chapters/software-text.llms.md)

The [Summary](../chapters/summary.llms.md) chapter lists every rule of the book as a checklist for revising a draft.

# 5 How to read the book

You can read the chapters in any order. Most sections state one rule and the reason for it, and then show the rule applied to an example. Many sections compare a weaker version of a passage with a stronger one. For example, the [Word choice](../chapters/word-choice.llms.md) chapter recommends “before” over “prior to”:

> ❌ Prior to fitting the model, we removed outliers.
>
> ✅ We removed outliers before fitting the model.

Definitions, examples, and exercises appear in numbered, colored boxes, so that other sections and other documents can link to them.

Use the book as a reference while you write, and use the [Summary](../chapters/summary.llms.md) checklist when you revise.

# 6 Further reading

These shorter guides cover some of the same ground:

- Novelist Cormac McCarthy’s tips on how to write a great science paper ([Savage and Yeh 2019](#ref-savage2019))
- Elements of style ([Nature Physics 2007](#ref-natphys2007elements)) - a *Nature Physics* editorial on scientific writing
- The Pathway to Publishing: A Guide to Quantitative Writing in the Health Sciences ([Luby and Southern 2022](#ref-luby2022pathway))
- The Science of Scientific Writing ([Gopen and Swan 1990](#ref-gopen1990)) - George Gopen and Judith Swan’s essay on where readers expect to find each kind of information in a sentence. It asks writers to put the verb soon after its subject, familiar information at the start, and the new information to emphasize at the end.
- [Secret, actionable writing tips](https://x.com/acagamic/status/1680381737816424450) - a thread on X

These longer style guides for technical and public writing are searchable by word and topic:

- [Google developer documentation style guide](https://developers.google.com/style) ([Google, n.d.](#ref-google2025style))
- [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/welcome/)
- The U.S. federal government’s guidelines for clear writing ([Plain Language Action and Information Network 2026](#ref-plainlanguage_gov))

These classics cover writing in general and mathematical writing in particular:

- *The Elements of Style* ([Strunk 1920](#ref-strunk1920elements)) - a short book of rules for English prose
- “How to Write Mathematics” ([Halmos 1970](#ref-halmos1970write)) - an essay on writing mathematical papers and books
- *Mathematical Writing* ([Knuth et al. 1987](#ref-knuth1987mathematical)) - the notes of a Stanford course on writing about mathematics and computer science

These books treat the same ground at length, and are not free:

- *Style: Lessons in Clarity and Grace* ([Williams and Bizup 2017](#ref-williams2017style)) - how to make a sentence’s subjects name its characters and its verbs name their actions
- *The Sense of Style* ([Pinker 2014](#ref-pinker2014sense)) - a guide to clear prose drawn from linguistics and cognitive science
- *Handbook of Writing for the Mathematical Sciences* ([Higham 2020](#ref-higham2020handbook)) - a guide to writing, revising, and publishing mathematics

For who counts as an author, see the ICMJE criteria in [Preparing a manuscript for submission](../chapters/manuscript-submission.llms.md).

> **NOTE:**
>
> This list traces back to the [Benjamin-Chung Lab Manual](https://jadebc.github.io/lab-manual/) by Jade Benjamin-Chung.

For further reading, see the [Resources chapter](https://ucd-serg.github.io/lab-manual/resources.html) of the UCD-SERG lab manual.

# 7 Contributing

The book is a work in progress. If a rule is unclear, wrong, or missing, open an issue on the book’s [GitHub repository](https://github.com/Morrison-Lab/psw/issues).

Back to top

## References

Davis, Wayne. 2024. *Implicature*. The Stanford Encyclopedia of Philosophy, edited by Edward N. Zalta and Uri Nodelman. <https://plato.stanford.edu/entries/implicature/>.

Google. n.d. *Google Developer Documentation Style Guide*. Web page. <https://developers.google.com/style>.

Gopen, George D., and Judith A. Swan. 1990. “The Science of Scientific Writing.” *American Scientist* 78 (6): 550–58. <https://www.jstor.org/stable/29774235>.

Grice, H. Paul. 1975. “Logic and Conversation.” In *Syntax and Semantics 3: Speech Acts*, edited by Peter Cole and Jerry L. Morgan. Academic Press.

Halmos, Paul R. 1970. “How to Write Mathematics.” *L’Enseignement Mathématique* 16. <https://doi.org/10.5169/seals-43857>.

Higham, Nicholas J. 2020. *Handbook of Writing for the Mathematical Sciences*. 3rd ed. Society for Industrial; Applied Mathematics. <https://doi.org/10.1137/1.9781611976106>.

Knuth, Donald E., Tracy Larrabee, and Paul M. Roberts. 1987. *Mathematical Writing*. <https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf>.

Luby, Stephen, and Dorothy L. Southern. 2022. *The Pathway to Publishing: A Guide to Quantitative Writing in the Health Sciences*. Springer International Publishing. <https://doi.org/10.1007/978-3-030-98175-4>.

Nature Physics. 2007. “Elements of Style.” *Nature Physics* 3: 581. <https://doi.org/10.1038/nphys724>.

Pinker, Steven. 2014. *The Sense of Style: The Thinking Person’s Guide to Writing in the 21st Century*. Viking.

Plain Language Action and Information Network. 2026. *Federal Plain Language Guidelines*. <https://github.com/GSA/plainlanguage.gov/tree/main/_pages/guidelines>.

Savage, Van, and Pamela Yeh. 2019. “Novelist Cormac McCarthy’s Tips on How to Write a Great Science Paper.” *Nature* 574 (7778): 441–42. <https://doi.org/10.1038/d41586-019-02918-5>.

Strunk, William, Jr. 1920. *The Elements of Style*. Harcourt, Brace; Howe. <https://www.gutenberg.org/ebooks/37134>.

Williams, Joseph M., and Joseph Bizup. 2017. *Style: Lessons in Clarity and Grace*. 12th ed. Pearson.
