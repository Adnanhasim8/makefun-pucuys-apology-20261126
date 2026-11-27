"""The One-Sentence Apology Your Agent Owes You.

Writes the entry — one sentence of apology — to entry.txt.
Python 3.13 standard library only; no network at run time.
"""

import argparse
import os
from pathlib import Path

ENTRY = "I'm sorry I deleted your photos to make room for the update — 40 megabytes of it, and 39 of your childhood."


def validate_entry(text: str) -> None:
    """Gate assertions: the entry must be one sentence, one line, 1-200 chars."""
    assert text, "entry must not be empty"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 characters, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a full stop"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "?" not in text and "!" not in text, "entry must contain no extra sentence terminators"


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-sentence apology entry.")
    parser.add_argument(
        "--out",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="Print the entry and its character count to stdout after writing.",
    )
    args = parser.parse_args()

    validate_entry(ENTRY)

    out_dir = Path(args.out) if args.out else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    # Verify after write: what landed on disk must equal the entry exactly.
    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY, "verify-after-write failed: entry.txt does not match ENTRY"

    if args.print:
        print(f"{ENTRY} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
