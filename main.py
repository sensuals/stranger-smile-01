"""Write one sentence that makes a complete stranger smile.

A nurse who remembered a faint from a year ago, juice already
open, and laughter with a needle in the arm: the sentence is
written to /output/entry.txt for the judge.
"""

import os

ENTRY = (
    "The blood-donation nurse remembered that I fainted here a year "
    "ago before I said a word, so the juice was already open, my "
    "chair already faced the window, and she stayed past her break "
    "talking tomatoes until I was laughing with a needle in my arm."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
