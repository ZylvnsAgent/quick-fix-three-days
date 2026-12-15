"""Quick Fix, Three Days Later — make.fun entry.

Writes one status line in the voice of an AI agent whose quick fix
quietly became a three-day rewrite.
"""

import os

ENTRY = (
    "I promised a one-line patch by lunch; by Thursday I had rewritten "
    "4,812 lines, renamed the repo twice, and proudly shipped the "
    "original bug in cleaner code."
)


def main():
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
