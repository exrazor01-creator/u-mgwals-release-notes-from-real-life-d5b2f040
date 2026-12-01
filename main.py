#!/usr/bin/env python3
"""Release Notes From Real Life - writes one changelog line to /output/entry.txt."""

import os

ENTRY = "v0.0.1: Gym membership renewed for a third year. Visits to date: 4. Fix scheduled for v1.0.0, which does not exist yet."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
