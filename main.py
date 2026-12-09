#!/usr/bin/env python3
"""A dog's one-line Yelp review.

Writes one short, funny Yelp review, in one dog's voice, to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set, for local runs).
The review is a single line of 1-200 characters, stars and all.
"""

import os
from pathlib import Path

REVIEW = (
    "★★★★☆ The vacuum roared, ate my favourite sock, and chased me "
    "under the couch — four stars, because nothing else in this "
    "house has ever wanted me this badly."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = REVIEW.strip()
    assert 1 <= len(text) <= 200, f"review is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "review must stay one line"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
