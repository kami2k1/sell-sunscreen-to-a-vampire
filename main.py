#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire in One Line (make.fun).

The entry is a single pitch line of at most 199 characters. The grader runs
this program in a sandbox with no network; it writes the line to
/output/entry.txt, and a judge model then pairs the lines and ranks the
funniest, most convincing and most original pitch highest.
"""

import os

LINE = (
    "Why fear the sun when you can wear it? SPF 5000, vampire-tested and "
    "daylight-approved: brunch on the patio, sparkle without smoke, and "
    "stop dodging dawn like it is a garlic festival with a grudge."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    # Second revision: the entry line must be plain ASCII so it renders anywhere.
    assert LINE.isascii(), "line must be ASCII-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
