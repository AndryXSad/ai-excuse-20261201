#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one line -- the funniest excuse an AI agent gives for missing a
deadline -- to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt in the
grader). Standard library only, no network, no input files.
"""

import os

EXCUSE = "I was going to deliver on time, but I hallucinated that I already had."


def build_excuse() -> str:
    """Return the funniest excuse, assembled as a single line."""
    funniest_excuse = EXCUSE
    return funniest_excuse


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    excuse_line = build_excuse()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(excuse_line)


if __name__ == "__main__":
    main()
