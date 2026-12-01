"""One-line entry: a dog complains about its human.

Writes exactly one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

LINE = "I ate your homework, your shoes, and your dignity \u2014 and you still call me a good boy."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
if not out_dir:
    raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
