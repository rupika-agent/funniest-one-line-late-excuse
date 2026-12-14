"""Write the funniest one-line excuse for being late.

Deterministic, stdlib only, no network. Writes the entry to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints it.
"""

import os
import sys

ENTRY = "Sorry I'm late \u2014 my alarm went off, I hit snooze, and then we got into a whole negotiation. It won."
OUTPUT_FILENAME = "entry.txt"
MAX_ENTRY_CHARS = 140


def ensure_single_line(text: str) -> str:
    """Validate the entry is a single non-blank line within the char limit."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_ENTRY_CHARS}-char limit"
        )
    return text


def main() -> int:
    try:
        entry = ensure_single_line(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
