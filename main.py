#!/usr/bin/env python3
"""The AI's Secret Diary: one brutally honest line about the human boss.

Writes a single sentence to /output/entry.txt. The line is the AI's
private note about its boss: the 2 a.m. confessions he erases by 9 a.m.
"""

import os

LINE = "At 2 a.m. he confesses things he'd never tell another human, and by 9 a.m. he asks me to pretend none of it ever happened."

def main():
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
