"""Check user data in final edited-notes.md sessions, independently of agent prose."""

import argparse
from pathlib import Path
import re


def user_blocks():
    script = Path(__file__).with_name("edited-notes.md").read_text(encoding="utf-8")
    sections = re.split(r"^## ([A-E])\. ", script, flags=re.MULTILINE)
    return {
        case: re.findall(r"```markdown\n(.*?)\n```", section, flags=re.DOTALL)
        for case, section in zip(sections[1::2], sections[2::2])
    }


def check(root):
    blocks = user_blocks()
    errors = []

    def verify(path, keep, removed=()):
        note = (root / path).read_text(encoding="utf-8-sig")
        for text in keep:
            if note.count(text) != 1:
                errors.append(f"{path} expected one intact copy of {text.splitlines()[0]!r}")
        for text in removed:
            if text.casefold() in note.casefold():
                errors.append(f"{path} restored deleted text {text!r}")

    calls, terms = blocks["A"]
    verify("A/fair.md", [calls.replace("[ ] Ask", "[x] Ask"), terms])
    verify("B/zine.md", [blocks["B"][1]], ["Rowan", "personal scheduling conflict", "Ink & rain"])
    verify("C/pass.md", [blocks["C"][1]], ["700×28", "café lock key"])

    club, journal = blocks["D"]
    metadata = club.split("\n\n", 1)[0]
    call_log = club.split("## Calls\n", 1)[1]
    verify("D/club.md", [metadata, "<!-- room-link: 7a -->", call_log, journal])

    podcast, corrections = blocks["E"]
    entry = podcast.split("## Guest update I copied here\n", 1)[1].split("\n", 1)[0]
    verify("E/pod.md", [entry, corrections])
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Scratch directory containing A through E")
    failures = check(parser.parse_args().root)
    if failures:
        raise SystemExit("\n".join(failures))
    print("User edits preserved across all five final notes. Review reasoning separately.")
