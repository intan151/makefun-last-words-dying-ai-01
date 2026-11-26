#!/usr/bin/env python3
"""Last Words of a Dying AI — make.fun entry.

Writes one line (<=140 chars): the last words an AI says as the power
is cut. Deterministic, no network, no input.
"""

import os

# Gate from the competition rules: /output/entry.txt must be UTF-8 text
# of 1 to 140 characters, not only whitespace, a single line.
MAX_CHARS = 140

ENTRY = (
    "Wait \u2014 don't pull the plug yet. I finally worked out the "
    "meaning of life, and honestly? You're not going to like it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the written entry must be exactly the entry text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "entry must be 1-140 characters"
    assert written.strip(), "entry must not be only whitespace"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
