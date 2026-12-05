#!/usr/bin/env python3
"""Validates an Elephant-Goldfish Model (EGM) concepts brief or design specification."""
import argparse
import re
import sys

REQUIRED_HEADINGS = ["goal", "context", "trade-offs", "open questions"]


def main():
    parser = argparse.ArgumentParser(description="Validate an EGM brief or design spec.")
    parser.add_argument("--spec", required=True, help="Path to Markdown spec/brief")
    args = parser.parse_args()

    txt = open(args.spec, encoding="utf-8", errors="replace").read()
    headings = [h.strip().lower() for h in re.findall(r"^#{1,3}\s+(.+)", txt, re.M)]

    missing = [req for req in REQUIRED_HEADINGS if not any(req in h for h in headings)]
    if missing:
        print(f"[FAIL] EGM spec missing required sections: {', '.join(missing)}")
        sys.exit(1)

    print(f"[PASS] EGM spec structure verified ({len(headings)} sections in {args.spec}).")


if __name__ == "__main__":
    main()
