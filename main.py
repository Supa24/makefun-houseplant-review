"""make.fun entry: Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review of its caretaker to entry.txt
in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LINE = "Four stars: excellent sunlight and drama, but the human waters me like a rumor and apologizes to the furniture."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
