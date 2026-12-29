# Claude Code Instructions

Project guidance for Claude Code (CLI, IDE, and the GitHub Action). The same
conventions apply to GitHub Copilot.

## Project context

`psw` ("Principles of Scientific Writing") is a [Quarto](https://quarto.org/)
website — a style guide for writing in STEM, with a focus on writing about
statistical data analysis. It is built from the
[`qwt`](https://github.com/Morrison-Lab/qwt) Quarto website template, so it shares
that template's structure (profiles, theorem-callout extensions, multi-format
output, CI workflows).

## Repository layout

- `index.qmd`, `references.qmd` — top-level pages (home + bibliography)
- `rule-coverage.qmd`: a page built from `data/rules.csv` and `data/checks.csv`, which lists the rules that have no check
- `chapters/` — the content pages (one `.qmd` per chapter); include partials
  live under `chapters/<name>/`
- `appendix-document-metadata.qmd` — DOCX-only git-commit footer (an include)
- `_quarto.yml`, `_quarto-website.yml` — Quarto base + website-profile config
- `_extensions/` — vendored Quarto extensions (callouty-theorem, custom-callout,
  div-anchors, equation-anchors, slidebreak)
- `_extensions/Morrison-Lab/qwx/cross-page-refs.lua` --- filter from [`Morrison-Lab/qwx`](https://github.com/Morrison-Lab/qwx) that gives each link to another page its published address, in PDF and Word handouts.
  Do not edit it here: the weekly site-scaffolding sync copies it.
- `docx-math-macros.lua` — expands the shared math macros in Word output,
  which has no MathJax or LaTeX preamble to define them
- `docx-panel-widths.lua`: shrinks side-by-side panels in Word output,
  where the cell margins would cut off their right edge
- `pdf-code-breaks.lua` — lets long inline code break across lines in the PDF handouts
- `_extensions/Morrison-Lab/qwx/handout-numbers.lua`: filter from [`Morrison-Lab/qwx`](https://github.com/Morrison-Lab/qwx)
  that numbers examples, definitions, and the like through a whole PDF handout, as the web page does.
  Do not edit it here: the weekly site-scaffolding sync copies it
- `references.bib` — BibTeX bibliography
- `data/rules.csv`: the rule registry, one row per writing rule, with the checks that enforce it
- `offwhite.scss` and `theme-picker.html` — the website's theme dropdown (Light, Off-white, Parchment, and Dark), saved under `lds-theme` with `mln-theme` read as a legacy fallback;
  the slides and the other sites on this origin share the choice
- `styles.css`, `styles-reveal.scss`, `qwt-reveal-toggle.html` — styling, including the slides' matching dropdown
- `.github/workflows/`, `.github/scripts/` — CI workflows and helper scripts
- `_site/`, `_freeze/`, `.quarto/` — build artifacts (do not edit by hand)

## Output formats

Each page declares `format:` front matter for HTML (the website), RevealJS
slides (`<stem>-slides.html`), a PDF handout (`<stem>-handout.pdf`), and DOCX
(`<stem>.docx`). Keep the `output-file` stems consistent with the page filename
when adding a page.

## Theorem environments

Definitions, examples, theorems, etc. use Quarto cross-reference divs
(`#def-`, `#exm-`, `#thm-`, `#lem-`, `#cor-`, `#prp-`, …). The
`callouty-theorem` + `custom-callout` extensions render them as colored
callouts (config + color palette live in `_quarto-website.yml`).

## Style conventions

- **Lists of 3+ items**: use bullet lists, not comma-separated prose; leave a
  blank line before a markdown bullet list. A run of parallel sentences, such
  as one sentence per linked video or reading, is a bullet list even with two.
  So is a case analysis: one bullet per case, each starting with a bold case label.
- **Prereq definitions**: when a prereq site (mds, pds, sds) already defines a
  term, hyperlink to that definition when the term comes up in lds or another
  course repo, rather than re-defining it. Define locally only if no prereq
  site does.
- **Semantic line breaks**: start every sentence on its own source line in `.md` and `.qmd` files,
  and break a long sentence at a clause boundary,
  so a diff shows what changed.
  The rule holds in every notes repo (Ezra, 2026-10-16).
- **Read the prose pages before editing prose**:
  in the same push, check a prose change against these chapters
  and against the files they include, which hold some of their rules:

  - `chapters/conciseness.qmd`
  - `chapters/grammar/relative-pronouns.qmd`
  - `chapters/defining-terms.qmd`
  - `chapters/statistical-terms.qmd`
  - `chapters/referring-to-terms.qmd`
  - `chapters/naming-terms.qmd`

  A paragraph edit on psc#39 (2026-10-15) missed filler, a dropped "that" and a duplicate link plus citation.
  Check the whole section, not only the flagged line.
  When the edit contains math, also check these chapters and the files they include:

  - `chapters/notation.qmd`
  - `chapters/functions-variables.qmd`
  - `chapters/derivations.qmd`
  - `chapters/theorems.qmd`
  - `chapters/mathematical-writing.qmd`

  On lds#1416 (2026-10-26) four pushes each fixed one reviewer nit,
  and checking the files in `chapters/notation/` then caught two more violations in the same four lines.
  In PR replies, say what changed in this push, never what you will do next time.
- **Semantic macros in every page's math**: write each symbol through the shared macro that names its concept
  (`\mX`, `\vx`, `\truemean`, `\epredfnf{x}`, `\dif{f(u)}{w}`, ...), in the prose and in the ✅ examples of the notation rules too.
  Raw LaTeX is allowed only inside a ❌ counter-example or a passage that discusses the notation itself (see `chapters/notation/shared-macros.qmd`).
  Before pushing a notation page, grep its `$...$` for bare `X`, `\tilde`, `\mathbf`, `\hat` and `\frac{d`,
  and look each symbol up in `latex-macros/macros.qmd` (psw#318 shipped raw symbols, caught in review, 2026-10-26).
- **Quarto chunks**: prefer `#|` YAML-style chunk options, not inline
  `r, opt = val` arguments.
- **R style**: respect `.lintr.R`; run `lintr::lint_dir()` before declaring R
  changes done.
- **No nested calls in R**: `lint-changed-lines.yaml` lints the R code and R chunks that a PR adds or edits,
  with `lms::default_linters(nested_calls = TRUE)`.
  Its `nested_calls = TRUE` setting enforces the lab's [no-nested-calls rule](https://github.com/Morrison-Lab/ai-config/blob/main/shared/coding/avoid-nesting.md).
  The linters also flag base R functions that have tidyverse replacements.
  Run the same linters on a file before pushing with `lintr::lint("file.qmd", linters = lms::default_linters(nested_calls = TRUE))`.

## Working in this repo

- **Local preview**: `quarto preview` (live reload). Full build:
  `quarto render`. To verify a single page, render just it
  (`quarto render <file>.qmd --to html`).
- **New sections**: put the body of a new section in its own include file,
  `chapters/<chapter>/<slug>.qmd`,
  with the heading and the include left in the chapter,
  even in a chapter that has no includes yet
  (`.github/copilot-instructions.md`, "When to Create a New Include File").
  gha's `check-heading-siblings` fails a touched page with more than 7 sibling headings
  or with a lone child heading,
  and most chapters already have more than 7 level-1 headings,
  so add the section as `##` under an existing parent.
  If that parent has no child heading yet,
  give its existing body a `##` heading too
  (psw#726, psw#727, and psw#729 each cost a push, 2026-12-01).
  Run the siblings check before the first push:
  `CHS_BASE_REF=origin/main CHS_PATHS_IGNORE='_extensions/**,**/outtakes/**,latex-macros/**' python3 ../gha/check-heading-siblings/check-heading-siblings.py`.
- **New chapters**: add the page under `chapters/`, link it under its group in the sidebar in
  `_quarto-website.yml`, and add it to the same group in the "How the book is organized" list in
  `chapters/intro.qmd`.
  Include the AI-authorship notice that names the tool that drafted the chapter:
  `_claude-disclaimer.qmd` for Claude, `_copilot-disclaimer.qmd` for GitHub Copilot (psw#902).
  Reviewers check that the notice is true.
- **Renamed chapters**: list the old address under `aliases:` inside `format: html:`, not at the top level of the front matter.
  A top-level alias also applies to the slides,
  so the old address can open the slide deck, which has no menu bar or sidebar.
  `chapters/avoid-cliches.qmd` shows the layout.
- **Spell check**: two checks read psw's prose, each on its own files. <!-- removed-content-ok: the old spell-check bullet is reworded into the two sub-bullets below, with the WORDLIST steps kept under Root pages -->
  Fix the cause or extend the check's word list rather than disabling either check.
  Update any count in the prose that names the size of a list you extended, such as "four groups" for a four-item list.
  - **Root pages**: Spellcheck (`.github/workflows/check-spelling.yaml`) runs `spelling::spell_check_package()`,
    which reads `DESCRIPTION` and the Markdown and Quarto files at the repository root, such as `index.qmd`, and never `chapters/`
    (measured with a planted misspelling in each, psw#856).
    It does not know acronyms or tool names.
    Grep the diff of a change to those files for new capitalized acronyms and tool names before its first push.
    Add each one to `inst/WORDLIST` in case-insensitive order
    (psw#209 and psw#210 each cost a review round, 2026-10-16).
  - **Chapters and every other page**: `check-typos.yml` runs crate-ci/typos on the `.qmd` and `.md` lines a PR adds.
    It flags only known misspellings, so a new acronym or tool name in a chapter needs no entry in either list.
    Only when it misreads a word psw uses on purpose, such as the `thm` cross-reference prefix,
    add that word to `_typos.toml` with a comment saying why.
    Run it before the first push from a gha checkout beside this one:
    `TYPOS_BIN_DIR=<dir holding the typos binary> TYPOS_GLOBS='*.qmd *.md' TYPOS_BASE_REF=origin/main TYPOS_FAIL=true python3 ../gha/check-typos/check-typos.py`.
- **Title references**: gha's `check-title-references` fails link text that is a heading's title with nothing beside it.
  Name the content type and link only the title, as in `the [Label every inline symbol](functions-variables.qmd#label-every-inline-symbol) section` (psw#660).
  A bare section title as link text cost psw#749 a push (2026-12-03).
- **Link check**: tuned in `lychee.toml`; fix broken links rather than adding
  exceptions.
  A link into a private repository, such as an `lds` or `mlg` pull request, returns a 404 to the link checker,
  which fails the check.
  Name such a source in plain text (`lds#3532`), not as a link
  (psw#735 cost a push, 2026-12-02).
- **Serial comma**: gha's `check-serial-comma` fails a changed line that lists three or more items
  without a comma before the final "and" or "or".
  Write "samples, splits, and results", not "samples, splits and results". <!-- check-serial-comma: allow -->
  Some older text in the chapters omits the comma,
  so do not copy their lists.
  Check each list you add before the first push (psw#647 cost a push, 2026-11-15).
- **Warnings fail the PR**: the `annotation-gate` check fails a PR on any warning annotation,
  so a warn-only check such as gha's `check-avoided-words` blocks a merge too.
  Before the first push of a prose change, run it from a gha checkout beside this one:
  `CAW_BASE_REF=origin/main CAW_GLOBS='*.qmd *.md' python3 ../gha/check-avoided-words/check-avoided-words.py`
  (psw#709 cost two pushes on one filler word, 2026-11-24).
  Quoting a flagged word, even in a note about the check, trips it too.
- **Prose slips that cost first pushes**: four gha checks fail a PR on a line it adds.
  Every push reruns the review.
  So check the added lines for each before the first push
  (psw#628 took three pushes to fix a vague noun, a missing serial comma, and a packed line).
  - **One sentence per line**: `check-new-line-breaks` fails a line that holds two sentences,
    and a line of 80 or more visible characters with a semicolon inside it.
    The reviewer also flags a line that holds a main clause and a "when" or "because" clause,
    so break before the subordinate clause.
    Run `NLB_BASE_REF=origin/main NLB_GLOBS='*.md *.qmd' python3 ../gha/check-new-line-breaks/check-new-line-breaks.py` on a committed tree.
  - **Avoided words**: three rules of `check-avoided-words` always fail the PR, and its other rules only warn.
    The three are the vague noun for an unnamed item (the singular and the plural),
    vague attribution, which cites an unnamed group of experts or unnamed studies,
    and a parenthetical reference to a definition or a "see" link that repeats the words before it.
    Name the item, as in "State three conditions".
    Name the source.
    Put the link on the term.
    The warnings fail the PR too, as the previous bullet says.
  - **No credit to the lab's own sites**: `check-self-credits` fails credit phrases such as "adapted from", "source", or "courtesy of"
    in the same sentence as a lab site or a lab repository name (the list is `.github/own-works.yml`).
    A link to a lab page is fine as further reading,
    so write "see the chapter on ethics in lds", with a link on the chapter title, not "adapted from lds".
    Run `RC_BASE_REF=origin/main python3 ../gha/check-self-credits/check-self-credits.py` before the first push.
  - **Serial comma**: the rule and its local command are in the "Serial comma" bullet.
    A quotation that must keep its own list style takes `<!-- check-serial-comma: allow: <reason> -->`.
- **Equation labels**: gha's `check-equation-labels` fails a `$$ ... $$` display a PR adds with no `{#eq-...}` after its closing `$$`,
  a display inside a blockquoted ❌ or ✅ example included (psw#736 cost a push, 2026-12-02).
  Run `CEL_BASE_REF=origin/main python3 ../gha/check-equation-labels/check-equation-labels.py` before the first push of math.
- **PDF glyphs**: the PDF build fails on any character its fonts cannot print,
  instead of leaving a blank (psw#387).
  Write a Greek letter or other symbol as math through a shared macro,
  or map the character in the `newunicodechar` block in `_quarto.yml`.
- **Term links**: link a defined term once per div and once per passage,
  where a passage is the prose between one heading and the next
  (see "Define and link every technical term" in `chapters/referring-to-terms.qmd`).
  gha's `check-term-links` treats every blank-line paragraph as a passage,
  so on a changed line it can ask for a link the rule does not need;
  answer that with `<!-- check-term-links: allow: <reason> -->` on the line, not a second link
  (psw#391, psw#392).
  The check rejects a pragma with no reason (psw#586).
  Link a plural through its singular stem, as in `[term](...)s`:
  the checker learns a plural link text as a separate term.
- **Heading siblings**: gha's `check-heading-siblings` fails a PR that adds a heading to a page
  with more than seven sibling headings at that level, or that leaves a heading as a lone child.
  Most chapters are already over the limit at level 1, so a new rule there cannot get a level-1 heading of its own.
  Fold it into the closest existing section with an explicit anchor (`[]{#rule-id}`),
  or group it with a related section under a new parent that keeps the count at seven or fewer
  (psw#734 did both, 2026-12-02).
  Run `CHS_BASE_REF=origin/main CHS_GLOBS='*.qmd' python3 ../gha/check-heading-siblings/check-heading-siblings.py` before the first push.
- **Summary checklist**: a PR that changes a chapter must also change `chapters/summary.qmd`.
  For each rule it adds or edits, it writes or updates that rule's one-line entry there, with a link to its section.
  Writing and review agents learn psw's rules from that page (Morrison-Lab/ai-config#6465),
  so a rule missing from it reaches neither.
  `check-summary-updated.yml` enforces it;
  a chapter edit that changes no rule (a typo, a link, an example) takes the `no-rule-change` label,
  and adding the label re-runs the check.
- **Rule registry**: a PR that adds, moves, or renames a rule also updates that rule's row in `data/rules.csv`.
  `data/README.md` describes the columns.
  `check-rules.yml` fails a new section or `[]{#rule-id}` anchor that has no row,
  a deleted row whose rule remains, a new row whose rule the Summary does not link,
  and a row whose heading is gone.
  Run `python3 tools/check_rules.py --base origin/main` before the first push.
- **Re-running the Claude review**: a `/review` comment does not start one here.
  Run the `claude-code-review.yml` workflow with the PR number
  (`workflow_dispatch` input `pr_number`); a push also starts one.

## Reading an issue that states a writing principle

An issue that says how a document should be written can ask for two changes:
a rule in the guide for every writer,
and a fix to the passages in psw that break the rule.
Make both, unless Ezra says that they want only one.
psw#238 asked for "natural order and grouping".
Agents regrouped psw's chapters and added no rule on grouping.
Ezra corrected that on 2026-12-28:
the issue "should also be encoded in psw as guidance for other repos".
Six more issues had the same gap (psw#1078).

- **Which issues this covers**:
  the advice in the issue would help someone who is writing another document.
  A typo, a broken link, a failed build, a wrong fact, or a feature of this site alone is only a fix.
- **Whose principle it is**:
  when the principle is in Ezra's own words, start.
  Otherwise ask Ezra once, with a recommendation,
  and change neither the guide nor its pages until they answer.
  Agents post under Ezra's account,
  so an issue or a comment that says an agent wrote it is not Ezra's own words,
  except where it quotes them.
- **The rule**:
  read the linked section of each related entry in `chapters/summary.qmd`,
  and check whether an open pull request already adds the rule.
  If the guide or that pull request already states the whole principle, link it on the issue.
  If neither does, add or widen a rule.
- **The fix**:
  change only the passages that the issue points to.
  When it points to none, asks about all of psw, or leaves out other passages that break the rule,
  file an issue that lists the work.
  That work starts only when Ezra writes "sweep",
  as ai-config's
  [rule on sweeps](https://github.com/Morrison-Lab/ai-config/blob/main/shared/workflow/no-sweeps-by-default.md)
  says.
- **On the issue**:
  before you start, comment with what you will change for the rule and for the fix.
  Give each its own pull request,
  and write "Closes #N" only in the last one.
- **Leaving out the rule or the fix**:
  only Ezra's own words can do that, such as "psw only" or "rule only".
  An agent that thinks one of them does not apply asks Ezra and leaves the issue open.

## Pull request expectations

- Keep PRs scoped — bug fixes shouldn't smuggle in refactors.
- Explain the *why* in commit messages and PR descriptions.
- Don't bypass CI failures (spell check, link check, lint) — fix the cause.
- Don't commit `_site/` or `_freeze/` changes unless that is the intent.

## Merging many pull requests at once

These rules come from the night of 2026-12-24,
when one session drove about 27 pull requests to merge together (psw#999).
They cover only the order and the checks.
Who may merge is set by ai-config's
[merge policy](https://github.com/Morrison-Lab/ai-config/blob/main/shared/workflow/strict-merge-policy.md),
and its [batch-merge guide](https://github.com/Morrison-Lab/ai-config/blob/main/shared/workflow/batch-merge-and-resolve.md)
covers the rest of the procedure.

- **Push in small groups**:
  every new preview and every merge starts a GitHub Pages build, which usually takes two to three minutes.
  A new build cancels the one before it.
  ai-config's `scripts/check-pr-fully-clean.py` fails every pull request in this repository
  until its latest commit has a published preview, even one that changes no page,
  so a steady stream of pushes holds up every pull request that waits for one.
  That night, no build finished between 22:51 and 23:43 PST.
  Push two or three branches,
  then wait until ai-config's `scripts/check-preview-deployed.py <N> -R Morrison-Lab/psw` passes for each one
  before you push the next group.
- **Give each branch its own place in shared files**:
  two branches that add text at the same spot conflict.
  Put a new entry in `references.bib` beside a related entry, never at the end of the file.
  Put a new entry in `chapters/summary.qmd` beside the entry for the closest rule, not at the end of its list.
- **Do not trust a local conflict test on a branch with two merge bases**:
  a branch that merged a neighboring branch can have two merge bases with `main`.
  `git merge-tree --write-tree` combines the two bases and can report no conflict where GitHub reports one.
  It did so for `chapters/summary.qmd` on psw#966, psw#983, psw#987, and psw#989.
  Fetch `main` and the branch, then run `git merge-base --all origin/main origin/<branch>`.
  If it prints more than one commit, only GitHub's answer counts.
  Read `mergeable_state` with `gh api repos/Morrison-Lab/psw/pulls/<N>` for every branch, whatever the local test says:
  `dirty` means a conflict, and `unknown` means that you must ask again.
  Neither test compares two open branches with each other, so also run the pairwise test in the batch-merge guide.
  Two open branches can also have two merge bases with each other, which can mislead that test too.
  So after each merge, read `mergeable_state` again for the pull requests that remain.
- **Merge pull requests that change `.github/workflows/` last**:
  after such a merge, the other open pull requests may have to merge `main` and run their checks again.
  An exception to this order is a workflow change that other pull requests need, such as a package that their figures load (psw#958).
  Then merge the pull requests that do not need the change first, the workflow change next, and the ones that need it last.
  After the workflow change, merge `main` only into the next pull request in the order, not into all of them at once.
- **Read the batch merged together before you merge any of it**:
  a review of one pull request cannot see that its section contradicts or repeats a section in another one.
  The reviews missed about 20 such clashes in that batch.
  Merge all the branches into a scratch worktree, and never push that merge.
  Read each changed page there, and fix each clash in the pull request that owns the text.

## Things to avoid

- Adding new dependencies (R packages, Quarto extensions) without a clear reason.
- Reformatting unrelated files.
- Inventing URLs or citations — only use sources present in `references.bib` or
  explicitly provided.

<!-- ai-config:begin (managed by Morrison-Lab/ai-config scripts/wire-repo-config.py) -->
## Cross-project agent rules (ai-config)

This repository follows the maintainer's cross-project agent rules in
[Morrison-Lab/ai-config](https://github.com/Morrison-Lab/ai-config).
If your harness has not already loaded them (Claude Code loads them through
the ai-config plugin), read
[AGENTS.md](https://github.com/Morrison-Lab/ai-config/blob/main/AGENTS.md)
before starting work, and follow it alongside this file.
This file's own instructions add to those rules, and win only where they are
more specific.
<!-- ai-config:end -->
