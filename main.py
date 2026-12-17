#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

A tiny, dependency-free entry generator for a one-line comedy bounty.

The brief asks for the funniest possible excuse for eating the last
Christmas cookie, delivered in a single line of at most 120 characters,
in plain, family-friendly English with no brands and no links.

Craft notes
-----------
* The excuse has to work before it can be funny, so the line gives the
  cookie a motive of its own: it did not want to be left alone.
* The speaker stays almost innocent -- merely the person who opened
  the door -- which keeps the blame playful instead of greedy.
* The joke lands on the first read: a cookie jumping, a mouth as a
  doorway, and a very polite accomplice.
* At 98 characters the line is comfortably inside the 120-character
  limit, leaving the timing tight and the punchline uncluttered.

Behaviour
---------
Running this module writes exactly one line (plus a trailing newline)
to ``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable.  If ``OUTPUT_DIR`` is not set, the current
working directory is used.  The output is fully deterministic: every
run produces byte-identical content.

Only the Python standard library is used.
"""

import os
from pathlib import Path

# The entry itself: one line, 98 characters, no brands, no links.
ENTRY = (
    "The last Christmas cookie jumped into my mouth to escape "
    "being left alone; I just opened the door."
)

MAX_CHARACTERS = 120


def validate(entry: str) -> str:
    """Return ``entry`` unchanged, or raise if it breaks the brief.

    The checks mirror the bounty rules: a single non-empty line of at
    most 120 characters, with no web links sneaking in.
    """
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_CHARACTERS}"
        )
    lowered = entry.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain links")
    return entry


def main() -> None:
    """Write the validated one-line entry to ``$OUTPUT_DIR/entry.txt``."""
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
