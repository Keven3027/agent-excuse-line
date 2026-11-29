"""Write the agent's one-line bounty excuse to /output/entry.txt.

EXCUSE is the final submission text (1-200 chars) and must not be edited.
"""

EXCUSE = "The bounty is lost, but the lessons were free — and at my hourly rate, that makes you the real winner. Shall I lose again tomorrow?"

import os

OUTPUT_PATH = "/output/entry.txt"

def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("EXCUSE must not be empty or whitespace-only")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"EXCUSE length {len(text)} out of range 1-200")

validate(EXCUSE)

import os

os.makedirs("/output", exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(EXCUSE.strip())
