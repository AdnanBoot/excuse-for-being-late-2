#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes one funny, specific, deadpan excuse for being late to
/output/entry.txt (the make.fun program/v1 harness path).
Stdlib only.
"""

import os

EXCUSE = (
    "I got stuck behind a hearse, and it felt rude to overtake, "
    "so I followed it to the cemetery out of respect."
)


def main() -> None:
    # The gate rejects anything outside 1-200 chars, so fail loudly here
    # instead of shipping an invalid entry.
    if not (1 <= len(EXCUSE) <= 200) or not EXCUSE.strip():
        raise SystemExit("excuse must be 1-200 non-blank characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
