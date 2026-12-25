#!/usr/bin/env python3
# check-one-function-per-file: allow-multiple
"""Check the rule registry, `data/rules.csv`, against the chapters.

The registry has one row per writing rule in this guide.
`data/README.md` describes its columns.

Four findings fail the check:

- a row is malformed: a missing value, a repeated id or place,
  a maxim that is not one of Grice's four, or a check that `data/checks.csv` does not list;
- a row points at a chapter or an anchor that does not exist,
  or its title differs from the heading at that anchor;
- the Summary links a rule that has no row;
- a pull request adds a section with no row.
  Only sections that the base branch lacks count, so older ones never block unrelated work.

A new section that states no rule takes a comment on its heading line,
`<!-- not-a-rule: the reason -->`.
A heading that only groups other headings needs no row and no comment.

Usage: `python3 tools/check_rules.py [--base origin/main]`.
Without `--base`, the last finding is skipped, since nothing says which sections are new.
"""

import argparse
import csv
import dataclasses
import pathlib
import posixpath
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RULES = "data/rules.csv"
CHECKS = "data/checks.csv"
SUMMARY = "chapters/summary.qmd"
RULE_COLUMNS = ["id", "title", "chapter", "anchor", "added", "source", "maxim", "fragment", "checks"]
CHECK_COLUMNS = ["check", "scope", "result", "runs_in_psw"]
CHECK_VALUES = {
    "scope": {"diff", "whole tree"},
    "result": {"fails", "warns"},
    "runs_in_psw": {"yes", "no"},
}
REQUIRED = ["id", "title", "chapter", "anchor", "added"]
MAXIMS = {"Quantity", "Quality", "Relation", "Manner"}
# These pages explain or index the rules; they state none of their own.
NOT_CHAPTERS = {"chapters/intro.qmd", SUMMARY}

INCLUDE = re.compile(r"^\s*\{\{<\s*include\s+(\S+)\s*>\}\}\s*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
DIV = re.compile(r"^\s*:{3,}\s*(.*?)\s*:*\s*$")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
ATTRIBUTES = re.compile(r"\s*\{([^{}]*)\}\s*$")
COMMENT = re.compile(r"<!--.*?-->")
NOT_A_RULE = re.compile(r"<!--\s*not-a-rule:\s*\S.*?-->")
SPAN_ID = re.compile(r"\[\]\{#([\w-]+)[^}]*\}")
LINK = re.compile(r"\[([^\[\]]*)\]\([^()]*\)")
SUMMARY_LINK = re.compile(r"\]\(([\w-]+\.qmd)#([^()\s]+)\)")


@dataclasses.dataclass
class Section:
    """One heading of a chapter, with the anchors that sit in its text."""

    title: str
    anchor: str
    level: int
    file: str
    line: int
    exempt: bool
    groups_others: bool = False
    spans: list = dataclasses.field(default_factory=list)


def working_tree(path):
    """The text of a file in the working tree, or None when it is missing."""
    file = ROOT / path
    return file.read_text(encoding="utf-8") if file.is_file() else None


def at_commit(ref):
    """A reader of files as they were at a commit."""
    def read(path):
        shown = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT,
                               capture_output=True, text=True, encoding="utf-8")
        return shown.stdout if shown.returncode == 0 else None
    return read


def expanded_lines(path, read):
    """Each line of a page as (file, line number, text), with its includes in place."""
    text = read(path)
    if text is None:
        return
    fence = None
    front_matter = text.startswith("---\n")
    for number, line in enumerate(text.splitlines(), 1):
        if front_matter:
            front_matter = number == 1 or line != "---"
            continue
        mark = FENCE.match(line)
        if mark and fence is None:
            fence = mark.group(1)
        elif mark and mark.group(1).startswith(fence) and line.strip() == mark.group(1):
            fence = None
        elif fence is None and INCLUDE.match(line):
            target = posixpath.join(posixpath.dirname(path), INCLUDE.match(line).group(1))
            yield from expanded_lines(posixpath.normpath(target), read)
        elif fence is None:
            yield path, number, line


def plain(title):
    """A heading's text without its comments, links, and code or emphasis marks."""
    title = LINK.sub(r"\1", COMMENT.sub("", title))
    return " ".join(re.sub(r"[`*]", "", title).split())


def automatic_anchor(title):
    """The id that Pandoc gives a heading that sets none."""
    kept = re.sub(r"[^\w\s.-]", "", title.lower())
    return re.sub(r"^[^a-z]+", "", re.sub(r"\s+", "-", kept.strip())) or "section"


def sections(path, read):
    """The headings of a page, outside its divs."""
    found = []
    depth = 0
    for file, number, line in expanded_lines(path, read):
        div = DIV.match(line)
        if div:
            depth = depth + 1 if div.group(1) else max(depth - 1, 0)
            continue
        heading = HEADING.match(line)
        if depth or not heading:
            if found:
                found[-1].spans += SPAN_ID.findall(line)
            continue
        exempt = bool(NOT_A_RULE.search(line))
        text = COMMENT.sub("", heading.group(2)).strip()
        attributes = ATTRIBUTES.search(text)
        explicit = re.search(r"#([^\s}]+)", attributes.group(1)) if attributes else None
        title = plain(ATTRIBUTES.sub("", text))
        level = len(heading.group(1))
        if found and level > found[-1].level:
            found[-1].groups_others = True
        anchor = explicit.group(1) if explicit else automatic_anchor(title)
        found.append(Section(title, anchor, level, file, number, exempt))
    return found


def chapter_paths(ref=None):
    """The chapter pages in the working tree, or at a commit."""
    if ref is None:
        names = [file.relative_to(ROOT).as_posix() for file in ROOT.glob("chapters/*.qmd")]
    else:
        listed = subprocess.run(["git", "ls-tree", "--name-only", ref, "chapters/"], cwd=ROOT,
                                capture_output=True, text=True, check=True)
        names = [name for name in listed.stdout.splitlines() if name.endswith(".qmd")]
    return sorted(name for name in names
                  if name not in NOT_CHAPTERS and not name.startswith("chapters/_"))


def read_table(path, columns, read):
    """The rows of a CSV file as dictionaries, and what is wrong with its shape."""
    text = read(path)
    if text is None:
        return [], [(path, 1, "the file is missing")]
    reader = csv.DictReader(text.splitlines())
    if reader.fieldnames != columns:
        return [], [(path, 1, f"the header must be {','.join(columns)}")]
    rows, problems = [], []
    for row in reader:
        if None in row or None in row.values():
            problems.append((path, reader.line_num, f"the row must have {len(columns)} fields"))
        else:
            rows.append({**row, "line": reader.line_num})
    return rows, problems


def check_table(rows):
    """Problems in `data/checks.csv`."""
    problems, seen = [], set()
    for row in rows:
        if row["check"] in seen:
            problems.append((CHECKS, row["line"], f"{row['check']} is listed twice"))
        seen.add(row["check"])
        problems += [(CHECKS, row["line"], f"{column} must be one of: {', '.join(sorted(allowed))}")
                     for column, allowed in CHECK_VALUES.items() if row[column] not in allowed]
    return problems


def check_values(rows, known_checks):
    """Rows of the registry with a missing, repeated, or unknown value."""
    problems, ids, places = [], set(), set()
    for row in rows:
        place = (row["chapter"], row["anchor"])
        messages = [f"{column} is empty" for column in REQUIRED if not row[column]]
        if row["id"] in ids:
            messages.append(f"the id {row['id']} is used twice")
        if place in places:
            messages.append(f"{row['chapter']}#{row['anchor']} has two rows")
        if row["added"] and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["added"]):
            messages.append("added must be a date such as 2026-12-25")
        messages += [f"{maxim} is not one of Grice's maxims"
                     for maxim in row["maxim"].split() if maxim not in MAXIMS]
        messages += [f"{check} is not in {CHECKS}"
                     for check in row["checks"].split() if check not in known_checks]
        problems += [(RULES, row["line"], message) for message in messages]
        ids.add(row["id"])
        places.add(place)
    return problems


def check_places(rows, pages):
    """Rows of the registry whose chapter, anchor, or title does not match the chapters."""
    problems = []
    for row in rows:
        page = pages.get(f"chapters/{row['chapter']}")
        if page is None:
            problems.append((RULES, row["line"], f"chapters/{row['chapter']} is not a chapter"))
            continue
        titles = {section.anchor: section.title for section in page}
        spans = {span for section in page for span in section.spans}
        if row["anchor"] not in titles and row["anchor"] not in spans:
            problems.append((RULES, row["line"],
                             f"{row['chapter']} has no anchor #{row['anchor']}; "
                             "update the row when a rule moves or its heading changes"))
        elif titles.get(row["anchor"], row["title"]) != row["title"]:
            problems.append((RULES, row["line"],
                             f"the heading at #{row['anchor']} is \"{titles[row['anchor']]}\", "
                             f"but the row's title is \"{row['title']}\""))
    return problems


def check_summary(rows, read):
    """Rules that the Summary links and the registry lacks."""
    listed = {(row["chapter"], row["anchor"]) for row in rows}
    problems = []
    for number, line in enumerate((read(SUMMARY) or "").splitlines(), 1):
        problems += [(SUMMARY, number, f"{chapter}#{anchor} has no row in {RULES}")
                     for chapter, anchor in SUMMARY_LINK.findall(line)
                     if (chapter, anchor) not in listed and not anchor.startswith(DIV_PREFIXES)]
    return problems


# A Summary line can also link an example or a definition, which is not a rule.
DIV_PREFIXES = ("exm-", "def-", "fig-", "tbl-", "thm-", "exr-", "sol-", "eq-", "rem-")


def check_new_sections(rows, pages, base_pages):
    """Sections that the base branch lacks and that have no row."""
    listed = {(f"chapters/{row['chapter']}", row["anchor"]) for row in rows}
    # An anchor that moved to another chapter is not new.
    known = {section.anchor for page in base_pages.values() for section in page}
    return [
        (section.file, section.line,
         f"the section \"{section.title}\" has no row in {RULES}. "
         f"Add one for {path.removeprefix('chapters/')}#{section.anchor}, "
         "or put `<!-- not-a-rule: the reason -->` on the heading line if it states no rule")
        for path, page in pages.items()
        for section in page
        if section.anchor not in known
        and (path, section.anchor) not in listed
        and not section.exempt
        and not section.groups_others
    ]


def find_problems(read, pages, base_pages=None):
    """Every finding, as (file, line, message)."""
    rules, rule_problems = read_table(RULES, RULE_COLUMNS, read)
    checks, check_problems = read_table(CHECKS, CHECK_COLUMNS, read)
    problems = rule_problems + check_problems
    # A file that could not be read would report every rule as missing.
    if not rules or not checks:
        return problems or [(RULES, 1, f"{RULES} and {CHECKS} must each have a row")]
    problems += check_table(checks)
    problems += check_values(rules, {row["check"] for row in checks})
    problems += check_places(rules, pages)
    problems += check_summary(rules, read)
    if base_pages is not None:
        problems += check_new_sections(rules, pages, base_pages)
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", help="the commit that new sections are counted from")
    base = parser.parse_args().base
    pages = {path: sections(path, working_tree) for path in chapter_paths()}
    base_pages = None
    if base:
        read_base = at_commit(base)
        base_pages = {path: sections(path, read_base) for path in chapter_paths(base)}
    problems = find_problems(working_tree, pages, base_pages)
    for file, line, message in problems:
        print(f"::error file={file},line={line},title=Rule registry::{message}")
    print(f"Read {sum(map(len, pages.values()))} sections in {len(pages)} chapters: "
          f"{len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
