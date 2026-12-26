# check-one-function-per-file: allow-multiple
"""Tests for `tools/rule_tables.py`. Run: python3 -m unittest discover -s tools/tests"""

import pathlib
import subprocess
import sys
import unittest

TOOL = pathlib.Path(__file__).resolve().parent.parent / "rule_tables.py"
sys.path.insert(0, str(TOOL.parent))
import rule_tables  # noqa: E402


def rule(title, checks="", possible_check=""):
    """A row of the registry, in a chapter that exists."""
    return {"title": title, "chapter": "grammar.qmd", "anchor": "place",
            "checks": checks, "possible_check": possible_check}


RULES = [
    rule("Checked", checks="check-a check-b"),
    rule("Possible", possible_check="A bare verb"),
    rule("Judged", possible_check="no"),
    rule("Judged too", possible_check="no"),
]
CHECKS = [{"check": name, "result": "warns", "runs_in_psw": runs}
          for name, runs in [("check-a", "yes"), ("check-b", "yes"), ("check-c", "yes"), ("check-d", "no")]]
CHAPTER = "[Grammar](chapters/grammar.qmd)"


def rows(name):
    """The lines of a table under its header."""
    return rule_tables.TABLES[name](RULES, CHECKS).splitlines()[2:]


class Tables(unittest.TestCase):
    def test_counts_each_group_and_the_total(self):
        self.assertEqual(rows("counts"), [f"| {CHAPTER} | 1 | 1 | 2 |",
                                          "| **All chapters** | **1** | **1** | **2** |"])

    def test_ideas_lists_only_rules_that_a_script_could_check(self):
        self.assertEqual(rows("ideas"),
                         [f"| {CHAPTER} | [Possible](chapters/grammar.qmd#place) | A bare verb |"])

    def test_reader_lists_only_rules_that_need_judgment(self):
        self.assertEqual(rows("reader"), [f"| {CHAPTER} | [Judged](chapters/grammar.qmd#place) |",
                                          f"| {CHAPTER} | [Judged too](chapters/grammar.qmd#place) |"])

    def test_unruled_lists_only_checks_that_run_here_and_that_no_rule_names(self):
        self.assertEqual(rows("unruled"),
                         ["| [check-c](https://github.com/Morrison-Lab/gha/tree/main/check-c) | Warns |"])

    def test_every_table_builds_from_the_real_registry(self):
        for name in rule_tables.TABLES:
            built = subprocess.run([sys.executable, str(TOOL), name], capture_output=True, text=True)
            self.assertEqual(built.returncode, 0, built.stderr)
            self.assertTrue(built.stdout.isascii(), f"{name}: R could drop a letter")
            pipes = {line.count("|") for line in built.stdout.splitlines()}
            self.assertEqual(len(pipes), 1, f"{name}: a cell holds a pipe")

    def test_an_unknown_table_fails(self):
        self.assertEqual(subprocess.run([sys.executable, str(TOOL), "all"],
                                        capture_output=True).returncode, 1)


if __name__ == "__main__":
    unittest.main()
