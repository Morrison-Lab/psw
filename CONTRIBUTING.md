# Contributing

Corrections and new rules are welcome, from a one-word fix to a new chapter.

## Report a problem

Open an [issue](https://github.com/Morrison-Lab/psw/issues) when a rule is unclear, wrong, or missing.
Name the page,
quote the sentence,
and say what you expected.

## Suggest a change

1. Fork the repository,
   and clone your fork with its submodule:
   `git clone --recurse-submodules https://github.com/<your-username>/psw.git`.
   The [README](README.md#building-the-site) says what the submodule holds and how to build the site.
2. Edit the page in `chapters/`.
   A section's text is often in its own file under `chapters/<chapter>/`.
3. Render the page with `quarto render chapters/<name>.qmd --to html`,
   and read the result.
   You need Quarto and Python 3,
   and R for a page that runs R code.
   In R, install the packages that the pages use:
   `install.packages(c("ggplot2", "knitr", "MASS", "rmarkdown", "tibble"))`.
4. Open a pull request that makes one kind of change,
   and say why the change helps a reader.

For a new chapter, open an issue first.
A chapter also needs an entry in the sidebar in `_quarto-website.yml`
and in the list in `chapters/intro.qmd`.

## Write in the style of the guide

The guide follows its own rules.
Read six chapters before you edit prose:

- [Conciseness](https://morrison-lab.github.io/psw/chapters/conciseness.html)
- [Grammar](https://morrison-lab.github.io/psw/chapters/grammar.html)
- [Defining terms](https://morrison-lab.github.io/psw/chapters/defining-terms.html)
- [Statistical terms](https://morrison-lab.github.io/psw/chapters/statistical-terms.html)
- [Linking terms](https://morrison-lab.github.io/psw/chapters/referring-to-terms.html)
- [Naming terms](https://morrison-lab.github.io/psw/chapters/naming-terms.html)

A page with math also follows these chapters:

- [Mathematical notation](https://morrison-lab.github.io/psw/chapters/notation.html)
- [Notation for functions and variables](https://morrison-lab.github.io/psw/chapters/functions-variables.html)
- [Writing derivations](https://morrison-lab.github.io/psw/chapters/derivations.html)
- [Writing theorems and proofs](https://morrison-lab.github.io/psw/chapters/theorems.html)
- [Writing mathematics in sentences](https://morrison-lab.github.io/psw/chapters/mathematical-writing.html)

The [summary chapter](https://morrison-lab.github.io/psw/chapters/summary.html) lists every rule of the book in one place.

Follow four habits as you edit:

- Start each sentence on its own line in the source.
- Show a rule with a ❌ example and a ✅ example.
- Cite a source from `references.bib`, and add an entry there for a new source.
- When you add or change a rule, add or change its entry in `chapters/summary.qmd`.
  If you edit a chapter without changing a rule, as in a typo fix, say so in the pull request.
  The "Check summary updated" check fails until a maintainer adds the `no-rule-change` label.

## Pull request checks

Each pull request runs checks on spelling, links, and style.
A failed check says what is wrong,
and most style checks name the file and the line.
If a check seems wrong, say so in the pull request instead of rewording around it.

[`CLAUDE.md`](CLAUDE.md) holds the same conventions in more detail.
It is written for AI assistants, and you do not need to read it to contribute.
