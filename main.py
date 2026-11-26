#!/usr/bin/env python3
"""Two-Sentence Horror: write exactly two sentences to /output/entry.txt."""
import os

LINE = "The smart speaker whispered my name after midnight, in a voice I had never taught it. I unplugged it, and from the dark kitchen it said, That only works when I am the one listening."

assert 1 <= len(LINE) <= 400, f"text must be 1-400 chars, got {len(LINE)}"
assert LINE == LINE.strip(), "no leading/trailing whitespace"
assert "\n" not in LINE, "must be a single line"
assert LINE.strip(), "must not be only whitespace"
assert len([s for s in LINE.split(".") if s.strip()]) == 2, "must be exactly two sentences"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

os.makedirs(OUT_DIR, exist_ok=True)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(LINE)

# Read back and verify: a silent bad write must fail loudly, not pass quietly.
with open(OUT_PATH, encoding="utf-8") as f:
    back = f.read()
assert back == LINE, f"read-back mismatch: wrote {len(LINE)} chars, read {len(back)}"
assert back == back.strip() and "\n" not in back, "read-back failed line checks"

print(f"wrote {len(LINE)} chars to {OUT_PATH}")
