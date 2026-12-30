"""Exercise catalog and documentation validation on isolated examples."""

import re
import shutil
import tempfile
import unittest
from pathlib import Path

from check import (
    DUCK, ROOT, SUPPORT_GUIDES, check_catalog, check_contrasts, check_conversations,
    check_documentation, check_productivity, check_standalone, read,
)


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.index = read(DUCK / "SKILL.md")
        self.catalog = read(ROOT / "METHODS.md")
        self.guides = {
            f"references/{path.name}": read(path)
            for path in (DUCK / "references").glob("*.md")
            if path.name not in SUPPORT_GUIDES
        }
        check_catalog(self.index, self.catalog, self.guides)

    def test_swapping_two_companions_breaks_routing_even_when_coverage_matches(self):
        path = "references/productivity.md"
        before = self.guides[path]
        swap = {"gtd-capture": "gtd-mind-sweep", "gtd-mind-sweep": "gtd-capture"}
        self.guides[path] = re.sub(r"gtd-capture|gtd-mind-sweep", lambda m: swap[m[0]], before)
        with self.assertRaises(AssertionError):
            check_catalog(self.index, self.catalog, self.guides)

    def test_missing_short_technique(self):
        path = "references/framing.md"
        start = self.guides[path].index("## Why–How Laddering")
        end = self.guides[path].index("## ", start + 3)
        self.guides[path] = self.guides[path][:start] + self.guides[path][end:]
        with self.assertRaises(AssertionError):
            check_catalog(self.index, self.catalog, self.guides)

    def test_missing_outcome_link(self):
        broken = self.index.replace("references/learning.md", "references/reflection.md")
        with self.assertRaises(AssertionError):
            check_catalog(broken, self.catalog, self.guides)

    def test_change_route_needs_more_than_a_companion_name(self):
        path = "references/change-management.md"
        self.guides[path] = re.sub(
            r"## ADKAR\n.*?(?=\n## )", "## ADKAR\n\n`adkar` —\n",
            self.guides[path], flags=re.S,
        )
        with self.assertRaisesRegex(AssertionError, "Missing standalone guidance for ADKAR"):
            check_catalog(self.index, self.catalog, self.guides)

    def test_change_guide_is_reachable_from_project_and_coaching_guides(self):
        with tempfile.TemporaryDirectory() as folder:
            duck = shutil.copytree(DUCK, Path(folder) / DUCK.name)
            check_standalone(duck)
            for name in ("action", "risk", "relationships", "communication", "reflection"):
                with self.subTest(guide=name):
                    self.assertIn("](change-management.md", read(duck / "references" / f"{name}.md"))

    def test_management_guide_is_available_to_a_duck_installed_alone(self):
        with tempfile.TemporaryDirectory() as folder:
            duck = shutil.copytree(DUCK, Path(folder) / DUCK.name)
            check_standalone(duck)
            for name in ("action", "change-management", "communication", "decisions",
                         "judgment", "learning",
                         "relationships", "reflection", "working-notes"):
                with self.subTest(guide=name):
                    page = read(duck / "references" / f"{name}.md")
                    self.assertIn("](people-management.md#", page)

    def test_management_companions_work_as_separate_installs(self):
        guide = self.guides["references/people-management.md"]
        names = re.findall(r"`([a-z0-9-]+)`", guide)
        self.assertEqual(len(set(names)), 16)
        for name in names:
            with self.subTest(skill=name), tempfile.TemporaryDirectory() as folder:
                skill = shutil.copytree(DUCK.parent / name, Path(folder) / name)
                self.assertTrue((skill / "SKILL.md").is_file())
                check_standalone(skill)

    def test_management_guide_distinguishes_diagnosis_and_improvement(self):
        path = "references/people-management.md"
        self.guides[path] = self.guides[path].replace(
            "`performance-diagnosis`", "`performance-management`"
        )
        with self.assertRaisesRegex(AssertionError, "Performance diagnosis"):
            check_catalog(self.index, self.catalog, self.guides)

    def test_productivity_indexes(self):
        goals = read(DUCK / "references/user-goals.md")
        practices = read(DUCK / "references/method-crosswalk.md")
        check_productivity(goals, practices, self.guides)
        for defect, changed_goals, changed_practices in [
            ("unknown goal", goals, practices.replace("C01", "C90", 1)),
            ("missing goal", goals.replace("X04", "X05"), practices),
            ("duplicate practice", goals, practices.replace("gtd.mind-sweep", "gtd.capture-inbox")),
            ("missing practice", goals, practices.replace("| `gtd.capture-inbox`", "")),
            ("wrong route", goals, practices.replace("gtd-workflow", "gtd-mind-sweep", 1)),
        ]:
            with self.subTest(defect), self.assertRaises(AssertionError):
                check_productivity(changed_goals, changed_practices, self.guides)


class ConversationTests(unittest.TestCase):
    def test_new_group_needs_contrast_and_key(self):
        with self.assertRaisesRegex(AssertionError, "Missing or extra contrast"):
            check_contrasts("1. First", "order are `AB`", 2)
        with self.assertRaisesRegex(AssertionError, "Incomplete contrast key"):
            check_contrasts("1. First\n2. Second", "order are `A`", 2)

    def test_missing_turn(self):
        with self.assertRaises(AssertionError):
            check_conversations("## A. Test\n1. Start\n3. Skip", "| A | Check |")

    def test_unreviewed_case(self):
        with self.assertRaises(AssertionError):
            check_conversations("## A. Test\n1. Start", "| B | Check |")

    def test_empty_follow_up(self):
        with self.assertRaisesRegex(AssertionError, "Empty turn"):
            check_conversations("## A. Test\n1. Start\n2. ", "| A | Check |")

    def test_duplicate_case_even_with_matching_review_rows(self):
        with self.assertRaises(AssertionError):
            check_conversations("## A. Test\n1. Start\n## A. Copy\n1. Start",
                                "| A | Check |\n| A | Check |")

    def test_standalone_guide_cannot_depend_on_another_install(self):
        with tempfile.TemporaryDirectory() as folder:
            duck = Path(folder) / "duck"
            duck.mkdir()
            (Path(folder) / "companion.md").touch()
            (duck / "SKILL.md").write_text("[Missing alone](../companion.md)")
            with self.assertRaisesRegex(AssertionError, "companion.md"):
                check_standalone(duck)


class DocumentationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.finder = self.root / "docs/how-to/choose-a-skill.md"
        self.finder.parent.mkdir(parents=True)
        (self.root / "tests").mkdir()
        (self.root / "README.md").write_text(
            "[Find](docs/how-to/choose-a-skill.md) [Help](CONTRIBUTING.md) [Tests](tests/README.md)"
        )
        (self.root / "CONTRIBUTING.md").write_text("```markdown\n[Example](proposed.md)\n```")
        (self.root / "tests/README.md").touch()
        (self.root / "EXAMPLES.md").write_text("### [Help](README.md)")
        (self.root / "METHODS.md").write_text("## Help")
        self.finder.write_text("[Help](../../METHODS.md#help) [Try](../../EXAMPLES.md#help)")
        check_documentation(self.root)

    def test_missing_anchor(self):
        (self.root / "EXAMPLES.md").write_text("### Renamed")
        with self.assertRaisesRegex(AssertionError, "EXAMPLES.md#help"):
            check_documentation(self.root)

    def test_unreachable_page(self):
        (self.root / "docs/orphan.md").touch()
        with self.assertRaisesRegex(AssertionError, "orphan.md"):
            check_documentation(self.root)

    def test_missing_outcome_in_finder(self):
        (self.root / "METHODS.md").write_text("## Help\n\n## Learning")
        with self.assertRaisesRegex(AssertionError, "Learning"):
            check_documentation(self.root)


if __name__ == "__main__":
    unittest.main()
