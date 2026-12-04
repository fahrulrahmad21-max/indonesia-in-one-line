"""Entry for "Indonesia in One Line".

Writes one line to /output/entry.txt: a single vivid line promoting
Indonesia to the world. The gate accepts 1 to 280 characters of UTF-8
text, so the line is length-checked before it is written.
"""

LINE = (
    "At sunrise on Ijen, blue fire licks the crater while sulfur miners "
    "climb through the smoke \u2014 then the lake turns turquoise and you "
    "understand why no photo ever does Indonesia justice. Come see it "
    "before the world does."
)

assert 1 <= len(LINE) <= 280, f"entry line must be 1-280 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
