#!/usr/bin/env python3
"""Audits a repository CLAUDE.md / GEMINI.md / AGENTS.md for bloat, generic fluff, and personal paths."""
import argparse
import os
import re
import sys

FLUFF_PATTERNS = [
    r"provide helpful error messages",
    r"write unit tests for all",
    r"never include sensitive information",
    r"follow best practices",
]


def main():
    parser = argparse.ArgumentParser(description="Audit a CLAUDE.md / GEMINI.md / AGENTS.md file.")
    parser.add_argument("--file", required=True, help="Path to instruction markdown file")
    args = parser.parse_args()

    if not os.path.isfile(args.file):
        print(f"[FAIL] File not found: {args.file}")
        sys.exit(1)

    txt = open(args.file, encoding="utf-8", errors="replace").read()
    size_kb = len(txt.encode("utf-8")) / 1024
    issues = []

    if size_kb > 15.0:
        issues.append(f"File size {size_kb:.2f} KB exceeds 15.0 KB lean instruction budget.")
    if "```" not in txt:
        issues.append("No fenced command blocks found (include build, lint, and single-test commands).")
    if re.search(r"C:[\\/]Users[\\/][A-Za-z0-9_.-]+|/Users/[A-Za-z0-9_.-]+", txt):
        issues.append("Hardcoded personal user path detected; use repo-relative or ~/ paths.")

    for pat in FLUFF_PATTERNS:
        if re.search(pat, txt, re.I):
            issues.append(f"Generic fluff phrase detected: '{pat}'. Keep instructions repo-specific.")

    if issues:
        for i in issues:
            print(f"[FAIL] {i}")
        sys.exit(1)
    print(f"[PASS] Instruction file clean ({size_kb:.2f} KB, 0 fluff hits, 0 personal paths).")


if __name__ == "__main__":
    main()
