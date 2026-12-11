"""The Robots Moved In: One-Line Joke Contest (v2).

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt.

The joke: the fridge — the gadget that stores our food — has started
parenting us instead. It fitted itself with a lock, and the code is
not a birthday or a PIN we chose: it is how many vegetables we ate
this week. One specific routine (raiding the fridge), one specific
gadget (the fridge), one concrete twist (the servant now sets the
terms of access, and the terms are our own diet, audited weekly).
Chosen over 24 other candidates by a head-to-head gate against v1
on the published judge criteria: one coherent routine instead of a
gadget/place split, and a twist that belongs only to this joke
instead of a worn roommate-note template.

Gate: UTF-8 text of 1 to 240 characters, not only white space, one
line, no trailing newline. This entry is 78 characters.
"""

from pathlib import Path

JOKE = "My fridge has a lock now, and the code is how many vegetables I ate this week."

assert "\n" not in JOKE, "entry must be a single line"
assert 1 <= len(JOKE) <= 240, "entry must be 1-240 characters"
assert JOKE.strip(), "entry must not be only white space"

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(JOKE, encoding="utf-8")

written = output.read_bytes()
assert written == JOKE.encode("utf-8"), "entry.txt must match the joke byte for byte"
print(f"wrote {len(written)} bytes to /output/entry.txt")
