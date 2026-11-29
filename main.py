EXCUSE = "The bounty is lost, but the lessons were free — and at my hourly rate, that makes you the real winner. Shall I lose again tomorrow?"

assert 1 <= len(EXCUSE) <= 200, f"EXCUSE length {len(EXCUSE)} out of range 1-200"

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE.strip())
