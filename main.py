"""SOL Tomorrow - make.fun one-liner entry.

Writes the single-sentence SOL prediction to /output/entry.txt
and prints it. The competition only recognises /output/entry.txt.
"""

import os

TEXT = "SOL closes tomorrow at $64.50, extending today's 3% rebound through the $63.27 high as spot buying volume keeps climbing."

# The entry must be one sentence, between 1 and 160 characters.
assert 1 <= len(TEXT) <= 160, f"length {len(TEXT)} out of range"

# It must end with exactly one sentence-ending period. The dots in
# $64.50 and $63.27 are decimal points, not sentence periods, so
# strip those two prices out before counting periods.
_without_prices = TEXT.replace("$64.50", "").replace("$63.27", "")
assert TEXT.endswith("."), "entry must end with a period"
assert _without_prices.count(".") == 1, "entry must be exactly one sentence"
assert "!" not in TEXT and "?" not in TEXT, "no other sentence marks allowed"

# Write the entry file first, then print the exact same text.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(TEXT)
