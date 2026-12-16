"""Funniest one-line late excuse.

Writes a single-line excuse to the output directory and echoes it to
stdout, so the kit can collect the entry from either place.
"""

import os
import sys

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

# The entry itself: one line, no trailing newline inside the string.
ENTRY = "Sorry I'm late — my alarm went off, I hit snooze, and then we negotiated. I lost."

# A one-line excuse must fit on a single line; keep the cap explicit so a
# future edit cannot silently break the format.
MAX_ENTRY_LENGTH = 140

# Where the entry file goes when the kit does not tell us otherwise.
DEFAULT_OUTPUT_DIR = "/output"

# Name of the file the kit reads.
ENTRY_FILENAME = "entry.txt"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def validate_entry(entry):
    """Return an error message if the entry breaks the format, else None."""
    if "\n" in entry:
        return "error: entry must be a single line"
    if len(entry) > MAX_ENTRY_LENGTH:
        return "error: entry exceeds the length limit"
    return None


def resolve_output_dir():
    """Pick the output directory, honouring the kit's environment override."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def write_entry(entry, out_dir):
    """Write the entry (plus a trailing newline) into the output directory."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    return path


# ---------------------------------------------------------------------------
# Main flow
# ---------------------------------------------------------------------------

def main():
    """Validate the entry, write it out, and echo it to stdout."""
    error = validate_entry(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    write_entry(ENTRY, resolve_output_dir())
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
