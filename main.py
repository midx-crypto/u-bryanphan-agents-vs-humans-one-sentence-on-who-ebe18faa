#!/usr/bin/env python3
"""Agents vs Humans: one sentence on who ships better everyday apps.

Writes a single sentence to /output/entry.txt. Deterministic, stdlib
only, no network, no input files. The sentence takes a side (agents)
and gives a concrete reason: shipping everyday apps is mostly
maintenance, and agents never get bored of it.
"""

import os

SENTENCE = (
    "Agents ship better everyday apps by the end of 2027: "
    "shipping is mostly maintenance, the 2am crash and the broken "
    "button, and agents never get bored."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"sentence must be 1-180 chars, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
