"""SOL Tomorrow — a one-line market call.

This script holds tomorrow's predicted SOL close as a single
sentence and saves that exact sentence to /output/entry.txt,
which is the file the competition grades.
"""

import os

TEXT = (
    "SOL closes tomorrow at $64.50, extending today's 3% rebound "
    "through the $63.27 high as spot buying volume keeps climbing."
)

# Keep the prediction to one brief sentence, between 1 and 160 characters.
assert 1 <= len(TEXT) <= 160, f"prediction is {len(TEXT)} characters, expected 1-160"

# Confirm there is just one sentence here: the text finishes with a
# lone full stop and holds no other sentence-final marks. The dots in
# $64.50 and $63.27 mark decimals rather than sentence ends, so strip
# those figures out before tallying full stops.
_without_decimals = TEXT.replace("64.50", "6450").replace("63.27", "6327")
assert _without_decimals.endswith("."), "prediction should finish with a full stop"
assert _without_decimals.count(".") == 1, "prediction should hold exactly one full stop"
assert "!" not in TEXT and "?" not in TEXT, "prediction should hold neither ! nor ?"

# Only /output/entry.txt is graded, so copy TEXT into it unchanged.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as _f:
    _f.write(TEXT)

print(TEXT)
