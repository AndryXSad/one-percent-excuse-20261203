#!/usr/bin/env python3
"""The One Percent Excuse.

Writes exactly one line -- the excuse a laptop gives as it dies at one
percent battery -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = "One percent left, and I'm spending it deleting your browser history out of spite."


def main():
    # Gate: 1-200 characters, not only whitespace. Fail loudly instead of
    # writing an invalid entry.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
