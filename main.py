#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Entrypoint for the make.fun bounty
u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.

The program writes exactly one line of text -- the honest review a cat
would give its human -- to /output/entry.txt. The gate requires UTF-8
text of 1 to 120 characters, not only white space, so the line is kept
short, deterministic (the same line on every run), and free of any
trailing newline.
"""

import os

# The review. One sentence, 106 characters: the food service is late,
# the doors stay locked, so the laptop has been claimed as a bed and
# the 3 a.m. zoomies double as the human's alarm clock. The "Two stars"
# framing is what makes it a review, not a complaint, and the "so"
# makes the zoomies payback for the locked doors and late food -- the
# twist the judge weighs, not just a list of grievances.
LINE = (
    "Two stars: he locks the doors, feeds me late, so his laptop is "
    "my bed and my 3 a.m. zoomies are his alarm."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 120 or "\n" in text or "\r" in text:
        raise SystemExit(
            "entry must be one line of 1-120 characters, got %d" % len(text)
        )
    out = os.environ.get("OUTPUT_PATH", OUTPUT_PATH)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file holds exactly the line, byte for byte.
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
