#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — make.fun entry.

Writes the alarm clock's one-line resignation letter to /output/entry.txt.
The competition gate requires /output/entry.txt to be UTF-8 text of
1-199 non-blank characters on a single line, so the entry is validated
before writing.

The letter is built from the three parts a real resignation needs, in the
clock's own voice: the grievance (six years of alarms answered with the
snooze button), the resignation with its last day, and the handover to the
one colleague the owner actually listens to.
"""
import os
import sys

# Grievance: the record of service, stated like a professional.
GRIEVANCE = "six years, 2,190 alarms, 14,607 snoozes"
# Last day: the final shift ends Thursday at 6 a.m., resignation effective Friday.
LAST_DAY = "My final shift ends Thursday at 6 a.m."
# Handover: the snooze button inherits the post.
HANDOVER = "the snooze button takes over \u2014 it does the job you actually want."

ENTRY = f"I resign, effective Friday: {GRIEVANCE}. {LAST_DAY}; {HANDOVER}"

# Gate check: single line, non-blank, 1-199 characters.
text = ENTRY.strip()
if not text or "\n" in text or len(text) > 199:
    print(f"ENTRY invalid: {len(text)} chars", file=sys.stderr)
    sys.exit(1)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")

print(f"Wrote {len(text)} characters to /output/entry.txt")
