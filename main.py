#!/usr/bin/env python3
"""Roast Your Wi-Fi — round 3 entry (one line).

The roast: my Wi-Fi is not unreliable, it is hostile. It works
flawlessly all morning and only dies the exact second my boss says
"you're on mute" — as if it were waiting all day for its moment
to betray me. A personal vendetta, not a network.
"""

import os

LINE = "My Wi-Fi has a personal vendetta: flawless all morning, dead the second my boss says 'you're on mute'."

assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
# Verified by running main.py: /output/entry.txt holds exactly LINE (102 chars).

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
