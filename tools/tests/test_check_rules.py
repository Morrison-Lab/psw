# check-one-function-per-file: allow-multiple
"""Tests for `tools/check_rules.py`. Run: python3 -m unittest discover -s tools/tests"""

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import check_rules  # noqa: E402

PAGE = "chapters/page.qmd"
CHAPTER = """---
title: "Page"
---

# First rule

Text with an anchor. []{#folded-rule}

::: {#exm-one}
## Not a heading of the page
:::

```md
# Not a heading either
```

# A group

{{< include page/part.qmd >}}
"""
PART = "## Name it (*always*) {#name-it}\n"
CHECKS = "check,scope,result,runs_in_psw\ncheck-a,diff,fails,yes\n"
HEADER = "id,title,chapter,anchor,added,source,maxim,fragment,checks\n"
FIRST = "first,First rule,page.qmd,first-rule,2026-12-25,psw#1,Quality,,check-a\n"
FOLDED = "folded,A folded rule,page.qmd,folded-rule,2026-12-25,,,,\n"
NAMED = "named,Name it (always),page.qmd,name-it,2026-12-25,,Quantity Manner,,\n"


def problems(rules=HEADER + FIRST + FOLDED + NAMED, base=None, **changes):
    """The messages for a small guide, with some of its files replaced."""
    files = {
        PAGE: CHAPTER,
        "chapters/page/part.qmd": PART,
        check_rules.SUMMARY: "- [First](page.qmd#first-rule)\n",
        check_rules.CHECKS: CHECKS,
        check_rules.RULES: rules,
    }
    files.update({"page": {PAGE: changes.get("page")},
                  "summary": {check_rules.SUMMARY: changes.get("summary")},
                  "checks": {check_rules.CHECKS: changes.get("checks")}}[next(iter(changes))]
                 if changes else {})
    pages = {PAGE: check_rules.sections(PAGE, files.get)}
    base_pages = None if base is None else {PAGE: check_rules.sections(PAGE, {PAGE: base}.get)}
    found = check_rules.find_problems(files.get, pages, base_pages)
    return [message for _, _, message in found]


class ReadsChapters(unittest.TestCase):
    def test_reads_headings_through_includes_and_outside_divs_and_code(self):
        found = check_rules.sections(PAGE, {PAGE: CHAPTER, "chapters/page/part.qmd": PART}.get)
        self.assertEqual([section.anchor for section in found], ["first-rule", "a-group", "name-it"])
        self.assertEqual(found[0].spans, ["folded-rule"])
        self.assertEqual([section.groups_others for section in found], [False, True, False])

    def test_automatic_anchor_matches_pandoc(self):
        for title, anchor in [("Set `code-fold` by what it does", "set-code-fold-by-what-it-does"),
                              ("Restrictive vs. non-restrictive: that", "restrictive-vs.-non-restrictive-that"),
                              ("Keep \u201cthis\u201d and the reader\u2019s place", "keep-this-and-the-readers-place"),
                              ("3 rules", "rules")]:
            self.assertEqual(check_rules.automatic_anchor(check_rules.plain(title)), anchor)


class ChecksRows(unittest.TestCase):
    def assert_one(self, found, words):
        self.assertEqual(len(found), 1, found)
        self.assertIn(words, found[0])

    def test_a_complete_registry_passes(self):
        self.assertEqual(problems(base=CHAPTER), [])

    def test_wrong_header(self):
        self.assert_one(problems(rules="id,title\n" + FIRST), "the header must be")

    def test_wrong_field_count(self):
        found = problems(rules=HEADER + FIRST + FOLDED + NAMED + "x,y\n")
        self.assert_one(found, "must have 9 fields")

    def test_repeated_id(self):
        self.assert_one(problems(rules=HEADER + FIRST + FOLDED + NAMED.replace("named", "first")),
                        "used twice")

    def test_repeated_place(self):
        self.assert_one(problems(rules=HEADER + FIRST + FIRST.replace("first,", "again,") + NAMED),
                        "has two rows")

    def test_missing_value(self):
        self.assert_one(problems(rules=HEADER + FIRST.replace("first,", ",", 1)), "id is empty")

    def test_bad_date(self):
        self.assert_one(problems(rules=HEADER + FIRST.replace("2026-12-25", "December")), "must be a date")

    def test_unknown_maxim(self):
        self.assert_one(problems(rules=HEADER + FIRST.replace("Quality", "Brevity")), "Brevity")

    def test_unknown_check(self):
        self.assert_one(problems(rules=HEADER + FIRST.replace("check-a", "check-b")), "check-b is not in")

    def test_bad_check_value(self):
        self.assert_one(problems(checks=CHECKS.replace("fails", "blocks")), "result must be one of")

    def test_missing_chapter(self):
        self.assert_one(problems(rules=HEADER + FIRST + NAMED.replace("page.qmd", "gone.qmd")),
                        "is not a chapter")

    def test_missing_anchor(self):
        self.assert_one(problems(rules=HEADER + FIRST + NAMED.replace(",name-it", ",old-name")),
                        "has no anchor #old-name")

    def test_stale_title(self):
        self.assert_one(problems(rules=HEADER + FIRST.replace("First rule", "Old rule")),
                        "the heading at #first-rule")


class ChecksCompleteness(unittest.TestCase):
    def test_a_rule_that_the_summary_links(self):
        found = problems(rules=HEADER + FIRST, summary="- [Name](page.qmd#name-it) and [x](page.qmd#exm-one)\n")
        self.assertEqual(found, ["page.qmd#name-it has no row in data/rules.csv"])

    def test_a_new_section(self):
        found = problems(rules=HEADER + FIRST, base="# First rule\n")
        self.assertEqual(len(found), 1, found)
        self.assertIn("page.qmd#name-it", found[0])

    def test_an_old_section_is_not_reported(self):
        self.assertEqual(problems(rules=HEADER + FIRST, base="# First rule\n\n# Name it\n"), [])

    def test_a_section_marked_not_a_rule(self):
        page = "# First rule\n\n# Reading <!-- not-a-rule: a list of links -->\n"
        self.assertEqual(problems(rules=HEADER + FIRST, base="# First rule\n", page=page), [])

    def test_a_mark_without_a_reason_does_not_count(self):
        page = "# First rule\n\n# Reading <!-- not-a-rule: -->\n"
        self.assertEqual(len(problems(rules=HEADER + FIRST, base="# First rule\n", page=page)), 1)


if __name__ == "__main__":
    unittest.main()
