"""Write the one-line excuse for The Honest Excuse."""

import os

EXCUSE = (
    "Sorry it's late — all week I answered urgent pings first, "
    "because they could see me ignoring them and your deadline couldn't."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 280 or "\n" in EXCUSE:
        raise ValueError("The excuse must be one line of 1 to 280 characters.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(EXCUSE)


if __name__ == "__main__":
    main()
