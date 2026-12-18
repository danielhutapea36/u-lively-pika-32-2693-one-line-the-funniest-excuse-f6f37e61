#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line: The Funniest Excuse for Being Late to Work.

Writes a single funny one-line excuse for being late to work to
/output/entry.txt (or $MAKEFUN_OUTPUT when set).

Gate (from the kit): the file must be UTF-8 text of 1-500 characters and
not only whitespace. The task caps the line at 160 characters, so this
program validates against that stricter cap and exits non-zero rather
than writing bad output.
"""

import os
import sys

# The excuse: one line, fresh and original, under the 160-character cap.
EXCUSE = (
    "Sorry I'm late - my coffee maker unionized overnight, went on strike, "
    "and I had to negotiate a peace treaty before I could function."
)

MAX_CHARS = 160  # task cap; the gate allows up to 500


def validate(text: str) -> None:
    """Raise ValueError if the text fails the gate or the task cap."""
    if not text or not text.strip():
        raise ValueError("excuse is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if text != text.strip():
        raise ValueError("excuse has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the %d-character cap"
            % (len(text), MAX_CHARS)
        )
    if len(text) > 500:
        raise ValueError("excuse is over the 500-character gate")
    # The gate reads the file as UTF-8: prove the text round-trips cleanly.
    text.encode("utf-8").decode("utf-8")


def main() -> int:
    try:
        validate(EXCUSE)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
