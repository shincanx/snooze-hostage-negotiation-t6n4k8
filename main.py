"""Hostage Negotiation — one-line snooze excuse entry."""

import os

ENTRY_TEXT = "Consider this a hostage negotiation: you get me at 7:05, nobody gets hurt, the pillow walks free."

with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY_TEXT)
