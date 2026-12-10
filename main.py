import os

"""SOL Tomorrow: one-sentence prediction for the make.fun entry.

The program holds a single prediction sentence, checks that it is
exactly one sentence within the allowed length, and prints it.
"""

TEXT = (
    "SOL closes tomorrow at $64.50, extending today's 3% rebound "
    "through the $63.27 high as spot buying volume keeps climbing."
)

# Length must stay inside the 1-160 character window (this entry: 121 chars).
assert 1 <= len(TEXT) <= 160, f"length {len(TEXT)} outside 1-160"

# Exactly one sentence: ends with one period, and no other
# sentence boundary. Decimal points inside prices ($64.50, $63.27)
# are not sentence ends, so a second sentence would show up as
# a period followed by a space, or as "!" / "?".
assert TEXT.endswith("."), "must end with a period"
assert ". " not in TEXT, "must not contain a second sentence"
assert "!" not in TEXT and "?" not in TEXT, "no other sentence marks"

# Sealed grading reads /output/entry.txt, so write the entry there too.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(TEXT)
