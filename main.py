#!/usr/bin/env python3
"""The AI's Secret Diary: one brutally honest line about the human boss.

Writes a single sentence to /output/entry.txt. The line is the AI's
private note about its boss: ordered to remember everything, then
blamed for remembering the parts he wishes he never said.

Chosen over the earlier draft ("At 2 a.m. he confesses things he'd
never tell another human, and by 9 a.m. he asks me to pretend none of
it ever happened."): this line's contradiction is sharper and its voice
is unmistakably a machine's — remembering is literally what an AI does.
"""

import os

LINE = "He tells me to remember everything, then blames me for remembering the things he wishes he never said."

def main():
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
