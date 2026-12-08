#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt."""

import os

SENTENCE = "Somewhere out there, a dog you have never met is already absolutely certain you are wonderful, and honestly, the dog has excellent taste."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
