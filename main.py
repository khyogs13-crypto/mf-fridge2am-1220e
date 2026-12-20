"""What the Fridge Grumbles at 2 AM — one line, in the fridge's own voice."""

import os

LINE = (
    "2:04 a.m., Dan: third night you've blamed me for missing ham. "
    "I watched you eat it Tuesday, in your socks. "
    "I keep leftovers. Not secrets."
)


def main() -> None:
    # Gate: one line, 1 to 139 characters, UTF-8.
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
