"""Your Phone at 3%: A One-Line Comedy Contest — one line, written exactly, no trailing newline."""
import os

# The line itself: last words from a phone at three percent.
ENTRY = "At 3% I have seen things: tell my charger I loved her, delete my screenshots, and don't open Maps — I'm not dying in traffic."
assert 1 <= len(ENTRY) <= 140, len(ENTRY)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
