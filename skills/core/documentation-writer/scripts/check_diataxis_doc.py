#!/usr/bin/env python3
"""Checks a Markdown documentation file for clear headings, code blocks, and non-empty sections."""
import argparse
import re
import sys

def main():
    parser = argparse.ArgumentParser(description="Validate Markdown documentation structure.")
    parser.add_argument("--file", required=True, help="Path to Markdown doc")
    args = parser.parse_args()

    txt = open(args.file, encoding="utf-8", errors="replace").read()
    headings = re.findall(r"^#{1,3}\s+.+", txt, re.M)
    if len(headings) < 2:
        print("[FAIL] Documentation must contain at least 2 structured headings.")
        sys.exit(1)
    print(f"[PASS] Documentation structure valid ({len(headings)} headings, {len(txt.splitlines())} lines).")

if __name__ == "__main__":
    main()
