#!/usr/bin/env python3
"""Write the gift-tag entry to /output/entry.txt (stdlib only).

The entry is exactly 116 characters, written with no trailing newline,
per the bounty gate (1-120 chars, UTF-8, single text).
"""
import os

ENTRY = "To: Owner #4. From: the gift. Re-gifted 3 times already. Please keep me, I'm running out of wrapping paper and hope."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
