#!/usr/bin/env python3
# check-one-function-per-file: allow-multiple
"""Check the rule registry, `data/rules.csv`, against the chapters.

The registry has one row per writing rule in this guide.
`data/README.md` describes its columns.

These findings fail the check:

- a row is malformed: a missing value, a repeated id or place,
  a maxim that is not one of Grice's four, or a check that `data/checks.csv` does not list;
- a rule has no check and `possible_check` is empty, or it has both;
- a row points at a chapter or an anchor that does not exist,
  or its title differs from the heading at that anchor;
- the Summary links a rule that has no row;
- a pull request adds a section, or a `[]{#rule-id}` anchor for a rule inside one, with no row;
- a pull request adds a row for a rule that the Summary does not link;
- a pull request changes a row's id, or deletes the row of a rule that is still in its chapter.

The last three compare with the base branch, so older sections never block unrelated work.

A new section or anchor that states no rule takes a comment on its line,
`<!-- not-a-rule: the reason -->`, before the heading's `{#id}`.
A heading with other headings under it and no text of its own needs no row and no comment.

Usage: `python3 tools/check_rules.py [--base origin/main]`.
Without `--base`, the comparison with the base branch is skipped.
"""

import argparse
import csv
import dataclasses
import datetime
import pathlib
import posixpath
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RULES = "data/rules.csv"
CHECKS = "data/checks.csv"
SUMMARY = "chapters/summary.qmd"
RULE_COLUMNS = ["id", "title", "chapter", "anchor", "added", "source", "maxim", "fragment", "checks",
                "possible_check"]
# The columns that say which rule a row is about.
PLACE_COLUMNS = ["id", "chapter", "anchor"]
CHECK_COLUMNS = ["check", "scope", "result", "runs_in_psw"]
CHECK_VALUES = {
    "scope": {"diff", "whole tree"},
    "result": {"fails", "warns"},
    "runs_in_psw": {"yes", "no"},
}
REQUIRED = ["id", "title", "chapter", "anchor", "added"]
NOT_IDEAS = {"no", "none", "n/a", "na", "tbd", "todo", "yes", "?", "-"}
MAXIMS = {"Quantity", "Quality", "Relation", "Manner"}
# These pages explain or index the rules; they state none of their own.
NOT_CHAPTERS = {"chapters/intro.qmd", SUMMARY}

INCLUDE = re.compile(r"^\s*\{\{<\s*include\s+(\S+)\s*>\}\}\s*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
DIV = re.compile(r"^\s*:{3,}\s*(.*?)\s*:*\s*$")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
ATTRIBUTES = re.compile(r"\s*\{([^{}]*)\}\s*$")
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
NOT_A_RULE = re.compile(r"<!--\s*not-a-rule:\s*\S.*?-->", re.DOTALL)
SPAN = re.compile(r"\[\]\{#([\w-]+)[^}]*\}")
EMPHASIS = re.compile(r"(?<!\w)_(\S(?:.*?\S)?)_(?!\w)")
# Pandoc prints an `{#id}` that a comment follows, and drops the id.
ID_BEFORE_COMMENT = re.compile(r"\{#[^{}]*\}\s*<!--")
LINK = re.compile(r"\[([^\[\]]*)\]\([^()]*\)")
CODE_SPAN = re.compile(r"`[^`\n]+`")
SUMMARY_LINK = re.compile(r"\]\(([\w-]+\.qmd)#([^()\s]+)\)")
# A Summary line can also link an example or a definition, which is not a rule.
DIV_PREFIXES = ("exm-", "def-", "fig-", "tbl-", "thm-", "exr-", "sol-", "eq-", "rem-")


@dataclasses.dataclass
class Section:
    """One heading of a chapter, with the anchors that sit in its text."""

    title: str
    anchor: str
    level: int
    file: str
    line: int
    exempt: bool
    id_is_lost: bool = False
    has_text: bool = False
    has_children: bool = False
    spans: list = dataclasses.field(default_factory=list)
    exempt_spans: set = dataclasses.field(default_factory=set)

    @property
    def only_groups(self):
        """Whether the heading only groups the headings under it."""
        return self.has_children and not self.has_text

    def add_spans(self, line):
        """Record the anchors on a line of the section."""
        anchors = SPAN.findall(line)
        self.spans += anchors
        if NOT_A_RULE.search(line):
            self.exempt_spans.update(anchors)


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
    in_comment = False
    front_matter = text.startswith("---\n")
    for number, line in enumerate(text.splitlines(), 1):
        if front_matter:
            front_matter = number == 1 or line != "---"
            continue
        if fence is None:
            opened = in_comment or "<!--" in COMMENT.sub("", line)
            was_in_comment, in_comment = in_comment, opened and "-->" not in COMMENT.sub("", line)
            if was_in_comment:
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
    return " ".join(EMPHASIS.sub(r"\1", re.sub(r"[`*]", "", title)).split())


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
                found[-1].add_spans(line)
                found[-1].has_text |= not depth and bool(SPAN.sub("", COMMENT.sub("", line)).strip())
            continue
        text = SPAN.sub("", COMMENT.sub("", heading.group(2))).strip()
        attributes = ATTRIBUTES.search(text)
        explicit = re.search(r"#([^\s}]+)", attributes.group(1)) if attributes else None
        title = plain(ATTRIBUTES.sub("", text))
        level = len(heading.group(1))
        if found and level > found[-1].level:
            found[-1].has_children = True
        anchor = explicit.group(1) if explicit else automatic_anchor(title)
        found.append(Section(title, anchor, level, file, number, bool(NOT_A_RULE.search(line)),
                             id_is_lost=bool(ID_BEFORE_COMMENT.search(line))))
        found[-1].add_spans(line)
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


def anchors_of(page):
    """Every anchor of a page's headings and of the rules inside its sections."""
    return {anchor for section in page for anchor in [section.anchor, *section.spans]}


def is_date(text):
    """Whether the text is a real date written as 2026-12-25."""
    try:
        return datetime.date.fromisoformat(text).isoformat() == text
    except ValueError:
        return False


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


def read_base_rows(read):
    """The rows of the base branch's registry, whose other columns may differ from today's."""
    text = read(RULES)
    # The base branch has no registry until the pull request that adds it merges.
    if text is None:
        return []
    reader = csv.DictReader(text.splitlines())
    missing = [column for column in PLACE_COLUMNS if column not in (reader.fieldnames or [])]
    if missing:
        sys.exit(f"error: {RULES} on the base branch has no column {', '.join(missing)}, "
                 "so lost rows cannot be found")
    return list(reader)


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


def check_idea(idea):
    """What is wrong with the wording of a possible_check value."""
    if idea != idea.strip():
        return ["possible_check starts or ends with a space"]
    if idea != "no" and idea.lower().rstrip(".") in NOT_IDEAS:
        return ["possible_check must be exactly no, or say what a script could flag"]
    return []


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
        if row["added"] and not is_date(row["added"]):
            messages.append("added must be a date such as 2026-12-25")
        messages += [f"{maxim} is not one of Grice's maxims"
                     for maxim in row["maxim"].split() if maxim not in MAXIMS]
        messages += [f"{check} is not in {CHECKS}"
                     for check in row["checks"].split() if check not in known_checks]
        if not row["checks"] and not row["possible_check"]:
            messages.append("with no check, possible_check must say what a script could flag, or no")
        messages += check_idea(row["possible_check"])
        if row["checks"] and row["possible_check"]:
            messages.append("possible_check must be empty when a check exists")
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
        if row["anchor"] not in anchors_of(page):
            problems.append((RULES, row["line"],
                             f"{row['chapter']} has no anchor #{row['anchor']}; "
                             "update the row when a rule moves or its heading changes"))
        elif titles.get(row["anchor"], row["title"]) != row["title"]:
            problems.append((RULES, row["line"],
                             f"the heading at #{row['anchor']} is \"{titles[row['anchor']]}\", "
                             f"but the row's title is \"{row['title']}\""))
    return problems


def check_heading_lines(pages):
    """Headings whose comment makes Pandoc drop their id."""
    return [(section.file, section.line, "put the comment before the heading's {#id}, not after it")
            for page in pages.values() for section in page if section.id_is_lost]


def summary_links(read):
    """Each link to a rule that a reader of the Summary sees, as (line number, chapter, anchor)."""
    text = COMMENT.sub(lambda comment: "\n" * comment[0].count("\n"), read(SUMMARY) or "")
    return [(number, chapter, anchor)
            for number, line in enumerate(CODE_SPAN.sub("", text).splitlines(), 1)
            for chapter, anchor in SUMMARY_LINK.findall(line)]


def check_summary(rows, pages, read):
    """Rules that the Summary links and the registry lacks."""
    listed = {(row["chapter"], row["anchor"]) for row in rows}
    listed |= {(path.removeprefix("chapters/"), section.anchor)
               for path, page in pages.items() for section in page if section.only_groups}
    return [(SUMMARY, number, f"{chapter}#{anchor} has no row in {RULES}")
            for number, chapter, anchor in summary_links(read)
            if (chapter, anchor) not in listed and not anchor.startswith(DIV_PREFIXES)]


def check_new_entries(rows, base_rows, read):
    """Rows that are new to the registry and whose rule the Summary does not link."""
    old_ids = {row["id"] for row in base_rows}
    ids = {row["id"] for row in rows}
    # A row at the place of a base row whose id is gone is an old rule with a changed id.
    renamed = {(row["chapter"], row["anchor"]) for row in base_rows if row["id"] not in ids}
    linked = {(chapter, anchor) for _, chapter, anchor in summary_links(read)}
    return [(RULES, row["line"], f"the new rule {row['id']} has no entry in {SUMMARY}. "
                                 f"Add one that links {row['chapter']}#{row['anchor']}")
            for row in rows
            if row["id"] not in old_ids and (row["chapter"], row["anchor"]) not in renamed | linked]


def rule_anchors(section):
    """The anchors of a section that state a rule."""
    own = [] if section.exempt or section.only_groups else [section.anchor]
    return own + [span for span in section.spans if span not in section.exempt_spans]


def check_new_rules(rows, pages, base_pages):
    """Sections and anchors that are new to their chapter and that have no row."""
    listed = {(f"chapters/{row['chapter']}", row["anchor"]) for row in rows}
    base = {(path, anchor) for path, page in base_pages.items() for anchor in anchors_of(page)}
    return [
        (section.file, section.line,
         f"{path.removeprefix('chapters/')}#{anchor} is new and has no row in {RULES}. "
         "Add one, or put `<!-- not-a-rule: the reason -->` on its line if it states no rule")
        for path, page in pages.items()
        for section in page
        for anchor in rule_anchors(section)
        if (path, anchor) not in base | listed
    ]


def check_lost_rows(rows, pages, base_rows):
    """Rows of the base branch that are gone or have a new id, while their rule remains.

    A row whose id and place both change looks the same as one rule deleted and another added,
    so reviewers check for that case.
    """
    ids = {row["id"] for row in rows}
    by_place = {(row["chapter"], row["anchor"]): row for row in rows}
    problems = []
    for old in base_rows:
        place = (old["chapter"], old["anchor"])
        if old["id"] in ids:
            continue
        if place in by_place:
            problems.append((RULES, by_place[place]["line"],
                             f"the id of this row was {old['id']}; ids never change"))
        elif any(old["anchor"] in rule_anchors(section)
                 for section in pages.get(f"chapters/{old['chapter']}", [])):
            problems.append((RULES, 1, f"the row {old['id']} is gone, "
                                       f"but {old['chapter']}#{old['anchor']} is still there"))
    return problems


def find_problems(read, pages, base_pages=None, base_rows=()):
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
    problems += check_heading_lines(pages)
    problems += check_summary(rules, pages, read)
    if base_pages is not None:
        problems += check_new_rules(rules, pages, base_pages)
        problems += check_lost_rows(rules, pages, base_rows)
    # Without a registry on the base branch, every rule would look new.
    if base_rows:
        problems += check_new_entries(rules, base_rows, read)
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", help="the commit that new sections are counted from")
    base = parser.parse_args().base
    pages = {path: sections(path, working_tree) for path in chapter_paths()}
    base_pages, base_rows = None, []
    if base:
        if subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}"],
                          cwd=ROOT, stdout=subprocess.DEVNULL).returncode:
            sys.exit(f"error: git has no commit {base}; fetch it first")
        read_base = at_commit(base)
        base_pages = {path: sections(path, read_base) for path in chapter_paths(base)}
        base_rows = read_base_rows(read_base)
    else:
        print("No --base given, so new and lost rules were not checked.")
    problems = find_problems(working_tree, pages, base_pages, base_rows)
    for file, line, message in problems:
        print(f"::error file={file},line={line},title=Rule registry::{message}")
    print(f"Read {sum(map(len, pages.values()))} sections in {len(pages)} chapters: "
          f"{len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
