#!/usr/bin/env python3
"""Agents vs Humans: one sentence on who ships better apps by the end of 2027.

Writes the entry sentence to /output/entry.txt with no trailing newline, so
the file holds exactly the sentence: 178 characters, one sentence in English,
inside the 1-180 gate.
"""

import os

SENTENCE = "By the end of 2027 humans will ship better everyday apps, because only a human notices the one button that feels wrong, while agents ship ten thousand versions, all slightly off."
# Thesis: humans win on taste — one wrong-feeling button is the concrete
# proof, and ten thousand slightly-off versions cannot fix what volume
# alone cannot see.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
