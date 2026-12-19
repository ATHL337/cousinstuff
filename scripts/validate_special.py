#!/usr/bin/env python3
"""Enforce seven ordered optional enhancements on active CousinStuff recipes."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / "content" / "recipes"
HEADING = "## S.P.E.C.I.A.L. Enhancements"
ATTRIBUTES = ("Strength", "Perception", "Endurance", "Charisma",
              "Intelligence", "Agility", "Luck")

def validate(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return "missing YAML front matter"
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        return "unclosed YAML front matter"
    body = parts[1]
    headings = list(re.finditer(r"^##\s+S\.P\.E\.C\.I\.A\.L\. Enhancements[ \t]*$", body, re.M))
    if len(headings) != 1:
        return f"expected one {HEADING} heading; found {len(headings)}"
    rest = body[headings[0].end():]
    section = re.split(r"^#{1,2}[ \t]+", rest, maxsplit=1, flags=re.M)[0]
    lines = [line.strip() for line in section.splitlines() if line.strip()]
    if len(lines) != 7:
        return f"expected seven enhancement bullets; found {len(lines)}"
    for label, line in zip(ATTRIBUTES, lines):
        if not re.fullmatch(r"- \*\*" + label + r":\*\*\s+\S.*", line):
            return f"missing, out-of-order, or empty {label} bullet"
    return None

def main():
    paths = sorted(p for p in ROOT.rglob("*.md")
                   if "archive" not in p.relative_to(ROOT).parts
                   and p.name not in {"_index.md"})
    if not paths:
        raise SystemExit("No active recipe Markdown files found")
    failures = [(p, error) for p in paths if (error := validate(p))]
    for path, error in failures:
        print(f"{path.relative_to(ROOT)}: {error}")
    if failures:
        raise SystemExit(f"S.P.E.C.I.A.L.: {len(failures)} of {len(paths)} recipes failed")
    print(f"S.P.E.C.I.A.L.: {len(paths)}/{len(paths)} active recipes passed")

if __name__ == "__main__":
    main()
