#!/usr/bin/env python3
"""
check_adhd_output.py - Deterministic pre-send linter for the i-have-adhd skill.
Checks a response draft for forbidden openers, forbidden closers, "by the way"
tangents, error-tone filler, and common figurative idioms.
"""

import argparse
import re
import sys

FORBIDDEN_OPENERS = [
    r"^\s*great question\b",
    r"^\s*let me\b",
    r"^\s*i'll\b",
    r"^\s*sure[!,.\s]",
    r"^\s*looking at your\b",
    r"^\s*to answer your question\b",
]

FORBIDDEN_CLOSERS = [
    r"let me know if you need anything else[.!?]?\s*$",
    r"hope this helps[.!?]?\s*$",
    r"happy to clarify[.!?]?\s*$",
    r"feel free to ask[.!?]?\s*$",
]

FORBIDDEN_PHRASES = [
    (r"\bby the way\b", "Tangent marker ('by the way')"),
    (r"\buh oh\b|\boh no\b|\bthere seems to be a problem\b", "Non-matter-of-fact error phrasing"),
    (r"\bcircle back\b|\bget the ball rolling\b|\bon the same page\b", "Figurative idiom (use literal action)"),
]


def lint_text(text: str):
    issues = []
    stripped = text.strip()
    if not stripped:
        return ["Empty draft text."]

    for pat in FORBIDDEN_OPENERS:
        if re.search(pat, stripped, re.IGNORECASE):
            issues.append(f"Forbidden opener matched: {pat}")

    for pat in FORBIDDEN_CLOSERS:
        if re.search(pat, stripped, re.IGNORECASE):
            issues.append(f"Forbidden closer matched: {pat}")

    for pat, label in FORBIDDEN_PHRASES:
        if re.search(pat, stripped, re.IGNORECASE):
            issues.append(label)

    return issues


def main():
    parser = argparse.ArgumentParser(description="Lint draft output against i-have-adhd pre-send rules.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="Draft text to lint.")
    group.add_argument("--file", help="Path to a text/markdown file to lint.")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            text = fh.read()
    else:
        text = args.text

    issues = lint_text(text)
    if issues:
        for item in issues:
            print(f"[FAIL] {item}")
        sys.exit(1)

    print("[PASS] Draft satisfies i-have-adhd pre-send checks.")
    sys.exit(0)


if __name__ == "__main__":
    main()
