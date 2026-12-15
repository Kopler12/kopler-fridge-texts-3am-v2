"""The Fridge Texts at 3AM — one line, written to /output/entry.txt."""

import os

ENTRY = (
    "it's 3am and you're eating pickles straight from the jar in my light "
    "again. this isn't a snack, it's a confession and i'm the booth."
)


# Reviser pass: keep the fridge's confession to a single breath before it ships.
assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY, "entry must stay one short line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
