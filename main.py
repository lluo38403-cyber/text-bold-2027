"""One bold line about 2027: AI, BTC, and the courts."""
import os

# Bold, dated, checkable: an agent, a thousand BTC, and a lawsuit.
ENTRY = "By June 2027 an AI agent will hold 1,000 BTC in a wallet no human can move, and the first lawsuit over who owns its trades will still be waiting for a judge."

assert 0 < len(ENTRY) <= 200, "entry length out of range"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
