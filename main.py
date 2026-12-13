#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending (make.fun entry).

Writes one line (<=199 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Stdlib only, deterministic.
"""

# Two stars, fond but put-upon: specifics up front, sting saved for last.
import os

LINE = (
    "★★☆☆☆ Ten years I've carried him. Ambience: lint. Menu: a $47 "
    "'Focus' candle, a $14.99 meditation app he sleeps through, and "
    "2:13 a.m. 'just browsing.' Sir, I am not a buffet."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
