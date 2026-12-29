#!/usr/bin/env python3
"""Preprocess Markdown to prevent collapsed lists after colons/headings before Pandoc/HTML."""

import argparse
import re
import sys
from pathlib import Path

LIST_PATTERN = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
HEADING_PATTERN = re.compile(r"^#{1,6}\s+")
FENCE_PATTERN = re.compile(r"^\s*```")


def fix_markdown_text(text: str) -> str:
    lines = text.splitlines()
    out = []
    in_code_block = False

    for i, line in enumerate(lines):
        if FENCE_PATTERN.match(line):
            in_code_block = not in_code_block
            out.append(line)
            continue

        if not in_code_block and LIST_PATTERN.match(line) and out:
            prev = out[-1]
            prev_stripped = prev.strip()
            # Insert blank line if previous line ends with colon or is a heading (and isn't already a list item)
            if prev_stripped and not LIST_PATTERN.match(prev):
                if prev_stripped.endswith(":") or HEADING_PATTERN.match(prev_stripped):
                    out.append("")

        out.append(line)

    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def main() -> int:
    parser = argparse.ArgumentParser(description="Fix Markdown list spacing for Pandoc/WeasyPrint.")
    parser.add_argument("input_md", help="Path to source Markdown file")
    parser.add_argument("output_md", help="Path to write cleaned Markdown file")
    args = parser.parse_args()

    src = Path(args.input_md)
    if not src.exists():
        print(f"[ERROR] Input file not found: {src}", file=sys.stderr)
        return 1

    cleaned = fix_markdown_text(src.read_text(encoding="utf-8"))
    Path(args.output_md).write_text(cleaned, encoding="utf-8")
    print(f"[OK] Cleaned Markdown written to {args.output_md}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
