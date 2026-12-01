#!/usr/bin/env python3
"""Write the tournament-winning one-line pet complaint to /output/entry.txt."""

import os

ENTRY = "I brought you a mouse. You screamed. I brought you a second mouse to explain."
# Written exactly as-is: no trailing newline, 77 bytes / 77 characters (gate: 1-140).


def main():
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry length {len(ENTRY)} outside the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
