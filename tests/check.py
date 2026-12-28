"""Check collection coverage. Optionally score a blind run of the routing prompts."""

import re
import sys
from pathlib import Path

import yaml

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent
SKILLS = ROOT / "skills"
DUCK = SKILLS / "socratic-rubber-duck"


def read(path):
    return path.read_text(encoding="utf-8")


def numbered(path):
    rows = {}
    for line in read(path).splitlines():
        number, content = line.split(". ", 1)
        assert number.isdigit() and number not in rows and content.strip(), line
        rows[number] = content.strip()
    return rows


def check_catalog(index, catalog, guides):
    """Compare each catalog row with the companion routes in its guide."""
    sections = catalog.split("\n## ")[1:]
    assert len(sections) == len(guides) == 14, "Missing or extra outcome group"
    seen = set()
    count = 0
    for section in sections:
        title = section.splitlines()[0]
        link = re.search(r"\]\(skills/socratic-rubber-duck/(references/[^)]+)\)", section)
        assert link and link[1] in guides and link[1] not in seen, title
        path = link[1]
        seen.add(path)
        assert f"[{title}]({path})" in index, title
        header, *methods = guides[path].split("\n## ")
        assert header.splitlines()[0] == f"# {title}", path
        rows = [line for line in section.splitlines() if line.startswith("| [")]
        assert len(rows) == len(methods) > 0, path
        for row, method in zip(rows, methods):
            label, body = method.split("\n", 1)
            assert body.strip(), label
            ids = re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL.md\)", row)
            assert ids == re.findall(r"`([a-z0-9-]+)`", body), (path, label, ids)
            assert ids or "In the guide" in row, label
            count += 1
    return count


def check_collection():
    names = set()
    descriptions = set()
    readme = read(ROOT / "README.md")
    for path in sorted(SKILLS.glob("*/SKILL.md")):
        header, metadata, body = read(path).split("---", 2)
        assert not header and body.strip(), path
        fields = yaml.safe_load(metadata)
        name, description = fields["name"], fields["description"]
        assert name == path.parent.name and len(name) <= 64, path
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), path
        assert isinstance(description, str) and 0 < len(description.strip()) <= 1024, path
        assert description not in descriptions, path
        assert f"](skills/{name}/SKILL.md)" in readme, path
        descriptions.add(description)
        names.add(name)

    guide = read(DUCK / "SKILL.md")
    guides = {link: read(DUCK / link) for link in re.findall(r"\]\((references/[^)]+\.md)\)", guide)}
    guides.pop("references/working-notes.md")
    count = check_catalog(guide, read(ROOT / "METHODS.md"), guides)
    routes = set(re.findall(r"`([a-z0-9-]+)`", "\n".join(guides.values())))
    assert routes == names - {DUCK.name}, routes ^ (names - {DUCK.name})
    examples = read(ROOT / "EXAMPLES.md")
    assert set(re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL.md\)", examples)) == routes
    for path in [ROOT / "README.md", ROOT / "EXAMPLES.md", ROOT / "METHODS.md", TESTS / "README.md"]:
        for target in re.findall(r"\]\(([^)]+)\)", read(path)):
            if "://" not in target:
                assert (path.parent / target.split("#")[0]).exists(), (path, target)

    techniques = numbered(TESTS / "techniques.txt")
    key = numbered(TESTS / "technique-key.txt")
    assert techniques.keys() == key.keys()
    for value in key.values():
        group, method = value.split(" / ", 1)
        methods = guides[f"references/{group}.md"].splitlines()
        assert f"## {method}" in methods, value
    for path, guide_text in guides.items():
        for section in guide_text.split("\n## ")[1:]:
            title, body = section.split("\n", 1)
            if not re.search(r"`([a-z0-9-]+)`", body):
                case = f"{Path(path).stem} / {title}"
                assert case in key.values(), f"Missing technique case for {case}"

    prompts = numbered(TESTS / "prompts.txt")
    expected = numbered(TESTS / "expected.txt")
    assert prompts.keys() == expected.keys(), prompts.keys() ^ expected.keys()
    assert len(set(prompts.values())) == len(prompts), "Duplicate prompt"
    assert names == set(expected.values()), names ^ set(expected.values())
    print(f"{len(names)} skills, {len(routes)} companions, {len(guides)} groups, {count} catalog entries")
    print(f"{len(prompts)} routing cases, {len(techniques)} technique cases")
    return expected


if __name__ == "__main__":
    expected = check_collection()
    for filename in sys.argv[1:]:
        actual = numbered(Path(filename))
        assert actual.keys() == expected.keys(), actual.keys() ^ expected.keys()
        mismatches = [n for n in expected if actual[n] != expected[n]]
        for n in mismatches:
            print(f"{n}. Expected {expected[n]}, got {actual[n]}")
        if mismatches:
            sys.exit(f"{filename} had {len(mismatches)} mismatches")
        print(f"{filename} matched all {len(expected)} cases")
