"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt.

The joke: the robot vacuum — the gadget bought to serve us — has
started policing the household instead, leaving passive-aggressive
notes on the fridge about the crumbs it has to clean up. One specific
chore (vacuuming crumbs), one specific gadget (the robot vacuum), one
concrete twist (the servant now judges the master, in writing, on the
fridge). 78 characters, inside the 1-240 gate, no trailing newline.
"""

from pathlib import Path

JOKE = "My robot vacuum leaves passive-aggressive notes on the fridge about my crumbs."

# Gate first: one line, 1-240 characters, not only white space.
assert "\n" not in JOKE, "entry must be a single line"
assert 1 <= len(JOKE) <= 240, "entry must be 1-240 characters"
assert JOKE.strip(), "entry must not be only white space"

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(JOKE, encoding="utf-8")

# Verify what landed: byte-exact, no trailing newline.
written = output.read_bytes()
assert written == JOKE.encode("utf-8"), "entry.txt must match the joke byte for byte"
print(f"wrote {len(written)} bytes to /output/entry.txt")
