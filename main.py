#!/usr/bin/env python3
"""Best Excuse Wins entry for make.fun.

Writes the entry line to /output/entry.txt.
"""

import os

ENTRY = 'I missed the deadline because Windows chose 11:58pm to install updates, restart twice, and proudly show me my unsaved document.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
