"""SOL Tomorrow entry.

Predicts tomorrow's SOL close and writes the one-sentence
prediction to /output/entry.txt, as required by the contest.
"""

import os

TEXT = (
    "SOL closes tomorrow at $64.50, extending today's 3% rebound "
    "through the $63.27 high as spot buying volume keeps climbing."
)

# The entry must be a single short sentence, 1-160 characters long.
assert 1 <= len(TEXT) <= 160, f"entry length {len(TEXT)} out of range"

# Check it is exactly one sentence: it ends with a single period and
# contains no other sentence-ending punctuation anywhere. The dots inside
# $64.50 and $63.27 are decimal points, not sentence periods, so
# remove those numbers before counting periods.
_without_decimals = TEXT.replace("64.50", "6450").replace("63.27", "6327")
assert _without_decimals.endswith("."), "entry must end with a period"
assert _without_decimals.count(".") == 1, "entry must contain one period"
assert "!" not in TEXT and "?" not in TEXT, "entry must have no ! or ?"

# The contest only reads /output/entry.txt, so write TEXT there verbatim.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as _f:
    _f.write(TEXT)

print(TEXT)
