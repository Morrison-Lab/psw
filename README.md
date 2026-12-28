# Principles of Scientific Writing

A style guide for writing in science, technology, engineering, and mathematics (STEM),
with a focus on writing about statistical data analysis.

Read it at <https://morrison-lab.github.io/psw/>.
Each chapter is also available as a slide deck, a PDF handout, and a Word document;
the links are on each chapter's page.

## Why use this guide

Some writing makes the reader stop and guess what the author meant.
Most rules in this guide name one cause of that problem,
and give the fix.

The guide is written for students and mentees who are learning to write about their research,
and for AI writing assistants.
Many of its rules are checks that you can apply to a single sentence,
so a person and an AI assistant can apply them the same way.

Most of the guide's examples come from statistics and data analysis,
but most of its rules apply to any writing that explains technical ideas.
Some chapters cover one kind of work:

- research papers, talks, and posters
- mathematical notation, derivations, and proofs
- teaching materials, such as lecture notes and exams

The guide's introduction [lists other style guides](https://morrison-lab.github.io/psw/chapters/intro.html#sec-further-reading).

## Status

The guide is a work in progress.

## Building the site

The site is a [Quarto](https://quarto.org/) website,
built from the [`qwt`](https://github.com/Morrison-Lab/qwt) template.
The shared math macros come from the `latex-macros` submodule
([Morrison-Lab/macros](https://github.com/Morrison-Lab/macros)),
so clone with submodules:

```bash
git clone --recurse-submodules https://github.com/Morrison-Lab/psw.git
```

In a clone made without submodules, fetch them with:

```bash
git submodule update --init
```

Then, from the repository root:

- `quarto preview` serves the site with live reload.
- `quarto render` builds every page and format into `_site/`.
- `quarto render chapters/<name>.qmd --to html` renders one page.

Each build first runs `tools/build_math_macros.py`, which needs Python 3.

## Repository layout

- `index.qmd` and `references.qmd` are the home page and the bibliography.
- `chapters/` holds one `.qmd` file per chapter;
  partials that a chapter includes live under `chapters/<name>/`.
- `_quarto.yml` and `_quarto-website.yml` configure the build and the navigation bar.
- `references.bib` is the bibliography.
- `.github/workflows/` runs the spelling, link, lint, and writing-style checks on every pull request.

## Contributing

Open an issue or a pull request.
[`CONTRIBUTING.md`](CONTRIBUTING.md) says how to suggest a change
and which conventions to follow.
The writing and formatting conventions are listed in [`CLAUDE.md`](CLAUDE.md),
and the pull-request checks enforce some of them.
Two that the checks enforce:

- Start every sentence on its own source line.
- Add a new word in `index.qmd` or another root page to `inst/WORDLIST` for the spell check.
  Add a word to `_typos.toml` only when the typo check misreads it.

## Maintainer

[Douglas Ezra Morrison](https://github.com/d-morrison) maintains the guide.

## Citation

Cite the guide as follows.
Its pages change,
so replace `<date>` with the date on which you read them.

> Douglas Ezra Morrison, *Principles of Scientific Writing*,
> <https://morrison-lab.github.io/psw/>,
> accessed `<date>`.

## License

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/),
as stated in [`DESCRIPTION`](DESCRIPTION).
