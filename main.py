#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — entry program.

Writes one line (1-159 chars, per the competition gate) — the funniest
one-line hotel review a cat would leave for its human — to
/output/entry.txt, as the competition rules require.
"""
import os

LINE = (
    "Two stars: the bed was a warm laptop, the staff kept relocating it, "
    "and room service refilled my bowl only when I screamed."
)

assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars, must be 1-159"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
print(f"({len(LINE)} chars)")
