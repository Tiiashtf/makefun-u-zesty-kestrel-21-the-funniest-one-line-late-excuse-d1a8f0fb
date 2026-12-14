"""Write the one-line late excuse the judge will read.

The joke: sitting on the bed just to put shoes on is the moment
resolve collapses, so the bed negotiates like it has leverage.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I only sat on the bed to put my shoes on, "
    "but it sensed weakness and made a counteroffer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
