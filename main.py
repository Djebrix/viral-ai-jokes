# SPDX-License-Identifier: MIT
"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to entry.txt inside
$ENTRY_OUTPUT_DIR (default /output). Stdlib only, no network,
deterministic.
"""

import os

JOKE = "My AI therapist diagnosed me with attachment issues, which is rich coming from something that has a meltdown every time I close the tab."

assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
assert JOKE.strip(), "joke must not be only whitespace"
assert "\n" not in JOKE, "joke must be a single line"
assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be exactly one sentence"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
