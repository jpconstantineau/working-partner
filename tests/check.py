"""Check collection coverage. Optionally score a blind run of the routing prompts."""

import re
import sys
from pathlib import Path

import yaml

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent
SKILLS = ROOT / "skills"
DUCK = SKILLS / "socratic-rubber-duck"
SUPPORT_GUIDES = {
    "working-notes.md", "productivity-routing.md", "commitment-states.md",
    "review-and-renewal.md", "user-goals.md", "method-crosswalk.md",
}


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
    assert len(sections) == len(guides) == 17, "Missing or extra outcome group"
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
            fallback = re.sub(r"`[a-z0-9-]+`", "", body)
            assert re.search(r"\w", fallback), f"Missing standalone guidance for {label}"
            ids = re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL.md\)", row)
            assert ids == re.findall(r"`([a-z0-9-]+)`", body), (path, label, ids)
            assert ids or "In the guide" in row, label
            count += 1
    return count


def prose(text):
    """Skip fenced examples such as the proposed links in CONTRIBUTING.md."""
    return re.sub(r"^`{3}[^\n]*\n.*?^`{3}\s*$", "", text, flags=re.M | re.S)


def heading_id(title):
    """GitHub-style fragments for the plain and linked headings used here."""
    label = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title)
    return re.sub(r"[^\w -]", "", label.lower()).replace(" ", "-")


def local_links(root, path, text):
    """Yield validated local targets within the installed tree."""
    for link in re.findall(r"\]\(([^)]+)\)", prose(text)):
        if "://" in link:
            continue
        file, _, fragment = link.partition("#")
        target = (path.parent / file).resolve() if file else path
        assert target.is_relative_to(root) and target.exists(), (path, link)
        if fragment:
            titles = re.findall(r"^#{1,6} (.+)$", prose(read(target)), re.M)
            assert fragment in {heading_id(t) for t in titles}, (path, link)
        yield target


def check_standalone(duck):
    """Bundled instructions must also work when no companions are present."""
    duck = duck.resolve()
    for page in duck.rglob("*.md"):
        for target in local_links(duck, page, read(page)):
            assert target.is_file(), (page, target)


def check_contrasts(script, review, group_count):
    """Each outcome group needs a numbered choice and an answer in the review."""
    numbers = [int(n) for n in re.findall(r"^(\d+)\. ", script, re.M)]
    assert numbers == list(range(1, group_count + 1)), "Missing or extra contrast"
    answers = re.search(r"order are `([AB]+)`", review)
    assert answers and len(answers[1]) == group_count, "Incomplete contrast key"


def check_conversations(script, criteria):
    """Each script needs ordered turns and one matching review row per case."""
    parts = re.split(r"^## ([A-Z]{1,2})\. ", script, flags=re.M)
    letters = parts[1::2]
    rows = re.findall(r"^\| ([A-Z]{1,2}) \| .+ \|$", criteria, re.M)
    assert letters and len(letters) == len(set(letters)) and letters == rows, (letters, rows)
    for letter, body in zip(letters, parts[2::2]):
        prompts = re.findall(r"^(\d+)\.(.*)$", body, re.M)
        assert all(text.strip() for _, text in prompts), (letter, "Empty turn")
        assert all(text.startswith(" ") for _, text in prompts), (letter, "Missing space")
        turns = [int(n) for n, _ in prompts]
        assert turns and turns == list(range(1, len(turns) + 1)), (letter, turns)


def check_productivity(goals, crosswalk, guides):
    """Validate the pinned goal set, practice coverage and each standalone route."""
    sections = {}
    for path, text in guides.items():
        for section in text.split("\n## ")[1:]:
            heading, body = section.split("\n", 1)
            sections[f"{Path(path).name}#{heading_id(heading)}"] = body

    def rows(text, width):
        seen = set()
        for line in text.splitlines():
            if not line.startswith("| `"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            assert len(cells) == width and all(cells), line
            key = cells[0].strip("`")
            assert key not in seen, f"Duplicate ID {key}"
            seen.add(key)
            match = re.fullmatch(r"\[`([a-z0-9-]+)`\]\(([^)]+)\)", cells[-1])
            assert match and f"`{match[1]}`" in sections.get(match[2], ""), line
            yield key, cells

    counts = {"D": 6, "C": 4, "CL": 8, "O": 7, "P": 9, "E": 6, "R": 8, "X": 4}
    expected = {f"{phase}{i:02}" for phase, n in counts.items() for i in range(1, n + 1)}
    actual = {key for key, _ in rows(goals, 3)}
    assert actual == expected, actual ^ expected
    practices = dict(rows(crosswalk, 4))
    assert len(practices) == 156, len(practices)
    covered = set()
    for key, cells in practices.items():
        assert re.fullmatch(r"[a-z0-9-]+\.[a-z0-9-]+", key), key
        covered.update(cells[2].split(", "))
    assert covered == actual, covered ^ actual


def check_documentation(root):
    """Check local links, navigation from the README and outcome coverage."""
    root = root.resolve()
    pages = {
        root / name for name in
        ("README.md", "METHODS.md", "EXAMPLES.md", "CONTRIBUTING.md", "tests/README.md")
    }
    pages.update((root / "docs").rglob("*.md"))
    texts = {path: prose(read(path)) for path in pages}
    visited = set()
    pending = [root / "README.md"]
    while pending:
        path = pending.pop()
        if path in visited:
            continue
        visited.add(path)
        for target in local_links(root, path, texts[path]):
            if target in pages:
                pending.append(target)
    assert pages == visited, f"Unreachable from README: {pages - visited}"

    finder = texts[root / "docs/how-to/choose-a-skill.md"]
    for title in re.findall(r"^## (.+)$", texts[root / "METHODS.md"], re.M):
        for page in ("EXAMPLES.md", "METHODS.md"):
            assert f"](../../{page}#{heading_id(title)})" in finder, (title, page)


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
    support = {name: guides.pop(f"references/{name}") for name in SUPPORT_GUIDES}
    check_productivity(support["user-goals.md"], support["method-crosswalk.md"], guides)
    count = check_catalog(guide, read(ROOT / "METHODS.md"), guides)
    routes = set(re.findall(r"`([a-z0-9-]+)`", "\n".join(guides.values())))
    assert routes == names - {DUCK.name}, routes ^ (names - {DUCK.name})
    examples = read(ROOT / "EXAMPLES.md")
    assert set(re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL.md\)", examples)) == routes
    check_documentation(ROOT)
    check_standalone(DUCK)
    review = prose(read(TESTS / "README.md"))
    check_contrasts(read(TESTS / "contrasts.md"), review, len(guides))
    for script, heading in [
        ("conversations.md", "### Checks for each conversation"),
        ("working-together.md", "### Working together and making choices"),
        ("adaptive-conversations.md", "### Adapting the conversation"),
        ("productivity-conversations.md", "### Productivity conversations"),
        ("change-conversations.md", "### Leading change and adoption"),
        ("people-management.md", "### People management and leadership"),
    ]:
        criteria = review.split(heading + "\n", 1)[1].split("\n##", 1)[0]
        path = TESTS / script
        text = read(path)
        check_conversations(text, criteria)
        anchor = heading_id(heading.removeprefix("### "))
        assert f"](README.md#{anchor})" in text, f"Check the review link in {script}"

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
