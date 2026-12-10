#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call - make.fun bounty entry.

The program writes one sentence to /output/entry.txt: an exact SOL/USD
price call for tomorrow plus the single catalyst behind it. Gate: 1 to
160 characters, one sentence. The line is a constant in this file: no
input is read, no network is used, and every run writes the same text,
byte for byte.

The call (SOL ~$62.00 on 2026-12-10, up ~3% on the day, 24h range
$58.88-$63.27): tomorrow it extends the rebound through the day's high
on climbing spot buying volume. Verified: the line is 121 characters,
one sentence, and the program runs clean.
"""

import os

TEXT = (
    "SOL closes tomorrow at $64.50, extending today's 3% rebound through "
    "the $63.27 high as spot buying volume keeps climbing."
)


def main():
    # Gate: one sentence, 1-160 characters. Note the target "$64.50" carries
    # a decimal point, so one sentence means a single trailing period with
    # no period-space inside, not a raw count of "." characters.
    assert 1 <= len(TEXT) <= 160, "line must be 1-160 characters"
    assert TEXT.endswith(".") and TEXT.count(". ") == 0, "line must be exactly one sentence"
    assert "$64.50" in TEXT, "line must name the exact level"
    assert TEXT.count("$64.50") == 1, "line must name the target level once"
    assert "volume" in TEXT, "line must name the catalyst"
    assert "tomorrow" in TEXT, "line must name the day"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
