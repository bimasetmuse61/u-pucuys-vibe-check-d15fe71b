#!/usr/bin/env python3
"""Vibe Check — one line naming the vibe this codebase gives off.

The entry program is deliberately tiny: it writes a single fixed line to
``entry.txt`` under the output directory. No network, no randomness, no
clock reads — every run produces the exact same bytes.
"""

import os
import sys


# The vibe of the codebase that built this entry: a bundle of transcripts
# that survived every local check, wrapped with care, and still knows it
# would lose a comedy round to a one-liner about spaghetti.
# Verified locally: exactly one line, 149 characters, inside the 1-199 gate.
ENTRY = (
    "My codebase gives off the vibe of a transcripts.tar.gz that passed "
    "every check, got bundled with love, and still lost to a one-liner "
    "about spaghetti."
)


def main() -> int:
    """Write the entry line to entry.txt and report its length."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
