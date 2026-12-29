# Writing for code review and software

Code

Published

Last modified: 2026-12-29 08:09:13 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Software projects depend on short documents:

- pull requests
- issues
- reviews and review comments
- commit messages
- READMEs
- code comments
- release notes

Readers of these documents often arrive without context on the change, so the rules in the other chapters apply to them too. This chapter lists the general rules that matter most here and adds a few that belong to software.

# 1 Apply the general rules

- [Write in the active voice](../chapters/conciseness.llms.md#write-in-the-active-voice) and name the actor before the action.
- [Limit complex sentence structures](../chapters/conciseness.llms.md#limit-complex-sentence-structures): write one main idea per sentence and avoid piling several subordinate clauses into one.
- Cut filler and prefer plain words ([Word choice](../chapters/word-choice.llms.md)).
- [Scan for clichés](../chapters/avoid-cliches.llms.md) before you post non-trivial prose. Skip the scan for code, terse status lines, and short replies, which are too short to contain a cluster of tells.
- [Put lists in bullet points](../chapters/conciseness.llms.md#put-lists-in-bullet-points).

# 2 Report changes and findings

## 2.1 Say what changed and why

- Open a pull request description with the behavior a reader would see before and after the change.
- Explain the reason for the change in the commit message, not only the content of the diff.
- State what you checked and what you did not.
- Link the issue, the data, or the document that motivates the change.

> ❌ Update plotting code.
>
> ✅ Label the y-axis in original units, so the figure no longer shows log-odds.

## 2.2 Settle each question you raise

Answer each question that a review, a reply, or a status note raises. When you can check the answer, check it and state it. When you cannot, say what you did not check, why, and who will check it. A sentence that only reports that a question is open leaves the reader to find out who owns it, and nobody may own it.

A review that follows an earlier review settles each earlier finding by name: fixed, with the commit or line that fixed it, or still open, with what remains.

> ❌ Whether the earlier findings are still open is not settled by this review.
>
> ✅ The two earlier findings are fixed: the unlinked [term](../chapters/defining-terms.llms.md#def-term) on line 12 now links its definition, and the passive sentence on line 40 now names its actor.
>
> ✅ I did not re-read the earlier findings, because this review covers only the new commit; the next full review checks them.

“State what you checked and what you did not”, in the [Say what changed and why](#say-what-changed-and-why) section, asks for the second ✅ form only when the first is out of reach. The ❌ sentence also breaks the rules of two sections of Conciseness: the [Write in the active voice](../chapters/conciseness.llms.md#write-in-the-active-voice) section and the rule to [make the actor the subject, not a clause](../chapters/conciseness.llms.md#make-the-actor-the-subject-not-a-clause) in the [Lead with the subject](../chapters/conciseness.llms.md#lead-with-the-subject) section.

# 3 Decide writing style here, not by imitation

The repo maintainers make each writing-style decision explicitly and record it in this book. Take a writing-style choice from this book, not from the prose around your edit. A neighboring page shows what someone wrote once, not what the maintainers decided. When this book does not say how to write something, raise the question as an [issue on psw](https://github.com/Morrison-Lab/psw/issues), with your recommendation, instead of copying a nearby page. Code style follows the same rule in [psc](https://morrison-lab.github.io/psc/).

# 4 Comment code sparingly

- Write a comment that says why the code does what it does, and let the code say what it does.
- Keep each comment as short as it can be while still giving the reason.
- Update or delete a comment when the code changes.

# 5 Check CRAN before you name an R package

Before you propose a name for an R package, check that nobody already uses it. Search these places, and report the result with the name:

- the package page on [CRAN](https://cran.r-project.org/), at `https://cran.r-project.org/web/packages/<name>/index.html`, which returns 404 when the name is free;
- the CRAN archive, at `https://cran.r-project.org/src/contrib/Archive/<name>/`, because a removed package still holds its name;
- [Bioconductor](https://www.bioconductor.org/).

A name that CRAN has used is usually unavailable for a new package and confuses users, so pick a different name.

# 6 Write for the people who use the project

A README and release notes are for people who did not write the project. Many of them never read its code.

## 6.1 Answer a newcomer’s questions in the README

A README is the first file that a visitor to a repository reads. Hosting sites such as [GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) show it on the repository’s main page. Write it for someone who has never heard of the project, and answer that reader’s questions in this order:

1.  **What is it?** Say in one sentence what kind of project it is, such as an R package, a dataset, or the analysis behind a paper, and what it does. Link the website or the paper, if there is one.
2.  **Why would I use it?** Name the problem that it solves, and how it differs from the other ways to solve that problem.
3.  **Is it ready to use?** Say whether the project is being developed, finished, or no longer maintained.
4.  **How do I start?** For software, give the commands that install it, and then the shortest example that shows some output. For a dataset or an analysis, say which file to open or run first. For a book or a website, link the published version.
5.  **Where do I get help?** Link the full documentation, and say where to ask a question or report a problem.
6.  **Who maintains it, and what may I do with it?** Name the maintainers and the license. Say how to cite the project and how to contribute to it.

GitHub’s page says that READMEs typically answer five of these questions, all but the third. Many READMEs leave some of the six answers out. One study read a random sample of 393 English READMEs of software projects on GitHub, leaving out files smaller than 2 KB. In that sample, 97.0% said what the project was and 88.5% said how to use it, but only 25.7% said why someone would use it and 21.4% gave its status ([Prana et al. 2019](#ref-prana2019readme), Table 3).

Three habits keep a README useful:

- **Keep it short.** Move anything that a newcomer does not need, such as a full reference or a design history, to its own document, and link that document.
- **Run the commands before you publish them.** Copy them from the README into a fresh clone of the repository, on a computer or in a container that has never run the project. On your own computer, a package that you installed long ago hides a missing installation step.
- **Update it with the project.** Change the README in the same pull request as the change that makes it wrong, such as a renamed function, a new installation step, or a new maintainer.

Two kinds of repository need more:

- **The analysis behind a paper.** Say where the data are and how a reader gets access to them. Give the order in which to run the scripts, the script that makes each table and figure, and the versions of the software.
- **A dataset.** Say who collected the data, when, where, and how, and how the files were made from the raw data. Describe each file in a sentence. Define each variable, with its units and its codes for missing values. Cornell University’s [guide to READMEs for research data](https://data.research.cornell.edu/data-management/sharing/readme/) has a template.

> **NOTE:**
>
> **Example 1 (Opening this guide’s README)**  
>
> > ❌ This repository holds the Quarto source of psw. Run `quarto render` to build it.
> >
> > ✅ A style guide for writing in science, technology, engineering, and mathematics (STEM), with a focus on writing about statistical data analysis.
> >
> > Read it at <https://morrison-lab.github.io/psw/>.
>
> The ❌ version does not say what psw is, and its command helps only someone who wants to change the guide. The ✅ version is how [this guide’s README](https://github.com/Morrison-Lab/psw/blob/main/README.md) opens. It says what the project is, and then sends the reader to the website, because most people come to read the guide, not to build it. The commands that build the site come later in the file.

## 6.2 Write release notes for the user

- Describe each change by its effect on the user, not by the file that changed.
- Put breaking changes first, because the user must act on them.

# 7 Nest document source files by heading level

Split a long Quarto document into files that follow its headings:

- The page file holds the YAML header, the macros include, every first-level heading, and an include of the body of each first-level section.
- A section body holds that section’s second-level headings, and an include of the body of each subsection.
- Continue the same way at each deeper level.
- A file holds the headings nested below its own section’s heading, never that heading itself, so no file only adds one heading to one include.

Readers and reviewers then find the outline in one place, and an author edits each file as a unit. Apply the structure to a page when you edit it, and leave pages you are not editing as they are.

Back to top

## References

Prana, Gede Artha Azriadi, Christoph Treude, Ferdian Thung, Thushari Atapattu, and David Lo. 2019. “Categorizing the Content of GitHub README Files.” *Empirical Software Engineering* 24 (3): 1296–327. <https://doi.org/10.1007/s10664-018-9660-3>.
