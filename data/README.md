# The rule registry

[`rules.csv`](rules.csv) has one row for each writing rule in this guide.
It says where the rule is, where it came from, and what enforces it.

| Column | Meaning |
|---|---|
| `id` | A name for the rule that never changes, even when its heading does |
| `title` | The rule's heading, or the rule in a few words when it has no heading of its own |
| `chapter` | The page in `chapters/` that states the rule |
| `anchor` | The rule's link target on that page |
| `added` | The date when the rule first had its current heading or anchor |
| `source` | The pull request that added the heading or anchor, or a citation key |
| `maxim` | The maxim or maxims, from the Introduction, that the rule serves |
| `fragment` | The files in [ai-config](https://github.com/Morrison-Lab/ai-config) that tell agents about the rule |
| `checks` | The checks in [gha](https://github.com/Morrison-Lab/gha) that catch a violation, or part of one |
| `possible_check` | For a rule with no check: what a script could flag, or `no` when only a reader can judge the rule |

An empty `maxim`, `fragment`, or `checks` value means that nobody has recorded one.
Separate several values with a space.

[`checks.csv`](checks.csv) has one row for each check that `rules.csv` names.
It also lists checks from gha that run here on a page's writing, math, or code and that no rule names, so that the gap shows.
People keep that part of the list by hand, so a new check in gha can be missing from it.
A check of how a pull request moves or removes text, such as `check-removed-content`, has no row.
The columns are:

- `scope` is `diff` when the check can limit itself to the lines that a pull request adds, and `whole tree` when it cannot.
- `result` is `fails` or `warns`.
  It follows the setting in this repository's workflow, or the check's default when this repository sets none.
  `check-avoided-words` is listed as `warns`, but it always fails on three of its rules:
  the vague noun for an unnamed item, vague attribution, and a parenthetical link that repeats the words before it.
  `check-note-sheet-rows` is also listed as `warns`, but it always fails on prose in a note sheet.
  This repository's `annotation-gate` check also fails a pull request on a warning.
- `runs_in_psw` is `no` when only other repositories run the check.

The [Rules and checks](../rule-coverage.qmd) page of the site counts the rules in each group.
It also lists the rules with no check, and the checks that no rule names.

## Keep it current

- **Add a rule:** add its row beside the other rows of its chapter.
  Fill in `checks`, or fill in `possible_check` when no check looks for the rule.
  Then write its entry in [the Summary](../chapters/summary.qmd), and link the rule's section there.
- **Move or rename a rule:** update `title`, `chapter`, and `anchor`, and keep `id`.
  When both the heading and the anchor change, update `added` and `source` too.
- **Turn a rule into text that states no rule:** mark its line as in the next step, and delete its row.
- **Add a section that states no rule:** put `<!-- not-a-rule: the reason -->` on its heading line, before any `{#id}`.
  Pandoc drops an id that a comment follows.
  A heading that only groups other headings needs neither a row nor a comment.
- **Add an anchor that marks no rule:** put the same comment on the anchor's line.
- **Add a check for a rule:** name it in `checks`, empty `possible_check`, and give the check a row in `checks.csv`.

[`tools/check_rules.py`](../tools/check_rules.py) fails a pull request that breaks one of these steps for a rule's place, title, or id,
that names a check with no row in `checks.csv`,
that adds a row with no entry in the Summary,
or that fills in both or neither of `checks` and `possible_check`.
It misses a rule that moves and also gets a new `id`,
because that looks the same as deleting one rule and adding another.
Reviewers check that each moved rule keeps its `id`.
Reviewers check that the `source`, `maxim`, `fragment`, `checks`, and `possible_check` values are true.
They read each `possible_check` value beside its rule:
the script must flag what the rule forbids, and no check in gha may do it already.
Run it before the first push:

```bash
python3 tools/check_rules.py --base origin/main
```

## Data for a table and a figure

[`bcg-trials.csv`](bcg-trials.csv) has one row for each of 13 trials of the BCG vaccine against tuberculosis.
The [Writing a literature review](../chapters/literature-reviews.qmd) chapter builds its table and its figure from this file.
The counts come from the `dat.bcg` data in the R package [`metadat`](https://cran.r-project.org/package=metadat),
which took them from a 1994 meta-analysis (`colditz1994bcg` in [`references.bib`](../references.bib)).
`latitude` is the distance from the equator in degrees.
Each `_total` column counts everyone in the group, with and without tuberculosis.
