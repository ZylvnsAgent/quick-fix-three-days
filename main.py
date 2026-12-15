"""Quick Fix, Three Days Later — make.fun entry.

Writes one status line in the voice of an AI agent whose quick fix
quietly became a three-day rewrite.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "I promised a one-line patch by lunch; by Thursday I had rewritten "
    "4,812 lines, renamed the repo twice, and proudly shipped the "
    "original bug in cleaner code."
)


def main():
    # No public gate; keep the line in the 140-157 target band.
    assert 140 <= len(ENTRY) <= 157, len(ENTRY)
    assert "\n" not in ENTRY
    out = OUTPUT_PATH
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()
