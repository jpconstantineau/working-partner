"""Exercise catalog validation against broken in-memory copies."""

import re
import unittest

from check import DUCK, ROOT, check_catalog, read


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.index = read(DUCK / "SKILL.md")
        self.catalog = read(ROOT / "METHODS.md")
        self.guides = {
            f"references/{path.name}": read(path)
            for path in (DUCK / "references").glob("*.md")
            if path.name != "working-notes.md"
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


if __name__ == "__main__":
    unittest.main()
