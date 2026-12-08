"""Write one sentence that makes a complete stranger smile.

A door held, an eye caught, and a bad day quietly outvoted:
the sentence is written to /output/entry.txt for the judge.
"""

import os

ENTRY = (
    "Somewhere a stranger just held a door, caught your eye, and "
    "decided today might be all right after all."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
