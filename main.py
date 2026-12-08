"""Write one sentence that makes a complete stranger smile.

Final entry, chosen after three judged rounds of duels against
the live field: a repair-café volunteer who soldered a dead radio
back to life, tuned it to a hummed song, and now dances one chorus
for every broken radio on the street. The sentence is written to
/output/entry.txt for the judge.
"""

import os

ENTRY = (
    "The repair-café volunteer spent two hours soldering my dead "
    "radio back to life and tuned it to the song I had been "
    "humming in the queue, and now I bring him every broken radio "
    "on my street just to watch him dance one chorus between the "
    "workbenches."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
