#!/usr/bin/env python3
# check-one-function-per-file: allow-multiple
"""Print one table of `rule-coverage.qmd`, built from the rule registry.

The page runs this script once for each table.
`data/README.md` describes the two data files.

Usage: `python3 tools/rule_tables.py {counts,ideas,reader,unruled}`.
"""

import collections
import csv
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TITLE = re.compile(r'^title:\s*"?(.*?)"?\s*$', re.MULTILINE)
CHECK_FOLDER = "https://github.com/Morrison-Lab/gha/tree/main"
GROUPS = ["Has a check", "Could have a check", "Needs a reader"]


def read_rows(name):
    """The rows of a file in `data/`."""
    with (ROOT / "data" / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def group(rule):
    """Which of the three groups a rule is in."""
    if rule["checks"]:
        return GROUPS[0]
    return GROUPS[2] if rule["possible_check"] == "no" else GROUPS[1]


def chapter_link(chapter):
    """A link to a chapter, by its title."""
    text = (ROOT / "chapters" / chapter).read_text(encoding="utf-8")
    return f"[{TITLE.search(text).group(1)}](chapters/{chapter})"


def rule_link(rule):
    """A link to a rule, by its title."""
    return f"[{rule['title']}](chapters/{rule['chapter']}#{rule['anchor']})"


def table(header, widths, rows, numeric=()):
    """A Markdown table; the widths set each column's share of the page."""
    dashes = ["-" * (width - 1) + ":" if name in numeric else ":" + "-" * (width - 1)
              for name, width in zip(header, widths)]
    lines = [header, dashes, *rows]
    return "\n".join("| " + " | ".join(map(str, cells)) + " |" for cells in lines)


def counts(rules, _checks):
    """How many rules of each chapter are in each group."""
    by_chapter = collections.defaultdict(collections.Counter)
    for rule in rules:
        by_chapter[rule["chapter"]][group(rule)] += 1
        by_chapter["all"][group(rule)] += 1
    total = by_chapter.pop("all")
    rows = [[chapter_link(chapter), *(found[name] for name in GROUPS)]
            for chapter, found in by_chapter.items()]
    rows.append(["**All chapters**", *(f"**{total[name]}**" for name in GROUPS)])
    return table(["Chapter", *GROUPS], [40, 20, 20, 20], rows, numeric=GROUPS)


def ideas(rules, _checks):
    """The rules that a script could check, with what it could flag."""
    rows = [[chapter_link(rule["chapter"]), rule_link(rule), rule["possible_check"]]
            for rule in rules if group(rule) == GROUPS[1]]
    return table(["Chapter", "Rule", "What a script could flag"], [25, 35, 40], rows)


def reader(rules, _checks):
    """The rules that only a reader can judge."""
    rows = [[chapter_link(rule["chapter"]), rule_link(rule)]
            for rule in rules if group(rule) == GROUPS[2]]
    return table(["Chapter", "Rule"], [40, 60], rows)


def unruled(rules, checks):
    """The checks that run on this guide and that no rule names."""
    named = {check for rule in rules for check in rule["checks"].split()}
    rows = [[f"[{check['check']}]({CHECK_FOLDER}/{check['check']})", check["result"].capitalize()]
            for check in checks
            if check["check"] not in named and check["runs_in_psw"] == "yes"]
    return table(["Check", "What it does on a violation"], [50, 50], rows)


TABLES = {"counts": counts, "ideas": ideas, "reader": reader, "unruled": unruled}


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in TABLES:
        sys.exit(f"usage: rule_tables.py {{{','.join(TABLES)}}}")
    printed = TABLES[sys.argv[1]](read_rows("rules.csv"), read_rows("checks.csv"))
    # R drops an accented letter when its locale is not UTF-8, so print a code for it.
    print(printed.encode("ascii", "xmlcharrefreplace").decode("ascii"))


if __name__ == "__main__":
    main()
