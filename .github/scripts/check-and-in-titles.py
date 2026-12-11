#!/usr/bin/env python3
"""List headings and div titles that contain "and", for review.

Advisory: always exits 0 and reports GitHub notices, never warnings,
because the `annotation-gate` check fails a PR on a warning annotation.
See the "Give each heading one topic" section of chapters/paper-organization.qmd
for the rule and psw#801 for the design.

Usage:
  check-and-in-titles.py [--base REF] [PATH ...]

With --base, report only titles on lines that the PR adds
(`git diff REF...HEAD`); without it, scan every file.
With no PATH, scan every .qmd and .md file outside the ignored folders.

The strong-case test is a token heuristic, not a parser:
it recognizes a comma, a preposition, a wh-word, or an -ing word after "and",
so it misses other clauses and imperative verbs
and can misread an -ing noun such as "Morning and evening".
That is why the output is advisory.

Put `<!-- check-and-in-titles: allow: <reason> -->` on a title's line
when its "and" joins one unit.
"""

import argparse
import os
import re
import subprocess
import sys

IGNORED = ("_extensions/", "latex-macros/", "_site/", "_freeze/", ".quarto/",
           ".reference-repos/", ".claude-pr/")

PREPOSITIONS = (
    "about|above|across|after|against|among|around|as|at|before|between|by|"
    "for|from|in|into|of|on|over|per|through|to|under|via|with|within|without"
)
WH_WORDS = "how|what|when|where|which|who|whom|whose|why"

HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*(\{[^}]*\})?\s*$")
DIV_TITLE = re.compile(r'^:{3,}.*\btitle="([^"]*)"')
PRAGMA = re.compile(r"<!--\s*check-and-in-titles:\s*allow:\s*\S")
AND = re.compile(r"\band\b", re.IGNORECASE)


def classify(title):
    """Return ("strong", why), ("weak", why), or None for a title."""
    match = AND.search(title)
    if match is None:
        return None
    before = title[: match.start()]
    after = title[match.end():].strip()
    if "," in before.rstrip().rstrip(","):
        return "weak", "lists three or more items"
    if before.rstrip().endswith(","):
        return "strong", 'a comma before "and"'
    first = re.match(r"[A-Za-z][A-Za-z-]*", after)
    word = first.group(0).lower() if first else ""
    if re.fullmatch(PREPOSITIONS, word):
        return "strong", 'joins to a prepositional phrase ("and ' + word + '")'
    if re.fullmatch(WH_WORDS, word):
        return "strong", 'joins to a wh-clause ("and ' + word + '")'
    opening = re.match(r"[A-Za-z]+", before.strip())
    starts_with_action = bool(opening) and opening.group(0).lower().endswith("ing")
    if starts_with_action and word.endswith("ing") and len(word) > 4:
        return "strong", 'joins to a second action ("and ' + word + '")'
    return "weak", "joins two noun phrases"


def titles_in(path):
    """Yield (line number, title text) for each heading and div title."""
    in_fence = False
    in_front_matter = False
    with open(path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()
    for number, line in enumerate(lines, start=1):
        if number == 1 and line.strip() == "---":
            in_front_matter = True
            continue
        if in_front_matter:
            in_front_matter = line.strip() != "---"
            continue
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            continue
        if in_fence or PRAGMA.search(line):
            continue
        heading = HEADING.match(line)
        if heading:
            yield number, heading.group(2)
            continue
        div = DIV_TITLE.match(line)
        if div:
            yield number, div.group(1)


def added_lines(base):
    """Map each changed file to the set of line numbers that the PR adds."""
    diff = subprocess.run(
        ["git", "diff", "-U0", "--no-color", base + "...HEAD", "--", "*.qmd", "*.md"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    added = {}
    current = None
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:]
            added[current] = set()
        elif line.startswith("@@") and current is not None:
            hunk = re.search(r"\+(\d+)(?:,(\d+))?", line)
            start = int(hunk.group(1))
            count = int(hunk.group(2) or 1)
            added[current].update(range(start, start + count))
    return added


def all_files():
    for root, _dirs, files in os.walk("."):
        for name in files:
            if name.endswith((".qmd", ".md")):
                yield os.path.relpath(os.path.join(root, name))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--base", help="report only lines added since this ref")
    parser.add_argument("paths", nargs="*")
    args = parser.parse_args()

    only = added_lines(args.base) if args.base else None
    if only is not None:
        files = sorted(only)
    elif args.paths:
        files = args.paths
    else:
        files = sorted(all_files())

    findings = []
    for path in files:
        if path.startswith(IGNORED) or "/outtakes/" in path or not os.path.exists(path):
            continue
        for number, title in titles_in(path):
            if only is not None and number not in only[path]:
                continue
            verdict = classify(title)
            if verdict:
                findings.append((verdict[0], path, number, title, verdict[1]))

    findings.sort(key=lambda f: (f[0] != "strong", f[1], f[2]))
    for level, path, number, title, why in findings:
        if level == "strong":
            hint = "Split the section or name the umbrella concept."
        elif "lists" in why:
            hint = "Check that every item is one topic of this section."
        else:
            hint = "Keep it only if the pair is one unit."
        print(
            f'::notice file={path},line={number},title="and" in a title ({level})::'
            f'"{title}" {why}. {hint}'
        )

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary and findings:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write('### Titles with "and"\n\n')
            handle.write("| Strength | Where | Title | Why |\n|---|---|---|---|\n")
            for level, path, number, title, why in findings:
                handle.write(f"| {level} | `{path}:{number}` | {title} | {why} |\n")
    strong = sum(1 for f in findings if f[0] == "strong")
    print(f"{len(findings)} titles with \"and\" ({strong} strong).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
