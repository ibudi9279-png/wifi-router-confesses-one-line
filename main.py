#!/usr/bin/env python3
"""Write one deadpan router confession to entry.txt.

Candidate selection: drafted about ten confessions and discarded the first,
stock idea (a tired router clocking out at the finale). The winner was chosen
because the router does not merely complain: it kept a log, betrayed the
narrator to his sister, she answered with an order, and it obeys that order
every night. Exact count, a family member reacting, and a retaliatory closing
beat a generic grudge about buffering, passwords, or being unplugged.
"""

import os
import sys

LINE = (
    "I logged 214 of your 'one more episode' lies, sent them to your sister "
    "at 11:47, and she replied 'cut him off'\u2014so every night, I do."
)


def validate(text: str) -> None:
    """Exit 1 unless text passes the 1-280 character single-line gate."""
    if not text.strip() or text != text.strip():
        sys.exit(1)
    if "\n" in text or "\r" in text:
        sys.exit(1)
    if not 1 <= len(text) <= 280:
        sys.exit(1)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
