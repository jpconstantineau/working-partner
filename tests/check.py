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
    for link in re.findall(r"\]\((references/[^)]+\.md)\)", guide):
        guide += "\n" + read(DUCK / link)
    routes = set(re.findall(r"`([a-z0-9-]+)`", guide))
    assert routes == names - {DUCK.name}, routes ^ (names - {DUCK.name})

    prompts = numbered(TESTS / "prompts.txt")
    expected = numbered(TESTS / "expected.txt")
    assert prompts.keys() == expected.keys(), prompts.keys() ^ expected.keys()
    assert len(set(prompts.values())) == len(prompts), "Duplicate prompt"
    assert names == set(expected.values()), names ^ set(expected.values())
    print(f"{len(names)} skills, {len(routes)} Duck routes, {len(prompts)} cases")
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
