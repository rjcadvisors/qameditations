#!/usr/bin/env python3
"""ricklint: flag house-style violations in a text or markdown draft.

Usage:
  python ricklint.py draft.txt
  python ricklint.py --formal letter.txt    (also flags ellipses)
  python ricklint.py --essay essay.md       (qameditations: no BLUF / FAQ blocks)

Exit code: 0 clean, 1 findings, 2 file could not be read.
"""
import argparse
import re
import sys

# (name, pattern, advice). Add a line here when a new flaw shows up twice.
RULES = [
    ("em-dash", r"\u2014|(?<=\w) ?-- ?(?=\w)", "use a comma or ellipses"),
    ("epistemological", r"\bepistemolog\w*", "say 'how we know', evidence, or basis"),
    ("quietly-silently", r"\b(?:quietly|silently)\b", "cut it, or say what actually happened"),
    ("friction", r"\bfriction\w*", "name the actual obstacle or disagreement"),
]
FORMAL = [("ellipsis", r"\.{3,}|\u2026", "use standard punctuation")]
ESSAY = [("bluf-faq", r"^\W*(?:BLUF|TL;?DR|FAQs?\b|Bottom line up front|Frequently asked)",
          "no BLUF or FAQ blocks in essays")]


def lint(text, rules):
    for number, line in enumerate(text.splitlines(), 1):
        for name, pattern, advice in rules:
            for match in re.finditer(pattern, line, re.IGNORECASE):
                yield number, match.start() + 1, name, match.group(), advice


def main():
    parser = argparse.ArgumentParser(description="House-style linter")
    parser.add_argument("files", nargs="+")
    parser.add_argument("--formal", action="store_true")
    parser.add_argument("--essay", action="store_true")
    args = parser.parse_args()
    rules = RULES + (FORMAL if args.formal else []) + (ESSAY if args.essay else [])

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")  # Windows consoles

    total, failed = 0, False
    for path in args.files:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                text = handle.read()
        except (OSError, UnicodeDecodeError) as error:
            print(f"{path}: cannot read ({error})")
            failed = True
            continue
        for line, column, name, found, advice in lint(text, rules):
            print(f"{path}:{line}:{column} [{name}] '{found.strip()}' -> {advice}")
            total += 1

    print(f"{total} finding(s)")
    sys.exit(2 if failed else 1 if total else 0)


if __name__ == "__main__":
    main()
