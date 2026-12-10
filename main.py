"""SOL Tomorrow — one-line market outlook entry.

Writes the single-sentence outlook to /output/entry.txt,
the file the competition reads, and prints it.
"""
import os

TEXT = "SOL closes tomorrow at $64.50, extending today's 3% rebound through the $63.27 high as spot buying volume keeps climbing."

# The outlook must stay short and to one sentence (1-160 chars).
assert 1 <= len(TEXT) <= 160, "TEXT must be between 1 and 160 characters"

# "$64.50" and "$63.27" contain decimal points, not sentence stops,
# so remove them before counting sentence-ending periods.
_without_prices = TEXT.replace("$64.50", "").replace("$63.27", "")
assert _without_prices.endswith("."), "TEXT must end with one period"
assert _without_prices.count(".") == 1, "TEXT must contain exactly one sentence"
assert "!" not in TEXT and "?" not in TEXT, "TEXT must not contain ! or ?"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(TEXT)
