# Rules and checks

Code

Published

Last modified: 2027-01-02 00:52:18 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this page. It also drafted the lists behind the tables. The author reviews each change to the page before it is published.

This page is for people who maintain this guide. It shows which writing rules a script already checks and which rules depend on a reader. The scripts, called checks, are in the [gha repository](https://github.com/Morrison-Lab/gha). Most of them run on every pull request that changes this guide, and a few run only in other repositories.

A check can catch some violations of a rule and miss others, so a rule with a check still needs a careful reader.

# 1 Count the rules in each group

Each rule is in one of three groups:

- **Has a check**: a script looks for violations of the rule, or for some of them.
- **Could have a check**: no script does yet, but one could find some violations.
- **Needs a reader**: a script could not tell whether a passage follows the rule.

| Chapter | Has a check | Could have a check | Needs a reader |
|:---|---:|---:|---:|
| [Describing an algorithm](chapters/algorithms.llms.md) | 0 | 1 | 5 |
| [Answering reviewers](chapters/answering-reviewers.llms.md) | 0 | 2 | 1 |
| [Correcting a published paper](chapters/published-corrections.llms.md) | 0 | 1 | 3 |
| [Writing a peer review](chapters/peer-reviews.llms.md) | 0 | 4 | 4 |
| [Designing assessments](chapters/assessment.llms.md) | 3 | 6 | 3 |
| [Avoiding clichés](chapters/avoid-cliches.llms.md) | 5 | 2 | 1 |
| [Citations and evidence](chapters/citations-evidence.llms.md) | 9 | 13 | 9 |
| [Conciseness](chapters/conciseness.llms.md) | 3 | 13 | 5 |
| [Defining terms clearly](chapters/defining-terms.llms.md) | 22 | 9 | 13 |
| [Writing derivations](chapters/derivations.llms.md) | 6 | 5 | 3 |
| [Writing exercises](chapters/exercises.llms.md) | 4 | 3 | 3 |
| [Figures and tables](chapters/figures-and-tables.llms.md) | 6 | 9 | 5 |
| [Notation for functions and variables](chapters/functions-variables.llms.md) | 1 | 7 | 1 |
| [Grammar](chapters/grammar.llms.md) | 2 | 11 | 6 |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | 3 | 6 | 6 |
| [Writing a literature review](chapters/literature-reviews.llms.md) | 0 | 4 | 2 |
| [Describing study participants](chapters/study-participants.llms.md) | 0 | 5 | 2 |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | 4 | 21 | 3 |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | 3 | 17 | 4 |
| [Naming terms](chapters/naming-terms.llms.md) | 4 | 1 | 3 |
| [Mathematical notation](chapters/notation.llms.md) | 11 | 8 | 5 |
| [Dividing notes into units](chapters/note-units.llms.md) | 6 | 3 | 2 |
| [Organizing a document](chapters/organizing-a-document.llms.md) | 12 | 7 | 3 |
| [Paper organization](chapters/paper-organization.llms.md) | 0 | 1 | 5 |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | 4 | 4 | 5 |
| [Linking terms and making assumptions explicit](chapters/referring-to-terms.llms.md) | 8 | 3 | 1 |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | 0 | 16 | 0 |
| [Writing a research proposal](chapters/research-proposals.llms.md) | 0 | 3 | 4 |
| [Writing instructions](chapters/instructions.llms.md) | 0 | 4 | 2 |
| [Talks and posters](chapters/slides-posters-figures.llms.md) | 0 | 4 | 1 |
| [Writing for the public](chapters/public-writing.llms.md) | 0 | 4 | 3 |
| [Writing survey questions](chapters/survey-questions.llms.md) | 0 | 4 | 5 |
| [Writing for code review and software](chapters/software-text.llms.md) | 0 | 9 | 1 |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | 7 | 8 | 1 |
| [Supporting claims](chapters/supporting-claims.llms.md) | 2 | 8 | 9 |
| [Writing code for teaching](chapters/teaching-code.llms.md) | 7 | 8 | 0 |
| [Illustrating teaching materials](chapters/teaching-illustrations.llms.md) | 4 | 3 | 0 |
| [Laying out teaching materials](chapters/teaching-layout.llms.md) | 3 | 3 | 1 |
| [Writing for teaching](chapters/teaching.llms.md) | 2 | 5 | 10 |
| [Writing theorems and proofs](chapters/theorems.llms.md) | 6 | 2 | 5 |
| [Word choice](chapters/word-choice.llms.md) | 9 | 7 | 2 |
| [Writing to clarify your thinking](chapters/writing-to-think.llms.md) | 0 | 0 | 6 |
| [Choosing writing tools](chapters/writing-tools.llms.md) | 2 | 1 | 4 |
| **All chapters** | **158** | **255** | **157** |

Table 1: Number of rules in each chapter, by whether a script checks them.

# 2 Write a check for these rules

No check looks for violations of these rules yet. The last column says what a script could flag. Each entry is a first idea that nobody has tried, and some of these scripts would flag good sentences too.

| Chapter | Rule | What a script could flag |
|:---|:---|:---|
| [Describing an algorithm](chapters/algorithms.llms.md) | [Write steps that a reader can follow in only one way](chapters/algorithms.llms.md#steps-one-way) | The words “until convergence” with no number in the same sentence |
| [Answering reviewers](chapters/answering-reviewers.llms.md) | [Lay out the response](chapters/answering-reviewers.llms.md#lay-out-the-response) | An answer in the same style as the reviewer’s comment above it |
| [Answering reviewers](chapters/answering-reviewers.llms.md) | [Answer each request](chapters/answering-reviewers.llms.md#answer-each-request) | A reviewer’s comment with no answer under it |
| [Correcting a published paper](chapters/published-corrections.llms.md) | [Word the notice so that a reader can replace the error](chapters/published-corrections.llms.md#word-the-notice) | A correction notice that gives no old value or no new value, or that says nothing about the conclusions |
| [Writing a peer review](chapters/peer-reviews.llms.md) | [Open with a summary of the manuscript](chapters/peer-reviews.llms.md#summarize-the-manuscript) | A review whose first paragraph names nothing from the manuscript |
| [Writing a peer review](chapters/peer-reviews.llms.md) | [Put the most important comments first](chapters/peer-reviews.llms.md#important-comments-first) | A review with no numbered comments |
| [Writing a peer review](chapters/peer-reviews.llms.md) | [Give the authors what they need to answer each comment](chapters/peer-reviews.llms.md#answerable-comments) | A comment that names no page, line, table, or figure |
| [Writing a peer review](chapters/peer-reviews.llms.md) | [Comment on the manuscript, not on its authors](chapters/peer-reviews.llms.md#comment-on-the-manuscript) | A sentence with “the authors do not understand” or “you failed to” |
| [Designing assessments](chapters/assessment.llms.md) | [State each learning objective as a task](chapters/assessment.llms.md#state-each-learning-objective-as-a-task) | An objective that starts with “understand”, “know”, or “learn” |
| [Designing assessments](chapters/assessment.llms.md) | [Match each question to an objective](chapters/assessment.llms.md#match-each-question-to-an-objective) | A question that names no objective |
| [Designing assessments](chapters/assessment.llms.md) | [Turn a rubric into a peer-review checklist](chapters/assessment.llms.md#turn-a-rubric-into-a-peer-review-checklist) | Points in a peer-review checklist |
| [Designing assessments](chapters/assessment.llms.md) | [State which calculator the exam allows](chapters/assessment.llms.md#state-which-calculator-the-exam-allows) | An exam whose cover does not mention a calculator |
| [Designing assessments](chapters/assessment.llms.md) | [Give each wrong option a specific error](chapters/assessment.llms.md#give-each-wrong-option-a-specific-error) | A wrong option whose explanation names no mistake |
| [Designing assessments](chapters/assessment.llms.md) | [Remove clues to the answer](chapters/assessment.llms.md#remove-clues-to-the-answer) | “all of the above”, “always”, or “never” in an option, or a correct option that is much longer than the others |
| [Avoiding clichés](chapters/avoid-cliches.llms.md) | [Match quantifiers such as “some” to the facts](chapters/avoid-cliches.llms.md#match-quantifiers-to-the-facts) | “some” or “many” beside a count that the text gives |
| [Avoiding clichés](chapters/avoid-cliches.llms.md) | [Formatting habits](chapters/avoid-cliches.llms.md#formatting-habits) | A bold lead-in on every bullet, or an emoji in a heading |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Preprints and non-peer-reviewed sources](chapters/citations-evidence.llms.md#preprints-and-non-peer-reviewed-sources) | A cited preprint that the text does not call a preprint |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Sources to generally avoid](chapters/citations-evidence.llms.md#sources-to-generally-avoid) | A citation of a site on a list of weak sources |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Link liberally](chapters/citations-evidence.llms.md#link-liberally) | A named package, site, or person with no link on its first mention in a page |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Link the name of a set of notes, a book, or a website](chapters/citations-evidence.llms.md#link-named-sites) | The name of a listed site with no link |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Link a phrase that no notes site covers](chapters/citations-evidence.llms.md#link-out-of-scope-phrases) | A code name, such as [`glm()`](https://rdrr.io/r/stats/glm.html), with no link |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Link the words, not a trailing citation](chapters/citations-evidence.llms.md#link-the-words) | A trailing citation after a name that could hold the link |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Link the part of the page you drew on](chapters/citations-evidence.llms.md#link-the-part) | A link to the top of a long page that has headings |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Name a theorem, figure, or section in another online document](chapters/citations-evidence.llms.md#name-outside-results) | A typed theorem, figure, or section number beside an outside link |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Number bracketed citations](chapters/citations-evidence.llms.md#number-bracketed-citations) | A sentence or list item that starts with a bare `@key`, for a reader to judge |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Cite at the end of the sentence, not in a “Source:” line](chapters/citations-evidence.llms.md#cite-at-sentence-end) | A line that starts with “Source:” |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Find the pages again after you split a cited sentence](chapters/citations-evidence.llms.md#recheck-split-citations) | An edited sentence whose citation kept its page numbers |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Copy organization names from their source](chapters/citations-evidence.llms.md#copy-organization-names-from-their-source) | A listed organization’s name with a different spelling |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Cite an alias directly](chapters/citations-evidence.llms.md#cite-an-alias-directly) | “also called” and a bold name with no citation after it |
| [Conciseness](chapters/conciseness.llms.md) | [Let a self-describing link stand alone](chapters/conciseness.llms.md#let-a-self-describing-link-stand-alone) | A site or repository name beside a bare URL that already shows it |
| [Conciseness](chapters/conciseness.llms.md) | [Write in the active voice](chapters/conciseness.llms.md#write-in-the-active-voice) | A passive verb, found by a grammar parser |
| [Conciseness](chapters/conciseness.llms.md) | [Lead with the subject](chapters/conciseness.llms.md#lead-with-the-subject) | A sentence that opens with “when”, “if”, or a phrase such as “in this study” |
| [Conciseness](chapters/conciseness.llms.md) | [Make the actor the subject, not a clause](chapters/conciseness.llms.md#make-the-actor-the-subject-not-a-clause) | A sentence that opens with “Whether” or “That” and has no comma after the clause |
| [Conciseness](chapters/conciseness.llms.md) | [Put the emphatic words at the end](chapters/conciseness.llms.md#put-the-emphatic-words-at-the-end) | A sentence that ends with a weak phrase, such as “as well” |
| [Conciseness](chapters/conciseness.llms.md) | [Limit complex sentence structures](chapters/conciseness.llms.md#limit-complex-sentence-structures) | A sentence with more than two dependent clauses, found by a grammar parser |
| [Conciseness](chapters/conciseness.llms.md) | [Write about the subject, not about the text](chapters/conciseness.llms.md#write-about-the-subject-not-about-the-text) | “this section describes” and similar phrases |
| [Conciseness](chapters/conciseness.llms.md) | [Say something in every block](chapters/conciseness.llms.md#say-something-in-every-block) | A block whose only text is a link or a cross-reference |
| [Conciseness](chapters/conciseness.llms.md) | [Keep the writer out of the way](chapters/conciseness.llms.md#keep-the-writer-out-of-the-way) | “I think”, “we believe”, and similar phrases |
| [Conciseness](chapters/conciseness.llms.md) | [Avoid double negatives](chapters/conciseness.llms.md#avoid-double-negatives) | Two negative words in one clause |
| [Conciseness](chapters/conciseness.llms.md) | [State a two-way outcome as two cases](chapters/conciseness.llms.md#two-way-outcomes) | “by whether” after two quoted labels |
| [Conciseness](chapters/conciseness.llms.md) | [Put lists in bullet points](chapters/conciseness.llms.md#put-lists-in-bullet-points) | A sentence that lists three or more long phrases |
| [Conciseness](chapters/conciseness.llms.md) | [Write to communicate, not to impress](chapters/conciseness.llms.md#write-to-communicate-not-to-impress) | A listed word that has a plainer synonym |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Open a definition with the bold term as its subject](chapters/defining-terms.llms.md#open-with-the-term) | A `#def-` div whose first sentence does not open with its bold term |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Define a term by what it is, not by what it does](chapters/defining-terms.llms.md#define-by-what-it-is) | A definition that says “is used to” and names no category |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Name a function’s inputs as arguments, and make the analyst’s choice the subject](chapters/defining-terms.llms.md#definition-arguments-and-choices) | “varies” or “is fixed” in a definition |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Define a term directly, not as a modification of another term](chapters/defining-terms.llms.md#define-a-term-directly) | “with … replaced by” in a `#def-` div |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Tell a definition apart from a way to compute it](chapters/defining-terms.llms.md#tell-a-definition-from-a-computation) | The words “definition of” just before a code block |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Define a statistical model by its distribution](chapters/defining-terms.llms.md#define-a-model-by-its-distribution) | A `#def-` div for a regression model that shows no distribution of the outcome |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Define a probability distribution by its density or mass function](chapters/defining-terms.llms.md#define-a-distribution-by-its-density) | A `#def-` div for a distribution that shows no density or mass function |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Give a count its own symbol](chapters/defining-terms.llms.md#give-a-count-its-own-symbol) | A fraction whose numerator is a sum with no symbol of its own |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Common pitfalls to avoid](chapters/defining-terms.llms.md#common-pitfalls-to-avoid) | A definition that uses its bold term again after “is” |
| [Writing derivations](chapters/derivations.llms.md) | [Stating assumptions before using them](chapters/derivations.llms.md#stating-assumptions-before-using-them) | A step whose reason names an assumption that the text above it does not state |
| [Writing derivations](chapters/derivations.llms.md) | [Introducing a symbol in its own sentence](chapters/derivations.llms.md#introducing-a-symbol-in-its-own-sentence) | A sentence that opens with “With” and a formula followed by “the” or “its” |
| [Writing derivations](chapters/derivations.llms.md) | [Name a step by its standard rule](chapters/derivations.llms.md#name-a-step-by-its-standard-rule) | “split the sum”, “pull out the constant”, and similar informal reasons |
| [Writing derivations](chapters/derivations.llms.md) | [Link each reason inside the math](chapters/derivations.llms.md#link-each-reason-inside-the-math) | A reason in a derivation that names a theorem or a definition and has no link |
| [Writing derivations](chapters/derivations.llms.md) | [Color where a result is used](chapters/derivations.llms.md#color-where-a-result-is-used) | A colored result that loses its color in a later step |
| [Writing exercises](chapters/exercises.llms.md) | [Leave a step to the reader only as an exercise](chapters/exercises.llms.md#leave-a-step-to-the-reader-only-as-an-exercise) | “left to the reader” and similar phrases outside an exercise |
| [Writing exercises](chapters/exercises.llms.md) | [Follow every example with an exercise and solution](chapters/exercises.llms.md#follow-every-example-with-an-exercise-and-solution) | An example with no exercise and solution right after it |
| [Writing exercises](chapters/exercises.llms.md) | [Limit the repeats of one example or exercise](chapters/exercises.llms.md#limit-the-repeats-of-one-example-or-exercise) | Three or more examples or exercises whose wording matches once numbers, math, and code are masked, for a reader to judge |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Show the result in a figure](chapters/figures-and-tables.llms.md#sec-show-in-a-figure) | A results section with no figure |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Place each figure and table near its text](chapters/figures-and-tables.llms.md#figures-and-tables) | A figure or table that no earlier sentence cites |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Match sizes on the page to the numbers](chapters/figures-and-tables.llms.md#sec-misleading-scales) | A bar chart whose axis does not include zero |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Match the color map to the data](chapters/figures-and-tables.llms.md#sec-color-maps) | A rainbow color map in the code of a figure |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Combine panels with Quarto layout or in code](chapters/figures-and-tables.llms.md#sec-combine-panels) | A chunk with `fig-subcap` inside a parent figure div |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Subfigures with language tabsets](chapters/figures-and-tables.llms.md#subfigures-with-language-tabsets) | Subfigure divs inside a language tabset |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Subtables](chapters/figures-and-tables.llms.md#subtables) | A subtable with no caption of its own |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Give a summary table one column per group](chapters/figures-and-tables.llms.md#summary-table-by-group) | A summary table with no count in a column’s heading |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Line up the numbers in a table for comparison](chapters/figures-and-tables.llms.md#comparable-numbers) | A column of numbers that is not aligned to the right, or that mixes numbers of decimal places |
| [Notation for functions and variables](chapters/functions-variables.llms.md) | [Functions and their values](chapters/functions-variables.llms.md#functions-and-their-values) | “the function $f(x)$” and similar phrases |
| [Notation for functions and variables](chapters/functions-variables.llms.md) | [Types of functions and procedures](chapters/functions-variables.llms.md#types-of-functions-and-procedures) | “a map from” and “the map”, for a reader to judge |
| [Notation for functions and variables](chapters/functions-variables.llms.md) | [Name a function’s domain and codomain in words, with “from” and “to”](chapters/functions-variables.llms.md#naming-domain-and-codomain) | A function definition with no “from” and “to”, or no arrow notation |
| [Notation for functions and variables](chapters/functions-variables.llms.md) | [Random variables and their values](chapters/functions-variables.llms.md#random-variables-and-their-values) | A capital letter called a value, or a lowercase letter called a random variable |
| [Notation for functions and variables](chapters/functions-variables.llms.md) | [Matching names and notation](chapters/functions-variables.llms.md#matching-names-and-notation) | A listed quantity written with another quantity’s macro |
| [Notation for functions and variables](chapters/functions-variables.llms.md) | [Give each quantity its own symbol](chapters/functions-variables.llms.md#give-each-quantity-its-own-symbol) | One symbol defined twice in a page |
| [Notation for functions and variables](chapters/functions-variables.llms.md) | [Label every inline symbol](chapters/functions-variables.llms.md#label-every-inline-symbol) | A symbol with no noun before it |
| [Grammar](chapters/grammar.llms.md) | [Restrictive vs. non-restrictive clauses: that vs. which](chapters/grammar.llms.md#restrictive-vs.-non-restrictive-clauses-that-vs.-which) | “which” with no comma before it |
| [Grammar](chapters/grammar.llms.md) | [Do not omit relative pronouns](chapters/grammar.llms.md#do-not-omit-relative-pronouns) | A noun followed by a clause with no “that”, found by a grammar parser |
| [Grammar](chapters/grammar.llms.md) | [Quantifiers used as pronouns](chapters/grammar.llms.md#quantifiers-used-as-pronouns) | “both”, “each”, or “some” with no noun after it |
| [Grammar](chapters/grammar.llms.md) | [Make the subject of a sentence the one that does the action of its opening “-ing” phrase](chapters/grammar.llms.md#attach-an-opening-phrase-to-the-subject) | An opening “-ing” phrase, for a reader to judge |
| [Grammar](chapters/grammar.llms.md) | [Put “only” right before what it limits](chapters/grammar.llms.md#put-only-next-to-what-it-limits) | “only” right before a verb, for a reader to judge |
| [Grammar](chapters/grammar.llms.md) | [Name the object of a relational noun](chapters/grammar.llms.md#relational-nouns) | A listed noun, such as “effect” or “reason”, with no “of”, “on”, or “for” after it |
| [Grammar](chapters/grammar.llms.md) | [State what a necessity word is for](chapters/grammar.llms.md#state-what-a-necessity-word-is-for) | “must” or “should” with no purpose or condition in the sentence |
| [Grammar](chapters/grammar.llms.md) | [Match each verb to its subject](chapters/grammar.llms.md#match-each-verb-to-its-subject) | A verb whose number differs from its subject’s, found by a grammar parser |
| [Grammar](chapters/grammar.llms.md) | [Treat “data” as plural](chapters/grammar.llms.md#treat-data-as-plural) | “data is”, “data was”, or “this data” |
| [Grammar](chapters/grammar.llms.md) | [Join two independent clauses with more than a comma](chapters/grammar.llms.md#join-two-independent-clauses-with-more-than-a-comma) | A comma splice or a sentence fragment, found by a grammar parser |
| [Grammar](chapters/grammar.llms.md) | [Hyphenate a compound modifier before its noun](chapters/grammar.llms.md#hyphenate-a-compound-modifier-before-its-noun) | A number and a spelled-out unit with no hyphen before a noun, or a hyphen after an “-ly” adverb |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Use common words, and define technical ones](chapters/inclusive-writing.llms.md#use-common-words-and-define-technical-ones) | A rare word that no definition covers |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Say when a common word has a technical meaning](chapters/inclusive-writing.llms.md#say-when-a-common-word-has-a-technical-meaning) | A listed word, such as “significant”, with no link to its definition |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Spell out abbreviations](chapters/inclusive-writing.llms.md#spell-out-abbreviations) | An abbreviation with no full form before it |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Write positive statements](chapters/inclusive-writing.llms.md#write-positive-statements) | A listed negative phrase, such as “not many” |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Rewrite noun strings and hidden verbs](chapters/inclusive-writing.llms.md#rewrite-noun-strings-and-hidden-verbs) | Four or more nouns in a row, or “the standardization of” and similar phrases |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Aim for at most 150 words in a paragraph](chapters/inclusive-writing.llms.md#keep-paragraphs-short) | A paragraph of more than 250 words |
| [Writing a literature review](chapters/literature-reviews.llms.md) | [Say how you looked for studies](chapters/literature-reviews.llms.md#report-the-search) | A review article with no database named in it |
| [Writing a literature review](chapters/literature-reviews.llms.md) | [Organize the review by question, not by study](chapters/literature-reviews.llms.md#organize-by-question) | Several paragraphs in a row that open with an author-year citation |
| [Writing a literature review](chapters/literature-reviews.llms.md) | [Compare the studies’ estimates, not their significance](chapters/literature-reviews.llms.md#compare-estimates) | A count of studies beside “significant” or “found no effect” |
| [Writing a literature review](chapters/literature-reviews.llms.md) | [Say what the studies leave unanswered](chapters/literature-reviews.llms.md#state-the-gap) | “Little is known” or “more research is needed” |
| [Describing study participants](chapters/study-participants.llms.md) | [Say why you report each characteristic](chapters/study-participants.llms.md#why-each-characteristic) | A table of participants whose Methods give no reason for a characteristic |
| [Describing study participants](chapters/study-participants.llms.md) | [Report sex or gender, whichever you recorded](chapters/study-participants.llms.md#sex-and-gender) | “gender” beside “male” and “female”, for a reader to judge |
| [Describing study participants](chapters/study-participants.llms.md) | [Name every group](chapters/study-participants.llms.md#name-every-group) | “non-White”, or an “other” row with no note |
| [Describing study participants](chapters/study-participants.llms.md) | [Use words that describe people](chapters/study-participants.llms.md#words-for-people) | “Caucasian”, “race/ethnicity”, or “Blacks” outside a quotation |
| [Describing study participants](chapters/study-participants.llms.md) | [Explain differences between groups without assuming a biological cause](chapters/study-participants.llms.md#explain-group-differences) | A causal verb whose subject is race, sex, or gender, for a reader to judge |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Document order](chapters/manuscript-submission.llms.md#document-order) | Manuscript sections that are out of order |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Title page](chapters/manuscript-submission.llms.md#title-page) | A title page with a missing item |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Structured abstract](chapters/manuscript-submission.llms.md#structured-abstract) | An abstract with a missing heading, or with too many words |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Plain-language summary](chapters/manuscript-submission.llms.md#plain-language-summary) | A plain-language summary that is too long or uses an undefined term |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Introduction](chapters/manuscript-submission.llms.md#introduction) | An introduction with more than three paragraphs |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Methods](chapters/manuscript-submission.llms.md#methods) | A result reported in the Methods |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Report a regression model for its purpose](chapters/manuscript-submission.llms.md#regression-models) | A table of model coefficients with no intervals |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Limitations](chapters/manuscript-submission.llms.md#limitations) | A Discussion that never names a limitation |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Conclusions](chapters/manuscript-submission.llms.md#conclusions) | A conclusions section with more than four sentences |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Report the missing data](chapters/manuscript-submission.llms.md#missing-data) | A manuscript that never mentions missing data |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [State a causal aim as causal](chapters/manuscript-submission.llms.md#causal-claims) | A causal verb, such as “reduces”, in a sentence that names no assumption, for a reader to judge |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Reporting guidelines](chapters/manuscript-submission.llms.md#reporting-guidelines) | A manuscript that names no reporting guideline |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Supplement](chapters/manuscript-submission.llms.md#supplement) | A supplement item that the main text never mentions |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Abbreviations](chapters/manuscript-submission.llms.md#abbreviations) | An abbreviation in the title, one that is used once, or one that is never spelled out |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Software](chapters/manuscript-submission.llms.md#cite-software) | A named package with no citation or no version |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Datasets](chapters/manuscript-submission.llms.md#cite-datasets) | A named dataset with no citation |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Required statements](chapters/manuscript-submission.llms.md#required-statements) | A manuscript with a missing statement, such as the funding statement |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Rendering and layout in Quarto](chapters/manuscript-submission.llms.md#rendering-and-layout-in-quarto) | A rendered file with a broken cross-reference or a missing caption |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Write the cover letter for the editor](chapters/manuscript-submission.llms.md#cover-letter) | A cover letter that praises the journal, or that gives a main number without its interval |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Manuscript layout for journal submission](chapters/manuscript-submission.llms.md#sec-submission-layout) | A float before the references, or a caption apart from its float |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Check the rendered layout](chapters/manuscript-submission.llms.md#check-the-rendered-layout) | A rendered page with a split table or an overflowing line |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Keep formulas inside sentences](chapters/mathematical-writing.llms.md#keep-formulas-inside-sentences) | A displayed formula with no sentence around it |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Separate formulas with words](chapters/mathematical-writing.llms.md#separate-formulas-with-words) | Two inline formulas with only a comma or a space between them |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Do not start a sentence with a symbol](chapters/mathematical-writing.llms.md#do-not-start-a-sentence-with-a-symbol) | A sentence that starts with a formula |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Write logical symbols as words in prose, and as symbols in displays](chapters/mathematical-writing.llms.md#write-logical-symbols-as-words) | A logical symbol, such as $\Rightarrow$, in a sentence |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Use quantifier symbols in displayed equations](chapters/mathematical-writing.llms.md#use-quantifier-symbols-in-displays) | “for every”, “for all”, or “there exists” in words inside a displayed equation |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Put each quantifier before the statement it governs](chapters/mathematical-writing.llms.md#put-quantifiers-first) | A trailing “for every” in a sentence that has a second quantifier |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Tie formulas together with commentary](chapters/mathematical-writing.llms.md#tie-formulas-together-with-commentary) | Two displayed equations with no words between them |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Name each predicate inside a formula](chapters/mathematical-writing.llms.md#name-predicates-in-formulas) | `\text{is ...}` inside a formula, outside set-builder notation |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Keep the formula when you reword the passage](chapters/mathematical-writing.llms.md#keep-the-formula-when-you-reword-the-passage) | An edit to prose that removes a formula |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Introduce a theorem with a sentence](chapters/mathematical-writing.llms.md#introduce-a-theorem-with-a-sentence) | A theorem right after a heading, with no sentence before it |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Lead in to each stage of a sequence with a sentence](chapters/mathematical-writing.llms.md#lead-in-each-stage-with-a-sentence) | A line such as “Step 1:” with no verb |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Punctuate a displayed formula as part of its sentence](chapters/mathematical-writing.llms.md#punctuate-displayed-formulas) | A displayed formula with no comma or period after it |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [State in the display where the equation holds](chapters/mathematical-writing.llms.md#state-in-the-display-where-the-equation-holds) | A displayed equation with no range, after a sentence that limits a variable’s values, for a reader to judge |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Write numbers according to how they are used](chapters/mathematical-writing.llms.md#write-numbers-according-to-how-they-are-used) | A numeral under ten that is used as an adjective |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Keep subscripts under control](chapters/mathematical-writing.llms.md#keep-subscripts-under-control) | A subscript on a subscript |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Choose the voice and the person](chapters/mathematical-writing.llms.md#choose-the-voice-and-the-person) | “I” in a mathematical argument |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Use the present tense](chapters/mathematical-writing.llms.md#use-the-present-tense) | “we will show” and similar phrases |
| [Naming terms](chapters/naming-terms.llms.md) | [Show a concept’s definition on the page named after it](chapters/naming-terms.llms.md#define-the-concept-in-the-title) | A page whose title is the title of a `#def-` div on another page, with no `#def-` or `.recall` div for it |
| [Mathematical notation](chapters/notation.llms.md) | [Constraining a complicated middle term](chapters/notation.llms.md#constraining-a-complicated-middle-term) | A chain of inequalities with a long middle term |
| [Mathematical notation](chapters/notation.llms.md) | [Writing a minimizer with arg min](chapters/notation.llms.md#writing-a-minimizer-with-arg-min) | “=” before an arg min, for a reader to judge |
| [Mathematical notation](chapters/notation.llms.md) | [Naming covariate groups and outcome classes](chapters/notation.llms.md#naming-covariate-groups-and-outcome-classes) | “class” beside a covariate, or “group” beside an outcome |
| [Mathematical notation](chapters/notation.llms.md) | [Abstracting sub-expressions you are not manipulating](chapters/notation.llms.md#abstract-unused-subexpressions) | A long sub-expression that repeats unchanged across the steps |
| [Mathematical notation](chapters/notation.llms.md) | [Writing dot products](chapters/notation.llms.md#writing-dot-products) | A dot product written with a transpose |
| [Mathematical notation](chapters/notation.llms.md) | [Developing the notation for one analysis](chapters/notation.llms.md#developing-the-notation-for-one-analysis) | A symbol that the notation table does not list |
| [Mathematical notation](chapters/notation.llms.md) | [Writing out notational shorthands](chapters/notation.llms.md#writing-out-notational-shorthands) | A sum, product, or integral with no limits, or with only an index under it, such as $\sum_x$ |
| [Mathematical notation](chapters/notation.llms.md) | [Writing the same characteristic of two variables](chapters/notation.llms.md#writing-the-same-characteristic-of-two-variables) | Two different letters, or a symbol with no subscript, for the variances of two variables that can differ, for a reader to judge |
| [Dividing notes into units](chapters/note-units.llms.md) | [Choose a remark or a callout by what the block is about](chapters/note-units.llms.md#choose-a-remark-or-a-callout-by-what-the-block-is-about) | A remark with no math in it, for a reader to judge |
| [Dividing notes into units](chapters/note-units.llms.md) | [Reuse one written version of each result](chapters/note-units.llms.md#reuse-one-written-version-of-each-result) | Two results with nearly the same statement |
| [Dividing notes into units](chapters/note-units.llms.md) | [Finish each unit completely](chapters/note-units.llms.md#finish-each-unit-completely) | “TODO”, an empty block, or a sentence that ends in “…” |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [Give each page one topic](chapters/organizing-a-document.llms.md#one-topic-per-page) | A page title that joins two nouns with “and” |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [Name each menu group for the topic its pages share](chapters/organizing-a-document.llms.md#page-groups) | A menu group name that joins nouns |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [Name the button that opens the list of pages](chapters/organizing-a-document.llms.md#name-the-menu-button) | A Quarto site with a sidebar whose style sheet never shows the button’s label |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [Keep only the web page in a site’s search](chapters/organizing-a-document.llms.md#search-one-format) | A Quarto site that publishes revealjs slides without `search: false` |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [Keep a road map in step with the document](chapters/organizing-a-document.llms.md#keep-a-road-map-in-step-with-the-document) | A road map whose links are not in the order of the sections |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [Lead with what is true](chapters/organizing-a-document.llms.md#lead-with-what-is-true) | “however” or “actually” soon after a claim, for a reader to judge |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [Check that the document does not contradict itself](chapters/organizing-a-document.llms.md#check-for-contradictions) | Two different values for one named number |
| [Paper organization](chapters/paper-organization.llms.md) | [Put the sections in the usual order](chapters/paper-organization.llms.md#put-the-sections-in-the-usual-order) | Paper sections that are out of order |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | [Quote the original](chapters/quoting-and-crediting.llms.md#quote-the-original) | “quoted in” or “as cited in” |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | [Mark each cut in a quotation](chapters/quoting-and-crediting.llms.md#mark-each-cut) | A piece of a quotation, split at each “…” and each bracketed change, that is not in the cited source, when a script can read the source |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | [Put the content first](chapters/quoting-and-crediting.llms.md#put-the-content-first) | A heading or sentence that starts with an author’s name |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | [Cite the original for named results](chapters/quoting-and-crediting.llms.md#cite-the-original-for-named-results) | A named theorem or method with no citation |
| [Linking terms and making assumptions explicit](chapters/referring-to-terms.llms.md) | [Introduce an object with “a” before you call it “the”](chapters/referring-to-terms.llms.md#introduce-an-object-with-a) | “The” plus a noun plus a symbol that no earlier sentence of the passage introduces |
| [Linking terms and making assumptions explicit](chapters/referring-to-terms.llms.md) | [Write “the” in mathematics only for an object shown to be unique](chapters/referring-to-terms.llms.md#the-claims-uniqueness) | “the” before “minimizer” and similar words, for a reader to judge |
| [Linking terms and making assumptions explicit](chapters/referring-to-terms.llms.md) | [Use a deductive connective only before an entailment](chapters/referring-to-terms.llms.md#use-a-deductive-connective-only-before-an-entailment) | “so” or “therefore”, for a reader to judge |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Format each number](chapters/reporting-statistics.llms.md#format-each-number) | A *P* value written as 0.000, or too many decimal places |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Write each quantity with its unit](chapters/reporting-statistics.llms.md#quantities-with-units) | A unit such as “sec”, “cc”, or “mg/kg/day”, or a number joined to its unit with no space |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Choose a readable unit before a power of ten](chapters/reporting-statistics.llms.md#powers-of-ten) | A number such as “3.2e-05” in prose, or a power of ten in a table heading |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Convert a value to another unit](chapters/reporting-statistics.llms.md#convert-units) | A converted value in parentheses with many more digits than the value before it |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Describe how much the data vary with the SD, not the standard error](chapters/reporting-statistics.llms.md#sd-not-se) | “±”, or a standard error beside a mean of the data |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Say which analyses were planned and which are exploratory](chapters/reporting-statistics.llms.md#planned-or-exploratory) | A document that never says “planned” or “exploratory” |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Say what each percentage is a percentage of](chapters/reporting-statistics.llms.md#percentage-of-what) | A percentage in a sentence with no count and no group after “of” |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Give the number beside a word such as “likely”](chapters/reporting-statistics.llms.md#probability-words) | “likely” and similar words with no number beside them |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Check the words around a computed number](chapters/reporting-statistics.llms.md#words-around-numbers) | “fell”, “most”, and similar words beside a computed number |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Reverse the signs of a confidence interval’s ends, and swap the ends](chapters/reporting-statistics.llms.md#reverse-the-interval) | An interval whose first end is larger than its second |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Do not sort results by significance](chapters/reporting-statistics.llms.md#significance) | “nonsignificant”, “trend toward”, and similar phrases |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Give absolute effects beside relative ones](chapters/reporting-statistics.llms.md#absolute-and-relative) | A ratio with no rates or risks beside it |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Say whether a change is in percentage points or in percent](chapters/reporting-statistics.llms.md#percentage-points) | A change between two percentages that is given with “%” and no “percentage points” |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Describe a confidence interval without misreading it](chapters/reporting-statistics.llms.md#interval-misreadings) | “95% probability” beside a confidence interval |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Report a Bayesian analysis in full](chapters/reporting-statistics.llms.md#bayesian-analysis) | “confidence interval” in a Bayesian analysis, or an analysis with no stated priors |
| [Reporting statistics](chapters/reporting-statistics.llms.md) | [Report a simulation study in full](chapters/reporting-statistics.llms.md#simulation-study) | A page that reports a simulation and never names a Monte Carlo standard error |
| [Writing a research proposal](chapters/research-proposals.llms.md) | [Name what each aim will produce](chapters/research-proposals.llms.md#aim-products) | An aim that starts with “explore” or “investigate” |
| [Writing a research proposal](chapters/research-proposals.llms.md) | [Say what your earlier data imply for the plan](chapters/research-proposals.llms.md#preliminary-data) | A study size with no interval width or power beside it |
| [Writing a research proposal](chapters/research-proposals.llms.md) | [Describe the same plan in every document](chapters/research-proposals.llms.md#same-plan-everywhere) | A study size that differs between two parts of an application |
| [Writing instructions](chapters/instructions.llms.md) | [Give every detail that could change the outcome](chapters/instructions.llms.md#details-that-matter) | A numbered step that says “briefly”, “as usual”, or “at room temperature” |
| [Writing instructions](chapters/instructions.llms.md) | [Put a warning before the step that it is about](chapters/instructions.llms.md#warn-before-the-step) | A paragraph after a numbered list that starts with “Note”, “Warning”, or “Caution” |
| [Writing instructions](chapters/instructions.llms.md) | [Say how the reader can tell that a step worked](chapters/instructions.llms.md#signs-of-success) | A numbered step that says “make sure” and gives no sign to look for |
| [Writing instructions](chapters/instructions.llms.md) | [Give each version a number and a date](chapters/instructions.llms.md#number-each-version) | “a standard procedure” or “standard methods” in a methods section |
| [Talks and posters](chapters/slides-posters-figures.llms.md) | [Write a conference abstract that stands alone](chapters/slides-posters-figures.llms.md#conference-abstract) | A conference abstract that says “results will be discussed” or leaves out the main number that the study has |
| [Talks and posters](chapters/slides-posters-figures.llms.md) | [Plan a talk around one message](chapters/slides-posters-figures.llms.md#plan-a-talk) | A deck with more slides than minutes, or a closing slide that says only “Questions?” |
| [Talks and posters](chapters/slides-posters-figures.llms.md) | [Guidelines for slide decks](chapters/slides-posters-figures.llms.md#sec-slide-deck-guidelines) | A slide that holds too many words, or a deck with no slide numbers |
| [Talks and posters](chapters/slides-posters-figures.llms.md) | [Guidelines for posters](chapters/slides-posters-figures.llms.md#sec-poster-guidelines) | A poster with too many words or with small text |
| [Writing for the public](chapters/public-writing.llms.md) | [Open with the finding](chapters/public-writing.llms.md#open-with-the-finding) | A first sentence that says only that a study was published |
| [Writing for the public](chapters/public-writing.llms.md) | [Give a risk as a count of people](chapters/public-writing.llms.md#risk-as-a-count) | A percentage reduction with no count in the same paragraph |
| [Writing for the public](chapters/public-writing.llms.md) | [Say what you do not know in the main text](chapters/public-writing.llms.md#say-what-you-do-not-know) | “More research is needed” |
| [Writing for the public](chapters/public-writing.llms.md) | [Put the facts that a journalist needs in the press release](chapters/public-writing.llms.md#press-release-contents) | A press release with no link to the paper, or no contact |
| [Writing survey questions](chapters/survey-questions.llms.md) | [Ask one question at a time](chapters/survey-questions.llms.md#one-question-at-a-time) | The word “and” in a quoted survey question, for a reader to judge |
| [Writing survey questions](chapters/survey-questions.llms.md) | [Do not suggest an answer](chapters/survey-questions.llms.md#no-suggested-answer) | A question that opens with “Don’t you” |
| [Writing survey questions](chapters/survey-questions.llms.md) | [Ask for an amount, not for agreement](chapters/survey-questions.llms.md#amount-not-agreement) | The words “strongly agree” in a draft survey question |
| [Writing survey questions](chapters/survey-questions.llms.md) | [Give every answer exactly one place](chapters/survey-questions.llms.md#one-place-for-each-answer) | Number ranges in a list of choices that share an end point |
| [Writing for code review and software](chapters/software-text.llms.md) | [Say what changed and why](chapters/software-text.llms.md#say-what-changed-and-why) | A pull request or commit message with no body |
| [Writing for code review and software](chapters/software-text.llms.md) | [Settle each question you raise](chapters/software-text.llms.md#settle-each-question-you-raise) | “whether” with “is not settled”, “remains open”, or a similar phrase |
| [Writing for code review and software](chapters/software-text.llms.md) | [Report a problem with what a reader needs to reproduce it](chapters/software-text.llms.md#report-a-problem) | An issue about a failure with no code block and no numbered steps |
| [Writing for code review and software](chapters/software-text.llms.md) | [Comment code sparingly](chapters/software-text.llms.md#comment-code-sparingly) | A comment that repeats the words of the line under it |
| [Writing for code review and software](chapters/software-text.llms.md) | [Check CRAN before you name an R package](chapters/software-text.llms.md#check-cran-before-you-name-an-r-package) | A new package whose name is already on CRAN |
| [Writing for code review and software](chapters/software-text.llms.md) | [Answer a newcomer’s questions in the README](chapters/software-text.llms.md#readme) | A README that names no license or a software README with no install command |
| [Writing for code review and software](chapters/software-text.llms.md) | [Describe each variable in a data dictionary](chapters/software-text.llms.md#data-dictionary) | A data dictionary row whose description only repeats the column name |
| [Writing for code review and software](chapters/software-text.llms.md) | [Write release notes for the user](chapters/software-text.llms.md#write-release-notes-for-the-user) | A release note that names an internal function or file |
| [Writing for code review and software](chapters/software-text.llms.md) | [Nest document source files by heading level](chapters/software-text.llms.md#nest-document-source-files-by-heading-level) | An include file whose folder does not match its heading |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | [Define an estimator by its strategy, then derive its formula](chapters/statistical-terms.llms.md#introduce-an-estimator) | An estimator’s definition that gives its closed form, or only the name or symbol of another estimator |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | [Name the target of every estimator and predictor](chapters/statistical-terms.llms.md#name-the-target-of-every-estimator-and-predictor) | “estimator” or “predictor” with no “of” after it |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | [Say which error](chapters/statistical-terms.llms.md#say-which-error) | “error” with no word before it that says which one |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | [Qualify “mean” and “average” as population or sample](chapters/statistical-terms.llms.md#qualify-mean-and-average-as-population-or-sample) | “mean” or “average” with no “population” or “sample” beside it |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | [Name the model and the fitting method separately](chapters/statistical-terms.llms.md#name-the-model-and-the-fitting-method-separately) | “OLS model” and similar phrases |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | [Make the fitted model the subject, not the fitting procedure](chapters/statistical-terms.llms.md#make-the-fitted-model-the-subject-not-the-fitting-procedure) | “the procedure predicts” and “choose among procedures” |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | [Call the exponentiated coefficient an odds multiplier](chapters/statistical-terms.llms.md#call-the-exponentiated-coefficient-an-odds-multiplier) | “odds ratio” beside an exponentiated coefficient |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Claim only what the argument needs](chapters/supporting-claims.llms.md#claim-only-what-the-argument-needs) | “only”, “always”, or “never”, for a reader to judge |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Empirical claims](chapters/supporting-claims.llms.md#empirical-claims) | A sentence with a number and no citation |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Do not force a choice between two options](chapters/supporting-claims.llms.md#avoid-false-dichotomies) | “either … or”, for a reader to judge |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Check each summary against the text it summarizes](chapters/supporting-claims.llms.md#check-summaries) | A number in the abstract that the text does not hold |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Compare the whole group before you write a superlative](chapters/supporting-claims.llms.md#check-superlatives) | “the most common”, “the largest”, or “the first”, for a reader to judge |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Correct a wrong value instead of warning about it](chapters/supporting-claims.llms.md#correct-the-value) | “should be” or “is wrong” in a note beside a table, for a reader to judge |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Do not substitute flippancy for support](chapters/supporting-claims.llms.md#do-not-substitute-flippancy-for-support) | “trivial”, “obvious”, “clearly”, and similar words |
| [Supporting claims](chapters/supporting-claims.llms.md) | [“Trivial” and “trivially”](chapters/supporting-claims.llms.md#trivial-and-trivially) | “trivial” or “trivially” |
| [Writing code for teaching](chapters/teaching-code.llms.md) | [Keep each step’s code in one chunk, and put parallel chunks in a language tabset](chapters/teaching-code.llms.md#keep-each-steps-code-in-one-chunk-and-put-parallel-chunks-in-a-language-tabset) | An R chunk and a Python chunk for one step with no tabset around them |
| [Writing code for teaching](chapters/teaching-code.llms.md) | [Present R results with modern packages](chapters/teaching-code.llms.md#present-r-results-with-modern-packages) | A listed base R function, such as [`summary()`](https://rdrr.io/r/base/summary.html), in a chunk that readers see |
| [Writing code for teaching](chapters/teaching-code.llms.md) | [Include code from files instead of copying it](chapters/teaching-code.llms.md#include-code-from-files-instead-of-copying-it) | The same code in two chunks |
| [Writing code for teaching](chapters/teaching-code.llms.md) | [Comment every code chunk to say what and why](chapters/teaching-code.llms.md#comment-every-code-chunk-to-say-what-and-why) | A chunk with no comment |
| [Writing code for teaching](chapters/teaching-code.llms.md) | [Introduce every function in a programming primer](chapters/teaching-code.llms.md#introduce-every-function-in-a-programming-primer) | A function that the primer does not list |
| [Writing code for teaching](chapters/teaching-code.llms.md) | [Explain or link each piece of code notation at its first use](chapters/teaching-code.llms.md#explain-or-link-each-piece-of-code-notation-at-its-first-use) | A piece of code notation in a code chunk that neither its page nor an earlier page explains or links |
| [Writing code for teaching](chapters/teaching-code.llms.md) | [Hide a chunk that checks the page](chapters/teaching-code.llms.md#hide-a-chunk-that-checks-the-page) | A visible chunk that holds only [`stopifnot()`](https://rdrr.io/r/base/stopifnot.html) or `assert` |
| [Writing code for teaching](chapters/teaching-code.llms.md) | [Put a full command in a code block, not in inline code](chapters/teaching-code.llms.md#put-a-full-command-in-a-code-block-not-in-inline-code) | Inline code that starts with a command name and has arguments |
| [Illustrating teaching materials](chapters/teaching-illustrations.llms.md) | [Invent numbers only when real data cannot make the point](chapters/teaching-illustrations.llms.md#invent-numbers-only-when-real-data-cannot-make-the-point) | “suppose” followed by typed round numbers in an example on a page that loads a dataset, for a reader to judge |
| [Illustrating teaching materials](chapters/teaching-illustrations.llms.md) | [Pair exploratory data analysis with plots](chapters/teaching-illustrations.llms.md#pair-exploratory-data-analysis-with-plots) | A data analysis page with no plot |
| [Illustrating teaching materials](chapters/teaching-illustrations.llms.md) | [Store structured data in structured formats](chapters/teaching-illustrations.llms.md#store-structured-data-in-structured-formats) | A long table that is typed by hand |
| [Laying out teaching materials](chapters/teaching-layout.llms.md) | [Open each page with a list of its prerequisites](chapters/teaching-layout.llms.md#open-each-page-with-its-prerequisites) | A page with no list of prerequisites at its top |
| [Laying out teaching materials](chapters/teaching-layout.llms.md) | [Fold a one-paragraph section into its neighbor](chapters/teaching-layout.llms.md#fold-a-one-paragraph-section-into-its-neighbor) | A section of one short paragraph |
| [Laying out teaching materials](chapters/teaching-layout.llms.md) | [Keep a deck’s text at its default size or larger](chapters/teaching-layout.llms.md#keep-slide-text-at-its-default-size) | A deck that sets `smaller: true` or a slide with the `.smaller` class |
| [Writing for teaching](chapters/teaching.llms.md) | [Build the lecture from exercises and solutions](chapters/teaching.llms.md#build-the-lecture-from-exercises-and-solutions) | A lecture page with no exercise |
| [Writing for teaching](chapters/teaching.llms.md) | [Order each page from its problem to its answer](chapters/teaching.llms.md#order-each-page-from-its-problem-to-its-answer) | A page or section that opens with no exercise |
| [Writing for teaching](chapters/teaching.llms.md) | [Match datasets and assignments to the reference texts](chapters/teaching.llms.md#match-datasets-and-assignments-to-the-reference-texts) | A dataset that is not on the list of the reference texts’ datasets |
| [Writing for teaching](chapters/teaching.llms.md) | [Introduce a specific case as a specific case](chapters/teaching.llms.md#introduce-a-specific-case-as-a-specific-case) | A case that opens with “a” and a bare verb, for a reader to judge |
| [Writing for teaching](chapters/teaching.llms.md) | [Describe each dataset once](chapters/teaching.llms.md#describe-each-dataset-once) | Two dataset callouts with the same title |
| [Writing theorems and proofs](chapters/theorems.llms.md) | [Make a theorem’s statement stand alone](chapters/theorems.llms.md#make-the-statement-stand-alone) | A symbol in a theorem that the theorem does not introduce |
| [Writing theorems and proofs](chapters/theorems.llms.md) | [Use no symbol that the statement does not need](chapters/theorems.llms.md#use-no-symbol-that-the-statement-does-not-need) | A symbol that appears only once in a theorem, for a reader to judge |
| [Word choice](chapters/word-choice.llms.md) | [Minimize unnecessary jargon](chapters/word-choice.llms.md#minimize-unnecessary-jargon) | A listed jargon word |
| [Word choice](chapters/word-choice.llms.md) | [Write about people in a formal register](chapters/word-choice.llms.md#write-about-people-in-a-formal-register) | A listed phrase, such as “whatever your background” |
| [Word choice](chapters/word-choice.llms.md) | [Use “fewer” for a count and “less” for an amount](chapters/word-choice.llms.md#fewer-and-less) | “less” right before a plural noun, for a reader to judge |
| [Word choice](chapters/word-choice.llms.md) | [Name a group instead of saying what it is not](chapters/word-choice.llms.md#name-a-group) | “that are not” or “that is not” at the end of a title or clause |
| [Word choice](chapters/word-choice.llms.md) | [Name the referent when a closer noun could take the pronoun](chapters/word-choice.llms.md#name-the-referent-when-a-closer-noun-could-take-the-pronoun) | “it” or “this” after two nouns, for a reader to judge |
| [Word choice](chapters/word-choice.llms.md) | [Put each value beside its name instead of writing “respectively”](chapters/word-choice.llms.md#avoid-respectively) | “respectively” |
| [Word choice](chapters/word-choice.llms.md) | [Keep “this” and “also” out of consecutive sentences](chapters/word-choice.llms.md#keep-this-and-also-out-of-consecutive-sentences) | “this” or “also” in two sentences in a row |
| [Choosing writing tools](chapters/writing-tools.llms.md) | [Keep references in a reference manager](chapters/writing-tools.llms.md#keep-references-in-a-manager) | A bibliography entry with a missing field |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | [Say which variables “multivariate” counts](chapters/statistical-terms.llms.md#say-which-variables-multivariate-counts) | “multivariate”, “multivariable”, or “bivariate” before “regression”, “model”, or “analysis” |

Table 2: Rules with no check, and what a script could flag.

# 3 Read for these rules

Only a reader can judge whether a passage follows these rules.

| Chapter | Rule |
|:---|:---|
| [Describing an algorithm](chapters/algorithms.llms.md) | [Say what the algorithm computes before you say how](chapters/algorithms.llms.md#what-before-how) |
| [Describing an algorithm](chapters/algorithms.llms.md) | [Choose the form that the steps need](chapters/algorithms.llms.md#choose-the-form) |
| [Describing an algorithm](chapters/algorithms.llms.md) | [Work a small case by hand](chapters/algorithms.llms.md#work-a-small-case) |
| [Describing an algorithm](chapters/algorithms.llms.md) | [Say when the algorithm works, and how long it takes](chapters/algorithms.llms.md#known-properties) |
| [Describing an algorithm](chapters/algorithms.llms.md) | [Match the description to the code that you ran](chapters/algorithms.llms.md#match-the-code) |
| [Answering reviewers](chapters/answering-reviewers.llms.md) | [Decide what to change](chapters/answering-reviewers.llms.md#decide-what-to-change) |
| [Correcting a published paper](chapters/published-corrections.llms.md) | [Tell the editor as soon as you confirm the error](chapters/published-corrections.llms.md#tell-the-editor) |
| [Correcting a published paper](chapters/published-corrections.llms.md) | [Find everything that the error changes](chapters/published-corrections.llms.md#find-what-the-error-changes) |
| [Correcting a published paper](chapters/published-corrections.llms.md) | [Correct every copy that you control](chapters/published-corrections.llms.md#correct-every-copy) |
| [Writing a peer review](chapters/peer-reviews.llms.md) | [Accept only a review that you can do well](chapters/peer-reviews.llms.md#accept-only-if-able) |
| [Writing a peer review](chapters/peer-reviews.llms.md) | [Read the whole manuscript before you comment](chapters/peer-reviews.llms.md#read-the-whole-manuscript) |
| [Writing a peer review](chapters/peer-reviews.llms.md) | [Ask only for work that the manuscript’s claims need](chapters/peer-reviews.llms.md#needed-work-only) |
| [Writing a peer review](chapters/peer-reviews.llms.md) | [Tell the editor the same judgment that you tell the authors](chapters/peer-reviews.llms.md#same-judgment-to-the-editor) |
| [Designing assessments](chapters/assessment.llms.md) | [Draft the final questions before the lesson](chapters/assessment.llms.md#draft-the-final-questions-before-the-lesson) |
| [Designing assessments](chapters/assessment.llms.md) | [Work the exam as a student](chapters/assessment.llms.md#work-the-exam-as-a-student) |
| [Designing assessments](chapters/assessment.llms.md) | [Learn from the wrong answers](chapters/assessment.llms.md#learn-from-the-wrong-answers) |
| [Avoiding clichés](chapters/avoid-cliches.llms.md) | [Picture both images when two metaphors describe the same subject](chapters/avoid-cliches.llms.md#mixed-metaphors) |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [What makes a citation relevant](chapters/citations-evidence.llms.md#what-makes-a-citation-relevant) |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Match the source to the claim](chapters/citations-evidence.llms.md#match-the-source-to-the-claim) |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Read the results before you cite a finding](chapters/citations-evidence.llms.md#read-the-results) |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Keep the unit that the source counted](chapters/citations-evidence.llms.md#keep-the-sources-unit) |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [What makes a source trustworthy](chapters/citations-evidence.llms.md#what-makes-a-source-trustworthy) |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [List related courses at your institution](chapters/citations-evidence.llms.md#list-related-courses-at-your-institution) |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Order each list of resources from introductory to advanced](chapters/citations-evidence.llms.md#order-reference-lists-by-difficulty) |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Show each side when sources disagree](chapters/citations-evidence.llms.md#weigh-conflicting-sources) |
| [Citations and evidence](chapters/citations-evidence.llms.md) | [Best practices](chapters/citations-evidence.llms.md#best-practices) |
| [Conciseness](chapters/conciseness.llms.md) | [Make every word tell](chapters/conciseness.llms.md#make-every-word-tell) |
| [Conciseness](chapters/conciseness.llms.md) | [Do not overexplain](chapters/conciseness.llms.md#do-not-overexplain) |
| [Conciseness](chapters/conciseness.llms.md) | [Start a sentence from what the reader already knows](chapters/conciseness.llms.md#start-a-sentence-from-what-the-reader-already-knows) |
| [Conciseness](chapters/conciseness.llms.md) | [Connect each sentence to the one before it](chapters/conciseness.llms.md#connect-each-sentence-to-the-one-before) |
| [Conciseness](chapters/conciseness.llms.md) | [Express coordinate ideas in parallel form](chapters/conciseness.llms.md#express-coordinate-ideas-in-parallel-form) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Provide explicit definitions](chapters/defining-terms.llms.md#provide-explicit-definitions) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Make a definition as concise as possible](chapters/defining-terms.llms.md#make-a-definition-concise) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Say in prose whether “is” defines or asserts](chapters/defining-terms.llms.md#say-whether-is-defines-or-asserts) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Among equivalent definitions, choose the one that the name means](chapters/defining-terms.llms.md#choose-the-definition-the-name-means) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Say what a name refers to when the definition does not show it](chapters/defining-terms.llms.md#explain-the-name) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Define a set by one of the two kinds of description](chapters/defining-terms.llms.md#implicit-or-generative-definition) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Define in the most general form the document needs](chapters/defining-terms.llms.md#define-in-the-most-general-form) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [State only the conditions a definition uses](chapters/defining-terms.llms.md#state-only-the-conditions-a-definition-uses) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Write both sides of a definition in the same notation](chapters/defining-terms.llms.md#same-notation-on-both-sides) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Give a definition a symbol when the object recurs in formulas](chapters/defining-terms.llms.md#give-a-recurring-object-a-symbol) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Define a new symbol by its most direct, literal meaning](chapters/defining-terms.llms.md#define-a-symbol-by-its-literal-meaning) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Reuse the notation and the concept names of the result that introduces an object](chapters/defining-terms.llms.md#reuse-the-introducing-notation) |
| [Defining terms clearly](chapters/defining-terms.llms.md) | [Define an activity separately from doing it well](chapters/defining-terms.llms.md#define-an-activity-separately-from-doing-it-well) |
| [Writing derivations](chapters/derivations.llms.md) | [Separating the framing from the conclusions](chapters/derivations.llms.md#separating-the-framing-from-the-conclusions) |
| [Writing derivations](chapters/derivations.llms.md) | [Using a fact the reader has not seen](chapters/derivations.llms.md#using-a-fact-the-reader-has-not-seen) |
| [Writing derivations](chapters/derivations.llms.md) | [Show why you need a result before you derive it](chapters/derivations.llms.md#show-why-you-need-a-result-before-you-derive-it) |
| [Writing exercises](chapters/exercises.llms.md) | [Give each question’s answer its own paragraph](chapters/exercises.llms.md#give-each-questions-answer-its-own-paragraph) |
| [Writing exercises](chapters/exercises.llms.md) | [Fade worked examples into exercises](chapters/exercises.llms.md#fade-worked-examples-into-exercises) |
| [Writing exercises](chapters/exercises.llms.md) | [Revisit earlier units in later exercises](chapters/exercises.llms.md#revisit-earlier-units-in-later-exercises) |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Plot a quantity that depends on another variable against that variable](chapters/figures-and-tables.llms.md#plot-against-the-input) |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Draw only the layers that the message needs](chapters/figures-and-tables.llms.md#sec-needed-layers) |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Show each variable’s role in a figure of a model](chapters/figures-and-tables.llms.md#sec-variable-roles) |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Describe what the reader sees in a caption](chapters/figures-and-tables.llms.md#sec-describe-what-is-visible) |
| [Figures and tables](chapters/figures-and-tables.llms.md) | [Combine several figures with patchwork](chapters/figures-and-tables.llms.md#combine-several-figures-with-patchwork) |
| [Notation for functions and variables](chapters/functions-variables.llms.md) | [Writing a quantity’s argument as what it depends on](chapters/functions-variables.llms.md#writing-a-quantitys-argument-as-what-it-depends-on) |
| [Grammar](chapters/grammar.llms.md) | [Relative pronouns](chapters/grammar.llms.md#relative-pronouns) |
| [Grammar](chapters/grammar.llms.md) | [Attach a relative pronoun to the nearest noun](chapters/grammar.llms.md#attach-a-relative-pronoun-to-the-nearest-noun) |
| [Grammar](chapters/grammar.llms.md) | [Avoid garden-path sentences](chapters/grammar.llms.md#avoid-garden-path-sentences) |
| [Grammar](chapters/grammar.llms.md) | [Avoid scope ambiguity](chapters/grammar.llms.md#avoid-scope-ambiguity) |
| [Grammar](chapters/grammar.llms.md) | [Give every clause its own verb](chapters/grammar.llms.md#give-every-clause-its-own-verb) |
| [Grammar](chapters/grammar.llms.md) | [Appositive fronting](chapters/grammar.llms.md#appositive-fronting) |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [State every step and every point](chapters/inclusive-writing.llms.md#state-every-step-and-every-point) |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Say what numbers and symbols mean](chapters/inclusive-writing.llms.md#say-what-numbers-and-symbols-mean) |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Use examples that every reader knows](chapters/inclusive-writing.llms.md#use-examples-that-every-reader-knows) |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Keep a predictable structure](chapters/inclusive-writing.llms.md#keep-a-predictable-structure) |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Present ideas in more than one form](chapters/inclusive-writing.llms.md#present-ideas-in-more-than-one-form) |
| [Writing for every reader](chapters/inclusive-writing.llms.md) | [Test your writing with a reader](chapters/inclusive-writing.llms.md#test-your-writing-with-a-reader) |
| [Writing a literature review](chapters/literature-reviews.llms.md) | [Choose the kind of review that your question needs](chapters/literature-reviews.llms.md#kind-of-review) |
| [Writing a literature review](chapters/literature-reviews.llms.md) | [Enter every study in one table](chapters/literature-reviews.llms.md#study-table) |
| [Describing study participants](chapters/study-participants.llms.md) | [Say how each person’s category was decided](chapters/study-participants.llms.md#who-assigned) |
| [Describing study participants](chapters/study-participants.llms.md) | [State your choice when guides disagree about a term](chapters/study-participants.llms.md#disputed-terms) |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Put the results in order](chapters/manuscript-submission.llms.md#put-the-results-in-order) |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Order of the Discussion](chapters/manuscript-submission.llms.md#order-of-the-discussion) |
| [Preparing a manuscript for submission](chapters/manuscript-submission.llms.md) | [Submission checklist](chapters/manuscript-submission.llms.md#submission-checklist) |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Test the sentence with the formulas removed](chapters/mathematical-writing.llms.md#test-the-sentence-with-the-formulas-removed) |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Translate by meaning, not symbol by symbol](chapters/mathematical-writing.llms.md#translate-by-meaning-not-symbol-by-symbol) |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [Give every relationship stated in words a formal expression](chapters/mathematical-writing.llms.md#give-every-relationship-stated-in-words-a-formal-expression) |
| [Writing mathematics in sentences](chapters/mathematical-writing.llms.md) | [State an analysis as a formula when you ask for code](chapters/mathematical-writing.llms.md#state-an-analysis-as-a-formula-when-you-ask-for-code) |
| [Naming terms](chapters/naming-terms.llms.md) | [Tell synonyms from hyponyms](chapters/naming-terms.llms.md#tell-synonyms-from-hyponyms) |
| [Naming terms](chapters/naming-terms.llms.md) | [Tell synonyms from equivalent concepts](chapters/naming-terms.llms.md#tell-synonyms-from-equivalent-concepts) |
| [Naming terms](chapters/naming-terms.llms.md) | [Keep an entrenched misnomer, and clarify it once](chapters/naming-terms.llms.md#keep-an-entrenched-misnomer) |
| [Mathematical notation](chapters/notation.llms.md) | [Defining a group variable from several attributes](chapters/notation.llms.md#defining-a-group-variable-from-several-attributes) |
| [Mathematical notation](chapters/notation.llms.md) | [Making expressions concise](chapters/notation.llms.md#making-expressions-concise) |
| [Mathematical notation](chapters/notation.llms.md) | [Color-coding recurring terms](chapters/notation.llms.md#color-coding-recurring-terms) |
| [Mathematical notation](chapters/notation.llms.md) | [Using the notation that best represents the concept](chapters/notation.llms.md#using-the-notation-that-best-represents-the-concept) |
| [Mathematical notation](chapters/notation.llms.md) | [Stating formulas in their general form](chapters/notation.llms.md#stating-formulas-in-their-general-form) |
| [Dividing notes into units](chapters/note-units.llms.md) | [Lead with the simplest correct form of a definition](chapters/note-units.llms.md#lead-with-the-simplest-correct-form-of-a-definition) |
| [Dividing notes into units](chapters/note-units.llms.md) | [Judge whether each block does its job](chapters/note-units.llms.md#judge-whether-each-block-does-its-job) |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [Put each topic where a reader looks for it](chapters/organizing-a-document.llms.md#group-by-topic) |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [State a rule before the case that prompted it](chapters/organizing-a-document.llms.md#rule-before-case) |
| [Organizing a document](chapters/organizing-a-document.llms.md) | [Begin a paragraph with its topic sentence](chapters/organizing-a-document.llms.md#begin-a-paragraph-with-its-topic-sentence) |
| [Paper organization](chapters/paper-organization.llms.md) | [Build the paper around one contribution](chapters/paper-organization.llms.md#one-contribution) |
| [Paper organization](chapters/paper-organization.llms.md) | [Answer first in a data analysis report](chapters/paper-organization.llms.md#analysis-reports) |
| [Paper organization](chapters/paper-organization.llms.md) | [Organizing the Results section](chapters/paper-organization.llms.md#organizing-the-results-section) |
| [Paper organization](chapters/paper-organization.llms.md) | [How to organize by outcome](chapters/paper-organization.llms.md#how-to-organize-by-outcome) |
| [Paper organization](chapters/paper-organization.llms.md) | [What to avoid](chapters/paper-organization.llms.md#what-to-avoid) |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | [Decide whether to copy](chapters/quoting-and-crediting.llms.md#decide-whether-to-copy) |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | [Paraphrase in your own sentence structure](chapters/quoting-and-crediting.llms.md#paraphrase-in-your-own-structure) |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | [Trace every passage to its origin](chapters/quoting-and-crediting.llms.md#trace-every-passage) |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | [Check bulk-drafted text before the rest of a draft](chapters/quoting-and-crediting.llms.md#check-bulk-drafted-text) |
| [Quoting and crediting sources](chapters/quoting-and-crediting.llms.md) | [Say when an AI tool drafted the text](chapters/quoting-and-crediting.llms.md#say-when-ai-drafted) |
| [Linking terms and making assumptions explicit](chapters/referring-to-terms.llms.md) | [Turn a presupposition into an explicit entailment](chapters/referring-to-terms.llms.md#turn-a-presupposition-into-an-explicit-entailment) |
| [Writing a research proposal](chapters/research-proposals.llms.md) | [Answer the call’s questions where a reviewer looks for them](chapters/research-proposals.llms.md#answer-the-call) |
| [Writing a research proposal](chapters/research-proposals.llms.md) | [Write the one-page summary first](chapters/research-proposals.llms.md#summary-page) |
| [Writing a research proposal](chapters/research-proposals.llms.md) | [Let each aim succeed without the others](chapters/research-proposals.llms.md#independent-aims) |
| [Writing a research proposal](chapters/research-proposals.llms.md) | [Say what you would conclude from each possible answer](chapters/research-proposals.llms.md#each-possible-answer) |
| [Writing instructions](chapters/instructions.llms.md) | [List what the reader needs before the first step](chapters/instructions.llms.md#before-the-first-step) |
| [Writing instructions](chapters/instructions.llms.md) | [Watch someone follow the instructions](chapters/instructions.llms.md#watch-a-reader) |
| [Talks and posters](chapters/slides-posters-figures.llms.md) | [Answer the audience’s questions](chapters/slides-posters-figures.llms.md#audience-questions) |
| [Writing for the public](chapters/public-writing.llms.md) | [Keep the headline within what the study shows](chapters/public-writing.llms.md#headline-within-the-study) |
| [Writing for the public](chapters/public-writing.llms.md) | [Say who checked the study, who paid for it, and how it compares with earlier ones](chapters/public-writing.llms.md#where-the-study-stands) |
| [Writing for the public](chapters/public-writing.llms.md) | [Compare every edited version with the paper](chapters/public-writing.llms.md#check-edited-versions) |
| [Writing survey questions](chapters/survey-questions.llms.md) | [Ask only what respondents can answer](chapters/survey-questions.llms.md#answerable-questions) |
| [Writing survey questions](chapters/survey-questions.llms.md) | [Use words that every respondent knows](chapters/survey-questions.llms.md#respondents-words) |
| [Writing survey questions](chapters/survey-questions.llms.md) | [Try the questions on people like your respondents](chapters/survey-questions.llms.md#try-the-questions) |
| [Writing survey questions](chapters/survey-questions.llms.md) | [Keep the wording and the order the same when you compare answers](chapters/survey-questions.llms.md#same-wording-and-order) |
| [Writing survey questions](chapters/survey-questions.llms.md) | [Report the exact questions](chapters/survey-questions.llms.md#report-the-questions) |
| [Writing for code review and software](chapters/software-text.llms.md) | [Decide writing style here, not by imitation](chapters/software-text.llms.md#decide-writing-style-here-not-by-imitation) |
| [Naming statistical quantities](chapters/statistical-terms.llms.md) | [Name a quantity for what it is](chapters/statistical-terms.llms.md#name-a-quantity-for-what-it-is) |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Why claims need support](chapters/supporting-claims.llms.md#why-claims-need-support) |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Theoretical claims](chapters/supporting-claims.llms.md#theoretical-claims) |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Methodological claims](chapters/supporting-claims.llms.md#methodological-claims) |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Common knowledge](chapters/supporting-claims.llms.md#common-knowledge) |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Back each claim with an example or a linked result](chapters/supporting-claims.llms.md#back-claims-with-examples) |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Check each argument for a fallacy](chapters/supporting-claims.llms.md#check-for-fallacies) |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Keep each word in one sense](chapters/supporting-claims.llms.md#avoid-equivocation) |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Support a conclusion with something other than itself](chapters/supporting-claims.llms.md#avoid-begging-the-question) |
| [Supporting claims](chapters/supporting-claims.llms.md) | [Draw only conclusions that follow](chapters/supporting-claims.llms.md#avoid-non-sequiturs) |
| [Laying out teaching materials](chapters/teaching-layout.llms.md) | [Order a note sheet from complex sections to atomic rows](chapters/teaching-layout.llms.md#order-a-note-sheet-from-complex-sections-to-atomic-rows) |
| [Writing for teaching](chapters/teaching.llms.md) | [Start the course with a whole analysis](chapters/teaching.llms.md#start-the-course-with-a-whole-analysis) |
| [Writing for teaching](chapters/teaching.llms.md) | [Choose data that every student can picture](chapters/teaching.llms.md#choose-data-that-every-student-can-picture) |
| [Writing for teaching](chapters/teaching.llms.md) | [Vary the practice on one skill](chapters/teaching.llms.md#vary-the-practice-on-one-skill) |
| [Writing for teaching](chapters/teaching.llms.md) | [Practice a hard step on its own](chapters/teaching.llms.md#practice-the-hard-step) |
| [Writing for teaching](chapters/teaching.llms.md) | [Explain the odd parts of a tool](chapters/teaching.llms.md#explain-the-odd-parts-of-a-tool) |
| [Writing for teaching](chapters/teaching.llms.md) | [Prepare the notes for live coding](chapters/teaching.llms.md#prepare-the-notes-for-live-coding) |
| [Writing for teaching](chapters/teaching.llms.md) | [Limit a project so that one rubric fits](chapters/teaching.llms.md#limit-a-project-so-that-one-rubric-fits) |
| [Writing for teaching](chapters/teaching.llms.md) | [Give each group one private Git repository](chapters/teaching.llms.md#group-repository) |
| [Writing for teaching](chapters/teaching.llms.md) | [Refute common misconceptions](chapters/teaching.llms.md#refute-common-misconceptions) |
| [Writing for teaching](chapters/teaching.llms.md) | [Credit other courses without summarizing them](chapters/teaching.llms.md#credit-other-courses-without-summarizing-them) |
| [Writing theorems and proofs](chapters/theorems.llms.md) | [State every hypothesis that the result needs](chapters/theorems.llms.md#state-every-hypothesis-that-the-result-needs) |
| [Writing theorems and proofs](chapters/theorems.llms.md) | [Repeat the wording of parallel results, then point out the difference](chapters/theorems.llms.md#repeat-the-wording-of-parallel-results-then-point-out-the-difference) |
| [Writing theorems and proofs](chapters/theorems.llms.md) | [Choose the proof that fits the claim](chapters/theorems.llms.md#choose-the-proof-that-fits-the-claim) |
| [Writing theorems and proofs](chapters/theorems.llms.md) | [State a proof’s main idea first](chapters/theorems.llms.md#state-a-proofs-main-idea-first) |
| [Writing theorems and proofs](chapters/theorems.llms.md) | [Frame a result as a case of a standard result, and cite it](chapters/theorems.llms.md#frame-a-result-as-a-case-of-a-standard-result-and-cite-it) |
| [Word choice](chapters/word-choice.llms.md) | [Check a sentence again after you make it more precise](chapters/word-choice.llms.md#recheck-precise-sentences) |
| [Word choice](chapters/word-choice.llms.md) | [Choose each preposition on purpose](chapters/word-choice.llms.md#choose-each-preposition-on-purpose) |
| [Writing to clarify your thinking](chapters/writing-to-think.llms.md) | [Write the question down first](chapters/writing-to-think.llms.md#write-the-question-down-first) |
| [Writing to clarify your thinking](chapters/writing-to-think.llms.md) | [Send a written question](chapters/writing-to-think.llms.md#send-a-written-question) |
| [Writing to clarify your thinking](chapters/writing-to-think.llms.md) | [Write while you read](chapters/writing-to-think.llms.md#write-while-you-read) |
| [Writing to clarify your thinking](chapters/writing-to-think.llms.md) | [Keep writing as the work grows](chapters/writing-to-think.llms.md#keep-writing-as-the-work-grows) |
| [Writing to clarify your thinking](chapters/writing-to-think.llms.md) | [Write the analysis plan before you see the outcomes](chapters/writing-to-think.llms.md#analysis-plan) |
| [Writing to clarify your thinking](chapters/writing-to-think.llms.md) | [Revise in several passes](chapters/writing-to-think.llms.md#revise-in-passes) |
| [Choosing writing tools](chapters/writing-tools.llms.md) | [Start from what the document needs](chapters/writing-tools.llms.md#start-from-what-the-document-needs) |
| [Choosing writing tools](chapters/writing-tools.llms.md) | [Keep one copy that everyone edits](chapters/writing-tools.llms.md#keep-one-copy-that-everyone-edits) |
| [Choosing writing tools](chapters/writing-tools.llms.md) | [Share one copy of the draft](chapters/writing-tools.llms.md#share-one-copy) |
| [Choosing writing tools](chapters/writing-tools.llms.md) | [Test every conversion early](chapters/writing-tools.llms.md#test-every-conversion-early) |

Table 3: Rules that need a reader.

# 4 Write a rule for these checks

These checks run on this guide, but the list of rules names none of them. Either a chapter should state the rule that the check enforces, or the list should name the check beside a rule that a chapter already states.

| Check | What it does on a violation |
|:---|:---|
| [check-chunk-options](https://github.com/Morrison-Lab/gha/tree/main/check-chunk-options) | Fails |
| [check-citation-locators](https://github.com/Morrison-Lab/gha/tree/main/check-citation-locators) | Fails |
| [check-cross-site-links](https://github.com/Morrison-Lab/gha/tree/main/check-cross-site-links) | Warns |
| [check-double-transposes](https://github.com/Morrison-Lab/gha/tree/main/check-double-transposes) | Fails |
| [check-language-suffix-names](https://github.com/Morrison-Lab/gha/tree/main/check-language-suffix-names) | Fails |
| [check-list-markers](https://github.com/Morrison-Lab/gha/tree/main/check-list-markers) | Fails |
| [check-nested-python-calls](https://github.com/Morrison-Lab/gha/tree/main/check-nested-python-calls) | Fails |
| [check-ojs-blocks](https://github.com/Morrison-Lab/gha/tree/main/check-ojs-blocks) | Fails |
| [check-swallowed-citations](https://github.com/Morrison-Lab/gha/tree/main/check-swallowed-citations) | Fails |
| [check-tautological-equations](https://github.com/Morrison-Lab/gha/tree/main/check-tautological-equations) | Fails |
| [check-typos](https://github.com/Morrison-Lab/gha/tree/main/check-typos) | Fails |

Table 4: Checks that no rule in the list names.

Back to top
