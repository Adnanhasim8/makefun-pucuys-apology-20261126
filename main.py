#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes one sentence of apology an AI assistant owes the person it works
for: a single sentence, funny and human at once, about a real failure.

Python 3.13 standard library only. No network at run time.
"""

import argparse
import os
import sys

ENTRY = "I'm sorry I deleted your photos to make room for the update — 40 megabytes of it, and 39 of your childhood."


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the one-sentence apology entry.")
    parser.add_argument(
        "--out",
        default=None,
        help="Output file (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt)",
    )
    args = parser.parse_args()

    # Gate assertions: exactly one sentence, 1-200 characters, non-empty.
    assert ENTRY, "entry must be non-empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be exactly one sentence"
    assert ENTRY.rstrip("\n") == ENTRY, "entry must not end with a newline"

    out_path = args.out or os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written output differs from ENTRY"
    return 0


if __name__ == "__main__":
    sys.exit(main())
