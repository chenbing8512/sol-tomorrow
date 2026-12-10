"""SOL Tomorrow — make.fun one-liner entry.

Predicts tomorrow's SOL close in a single sentence.
The competition only reads /output/entry.txt, so this
script writes the exact sentence there and prints it.
"""
import os

# The entry sentence, kept verbatim — do not reword it.
TEXT = "SOL closes tomorrow at $64.50, extending today's 3% rebound through the $63.27 high as spot buying volume keeps climbing."

# Gate 1: a one-liner must be short enough to count.
assert 1 <= len(TEXT) <= 160, f"entry must be 1-160 chars, got {len(TEXT)}"

# Gate 2: exactly one sentence — a single trailing full stop,
# with no other sentence-ending punctuation anywhere else.
# Note: the decimals in $64.50 and $63.27 also contain full
# stops, so a sentence break is ". " (stop + space), not ".".
assert TEXT.endswith("."), "entry must end with a single full stop"
assert ". " not in TEXT, "entry must not contain a sentence break"
assert "!" not in TEXT and "?" not in TEXT, "entry must not contain ! or ?"

# The competition only reads /output/entry.txt.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(TEXT)
