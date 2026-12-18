"""Grandma's Funniest One-Liner — make.fun entry.

Writes one line (at most 120 characters) to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

# grandma text voice, gentle mischief, houseplant goal
LINE = (
    "Joined the gym, sweetie. Trainer asked my goal. I said: "
    "outlive Grandpa's houseplants. He wrote it down. Love, Grandma"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
