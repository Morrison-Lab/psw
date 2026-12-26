# check-one-function-per-file: allow-multiple
"""Tests for `tools/check_rules.py`. Run: python3 -m unittest discover -s tools/tests"""

import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

TOOL = pathlib.Path(__file__).resolve().parent.parent / "check_rules.py"
sys.path.insert(0, str(TOOL.parent))
import check_rules  # noqa: E402

PAGE = "chapters/page.qmd"
OTHER = "chapters/other.qmd"
PART_FILE = "chapters/page/part.qmd"
CHAPTER = """---
title: "Page"
# A comment in the front matter
---

# First rule

Text with an anchor. []{#folded-rule}

:::: {#exm-one}
::: {.panel}
## Not a heading of the page
:::
## Not a heading of the page either
::::

````md
```
# Not a heading in a nested code block
```
````

<!--
# Not a heading in a comment
-->

# A group

{{< include page/part.qmd >}}
"""
PART = "## Name it (*always*) {#name-it}\n"
CHECKS = "check,scope,result,runs_in_psw\ncheck-a,diff,fails,yes\n"
HEADER = "id,title,chapter,anchor,added,source,maxim,fragment,checks,possible_check\n"
FIRST = "first,First rule,page.qmd,first-rule,2026-12-25,psw#1,Quality,,check-a,\n"
FOLDED = "folded,A folded rule,page.qmd,folded-rule,2026-12-25,,,,,no\n"
NAMED = "named,Name it (always),page.qmd,name-it,2026-12-25,,Quantity Manner,,,A bare verb\n"
RULES = HEADER + FIRST + FOLDED + NAMED
GUIDE = {
    PAGE: CHAPTER,
    PART_FILE: PART,
    check_rules.SUMMARY: "- [First](page.qmd#first-rule)\n",
    check_rules.CHECKS: CHECKS,
    check_rules.RULES: RULES,
}


def changed(changes):
    """The small guide with some files replaced, or removed when None."""
    return {path: text for path, text in {**GUIDE, **changes}.items() if text is not None}


def read_pages(files):
    """The sections of each chapter of a guide."""
    names = [name for name in files if name.count("/") == 1 and name.endswith(".qmd")]
    return {name: check_rules.sections(name, files.get)
            for name in names if name not in check_rules.NOT_CHAPTERS}


def messages(changes=None, base=None):
    """The findings for a changed guide, compared with a base guide when there is one."""
    files = changed(changes or {})
    base_pages, base_rows = None, []
    if base is not None:
        base_files = changed(base)
        base_pages = read_pages(base_files)
        base_rows = check_rules.read_base_rows(base_files.get)
    found = check_rules.find_problems(files.get, read_pages(files), base_pages, base_rows)
    return [message for _, _, message in found]


class Findings(unittest.TestCase):
    def assert_one(self, found, words):
        self.assertEqual(len(found), 1, found)
        self.assertIn(words, found[0])

    def assert_rules(self, rules, words):
        self.assert_one(messages({check_rules.RULES: rules}), words)


class ReadsChapters(unittest.TestCase):
    def test_reads_headings_outside_divs_code_comments_and_front_matter(self):
        first, group, named = read_pages(GUIDE)[PAGE]
        self.assertEqual([first.anchor, group.anchor, named.anchor], ["first-rule", "a-group", "name-it"])
        self.assertEqual((named.title, named.file, named.line), ("Name it (always)", PART_FILE, 1))
        self.assertEqual(first.spans, ["folded-rule"])
        self.assertEqual([first.only_groups, group.only_groups, named.only_groups], [False, True, False])

    def test_automatic_anchor_matches_pandoc(self):
        for title, anchor in [("Set `code-fold` by what it does", "set-code-fold-by-what-it-does"),
                              ("Restrictive vs. non-restrictive: that", "restrictive-vs.-non-restrictive-that"),
                              ("Keep \u201cthis\u201d and the reader\u2019s place", "keep-this-and-the-readers-place"),
                              ("Use _exact_ words, not snake_case_names", "use-exact-words-not-snake_case_names"),
                              ("3 rules", "rules")]:
            self.assertEqual(check_rules.automatic_anchor(check_rules.plain(title)), anchor)

    def test_an_empty_span_is_not_the_heading_id(self):
        section, = check_rules.sections(PAGE, {PAGE: "# Appositive fronting []{#old-name}\n"}.get)
        self.assertEqual((section.title, section.anchor, section.spans),
                         ("Appositive fronting", "appositive-fronting", ["old-name"]))


class ChecksRows(Findings):
    def test_a_complete_registry_passes(self):
        self.assertEqual(messages(base={}), [])

    def test_missing_file(self):
        self.assert_one(messages({check_rules.RULES: None}), "the file is missing")

    def test_wrong_header(self):
        self.assert_rules("id,title\n" + FIRST, "the header must be")

    def test_wrong_field_count(self):
        self.assert_rules(RULES + "x,y\n", "must have 10 fields")

    def test_repeated_id(self):
        self.assert_rules(HEADER + FIRST + FOLDED + NAMED.replace("named", "first"), "used twice")

    def test_repeated_place(self):
        self.assert_rules(HEADER + FIRST + FIRST.replace("first,", "again,") + NAMED, "has two rows")

    def test_missing_value(self):
        self.assert_rules(HEADER + FIRST.replace("first,", ",", 1), "id is empty")

    def test_impossible_date(self):
        self.assert_rules(HEADER + FIRST.replace("2026-12-25", "2026-99-99"), "must be a date")

    def test_unknown_maxim(self):
        self.assert_rules(HEADER + FIRST.replace("Quality", "Brevity"), "Brevity")

    def test_unknown_check(self):
        self.assert_rules(HEADER + FIRST.replace("check-a", "check-b"), "check-b is not in")

    def test_a_rule_with_no_check_and_no_note_fails(self):
        self.assert_rules(HEADER + FIRST + FOLDED.replace(",no\n", ",\n"), "possible_check must say")

    def test_another_spelling_of_no_fails(self):
        for idea in ["No", "No.", "n/a", "TBD"]:
            with self.subTest(idea=idea):
                self.assert_rules(HEADER + FIRST + FOLDED.replace(",no\n", f",{idea}\n"), "must be exactly no")

    def test_a_space_around_a_note_fails(self):
        for idea in [" ", "no ", " A listed word"]:
            with self.subTest(idea=idea):
                self.assert_rules(HEADER + FIRST + FOLDED.replace(",no\n", f",{idea}\n"), "with a space")

    def test_a_rule_with_a_check_and_a_note_fails(self):
        self.assert_rules(HEADER + FIRST.replace("check-a,", "check-a,no"), "possible_check must be empty")

    def test_bad_check_value(self):
        self.assert_one(messages({check_rules.CHECKS: CHECKS.replace("fails", "blocks")}), "result must be one of")

    def test_repeated_check(self):
        self.assert_one(messages({check_rules.CHECKS: CHECKS + "check-a,diff,fails,yes\n"}), "listed twice")

    def test_missing_chapter(self):
        self.assert_rules(HEADER + FIRST + NAMED.replace("page.qmd", "gone.qmd"), "is not a chapter")

    def test_missing_anchor(self):
        self.assert_rules(HEADER + FIRST + NAMED.replace(",name-it", ",old-name"), "has no anchor #old-name")

    def test_stale_title(self):
        self.assert_rules(HEADER + FIRST.replace("First rule", "Old rule"), "the heading at #first-rule")

    def test_a_comment_after_the_heading_id(self):
        self.assert_one(messages({PART_FILE: PART.strip() + " <!-- not-a-rule: a list -->\n"}),
                        "put the comment before")


class ChecksTheSummary(Findings):
    def summary(self, target):
        return messages({check_rules.RULES: HEADER + FIRST, check_rules.SUMMARY: f"- [Rule](page.qmd#{target})\n"})

    def test_a_linked_rule_needs_a_row(self):
        self.assert_one(self.summary("name-it"), "page.qmd#name-it has no row")

    def test_a_linked_group_or_example_does_not(self):
        self.assertEqual(self.summary("a-group") + self.summary("exm-one"), [])


class ComparesWithTheBase(Findings):
    NEW_RULE = {
        PAGE: CHAPTER + "\n# New rule\n",
        check_rules.RULES: RULES + "new,New rule,page.qmd,new-rule,2026-12-25,,,,,no\n",
    }
    NEW_ENTRY = "- [First](page.qmd#first-rule)\n- [New](page.qmd#new-rule)\n"

    def added(self, text):
        """The findings when a pull request adds text to the end of the page."""
        return messages({PAGE: CHAPTER + text}, base={})

    def test_a_new_section(self):
        self.assert_one(self.added("\n# New rule\n"), "page.qmd#new-rule is new")

    def test_a_new_section_with_a_row_passes(self):
        self.assertEqual(messages({**self.NEW_RULE, check_rules.SUMMARY: self.NEW_ENTRY}, base={}), [])

    def test_a_new_rule_needs_a_summary_entry(self):
        self.assert_one(messages(self.NEW_RULE, base={}), "the new rule new has no entry in chapters/summary.qmd")

    def test_a_hidden_link_or_another_chapters_rule_is_no_entry(self):
        for link in ["<!-- [New](page.qmd#new-rule) -->", "<!--\n[New](page.qmd#new-rule)\n-->",
                     "`[New](page.qmd#new-rule)`"]:
            found = messages({**self.NEW_RULE, check_rules.SUMMARY: f"- A note. {link}\n"}, base={})
            self.assert_one(found, "the new rule new has no entry")
        group = {OTHER: "# New rule\n\n## Example <!-- not-a-rule: an example -->\n",
                 check_rules.SUMMARY: "- [New](other.qmd#new-rule)\n"}
        self.assert_one(messages({**self.NEW_RULE, **group}, base={}), "the new rule new has no entry")

    def test_a_new_rule_at_the_anchor_of_a_moved_rule_needs_an_entry(self):
        rows = (RULES.replace("page.qmd,name-it", "other.qmd,name-it")
                + "new,Name it (always),page.qmd,name-it,2026-12-25,,,,,no\n")
        moved = {OTHER: "# Name it (always) {#name-it}\n", check_rules.RULES: rows}
        self.assert_one(messages(moved, base={}), "the new rule new has no entry")

    def test_an_old_rule_needs_no_summary_entry(self):
        self.assertEqual(messages(self.NEW_RULE, base=self.NEW_RULE), [])

    def test_the_first_registry_needs_no_summary_entries(self):
        self.assertEqual(messages(self.NEW_RULE, base={**self.NEW_RULE, check_rules.RULES: None}), [])

    def test_a_new_anchor_for_a_folded_rule(self):
        self.assert_one(self.added("\nText. []{#new-rule}\n"), "page.qmd#new-rule is new")

    def test_an_old_section_with_no_row_is_not_reported(self):
        self.assertEqual(messages({PAGE: CHAPTER + "\n# Old\n"}, base={PAGE: CHAPTER + "\n# Old\n"}), [])

    def test_a_section_marked_not_a_rule(self):
        self.assertEqual(self.added("\n# Reading <!-- not-a-rule: a list of links -->\n"), [])
        self.assertEqual(self.added("\n[]{#spot} <!-- not-a-rule: a link target -->\n"), [])

    def test_a_mark_without_a_reason_does_not_count(self):
        self.assert_one(self.added("\n# Reading <!-- not-a-rule: -->\n"), "page.qmd#reading is new")

    def test_a_new_group_needs_no_row_unless_it_has_its_own_text(self):
        child = "\n## Example <!-- not-a-rule: an example -->\n"
        self.assertEqual(self.added("\n# New group\n" + child), [])
        self.assert_one(self.added("\n# New rule\n\nGrade twice.\n" + child), "page.qmd#new-rule is new")

    def test_a_group_may_hold_a_comment_an_old_anchor_and_a_div(self):
        child = "\n## Example <!-- not-a-rule: an example -->\n"
        old_anchor = "\n<!-- Two rules. -->\n[]{#old} <!-- not-a-rule: a link target -->\n"
        div = "\n::: {.callout-note}\nA note.\n:::\n"
        self.assertEqual(self.added("\n# New group\n" + old_anchor + div + child), [])

    def test_a_section_that_holds_only_a_div_is_not_a_group(self):
        text = "\n# New rule\n\n::: {.callout-note}\nA note.\n:::\n\n# Next <!-- not-a-rule: links -->\n"
        self.assert_one(self.added(text), "page.qmd#new-rule is new")

    def test_an_anchor_that_another_chapter_already_has_is_still_new(self):
        found = messages({OTHER: "# First rule\n"}, base={})
        self.assert_one(found, "other.qmd#first-rule is new")

    def test_a_section_that_moved_to_another_chapter_needs_a_row(self):
        found = messages({PAGE: CHAPTER, OTHER: "# Old\n"}, base={PAGE: CHAPTER + "\n# Old\n"})
        self.assert_one(found, "other.qmd#old is new and has no row")

    def test_a_rule_that_moved_to_another_chapter_keeps_its_row(self):
        moved = {PART_FILE: "", OTHER: "# Name it (always) {#name-it}\n"}
        found = messages({**moved, check_rules.RULES: HEADER + FIRST + FOLDED}, base={})
        self.assert_one(found, "other.qmd#name-it is new and has no row")
        rules = HEADER + FIRST + FOLDED + NAMED.replace("page.qmd", "other.qmd")
        self.assertEqual(messages({**moved, check_rules.RULES: rules}, base={}), [])

    def test_a_deleted_row(self):
        self.assert_one(messages({check_rules.RULES: HEADER + FIRST + FOLDED}, base={}), "the row named is gone")

    def test_a_base_registry_with_other_columns_still_guards_its_rows(self):
        old = {check_rules.RULES: "id,chapter,anchor\n"
                                  "first,page.qmd,first-rule\n"
                                  "folded,page.qmd,folded-rule\n"
                                  "named,page.qmd,name-it\n"}
        self.assertEqual(messages(base=old), [])
        self.assert_one(messages({check_rules.RULES: HEADER + FIRST + FOLDED}, base=old), "the row named is gone")
        self.assert_one(messages({check_rules.RULES: RULES.replace("named,", "renamed,")}, base=old),
                        "the id of this row was named")

    def test_a_base_with_no_registry(self):
        self.assertEqual(messages(base={check_rules.RULES: None}), [])

    def test_a_base_registry_with_no_ids_stops_the_check(self):
        with self.assertRaisesRegex(SystemExit, "has no column id"):
            messages(base={check_rules.RULES: "rule,chapter,anchor\n"})

    def test_a_deleted_rule_may_lose_its_row(self):
        self.assertEqual(messages({PART_FILE: "", check_rules.RULES: HEADER + FIRST + FOLDED}, base={}), [])

    def test_text_that_stops_stating_a_rule_may_lose_its_row(self):
        for part in ["## Name it <!-- not-a-rule: now a note --> {#name-it}\n",
                     "## More\n\n[]{#name-it} <!-- not-a-rule: a link target -->\n",
                     "## Name it {#name-it}\n\n### More\n"]:
            base = {PART_FILE: PART + "\n## More\n\n### More\n"}
            self.assertEqual(messages({PART_FILE: part, check_rules.RULES: HEADER + FIRST + FOLDED}, base=base), [])

    def test_a_changed_id(self):
        self.assert_one(messages({check_rules.RULES: RULES.replace("named,", "renamed,")}, base={}),
                        "the id of this row was named")


class RunsInARepository(unittest.TestCase):
    """The script itself, in a small Git repository."""

    def setUp(self):
        self.root = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        (self.root / "tools").mkdir()
        shutil.copy(TOOL, self.root / "tools")
        for path, text in {**GUIDE, "chapters/intro.qmd": "# About\n"}.items():
            self.write(path, text)
        self.git("init", "-q")
        self.git("add", ".")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.com", "commit", "-qm", "Base")

    def write(self, path, text):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")

    def git(self, *arguments):
        subprocess.run(["git", *arguments], cwd=self.root, check=True)

    def run_check(self, base):
        return subprocess.run([sys.executable, "tools/check_rules.py", "--base", base], cwd=self.root,
                              capture_output=True, text=True)

    def test_an_unchanged_guide_passes(self):
        result = self.run_check("HEAD")
        self.assertEqual((result.returncode, result.stderr), (0, ""), result.stdout)
        self.assertIn("Read 3 sections in 1 chapters: 0 problem(s).", result.stdout)

    def test_an_old_section_with_no_row_passes(self):
        self.write(check_rules.RULES, HEADER + FIRST + FOLDED + NAMED)
        self.write(PAGE, CHAPTER + "\n# Old\n")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.com", "commit", "-qam", "Old")
        self.assertEqual(self.run_check("HEAD").returncode, 0)

    def test_a_new_section_fails_only_against_a_base(self):
        self.write(PAGE, CHAPTER + "\n# New rule\n")
        result = self.run_check("HEAD")
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"::error file={PAGE},line=", result.stdout)
        result = self.run_check("")
        self.assertEqual(result.returncode, 0)
        self.assertIn("were not checked", result.stdout)

    def test_a_deleted_row_fails(self):
        self.write(check_rules.RULES, HEADER + FIRST + FOLDED)
        self.assertEqual(self.run_check("HEAD").returncode, 1)

    def test_a_missing_base_says_so(self):
        result = self.run_check("origin/nope")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stderr.strip(), "error: git has no commit origin/nope; fetch it first")


if __name__ == "__main__":
    unittest.main()
