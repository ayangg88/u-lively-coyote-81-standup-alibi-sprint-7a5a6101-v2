#!/usr/bin/env python3
"""Standup Alibi Sprint v2 — writes the winning one-line standup alibi to /output/entry.txt.

Stdlib only. No network, no randomness: the entry is a fixed, gate-tested line.
"""
import os

ENTRY = "My neighbour's parrot learned my Slack notification sound, answered standup for me, and told the team I've been promoted, so I've spent the morning un-promoting myself."


def main():
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
