"""Entry for "Indonesia in One Line" (make.fun bounty
u-rainaaprilia-indonesia-in-one-line-13ce195d).

Writes one line to /output/entry.txt: a single vivid line promoting
Indonesia to the world, built from named parts so each image can be
read on its own. The gate accepts 1 to 280 characters of UTF-8 text,
so the line is length-checked before it is written.
"""

# The scene: dawn at Kawah Ijen, East Java.
DAWN = "At sunrise on Ijen, blue fire licks the crater while sulfur miners climb through the smoke"
# The turn: the crater lake, and what it makes you realise.
TURN = "then the lake turns turquoise and you understand why no photo ever does Indonesia justice"
# The nudge: book the ticket now.
CALL = "Come see it before the world does."

LINE = f"{DAWN} \u2014 {TURN}. {CALL}"

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
