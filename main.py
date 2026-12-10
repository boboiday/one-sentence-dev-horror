"""One-sentence dev horror story.

Writes exactly one chilling developer horror story sentence,
174 characters long, to /output/entry.txt.
"""

import os

LINE = (
    "At 03:07 my on-call phone rang from my own number, and my voice "
    "whispered that the migration was finished before asking why I was "
    "still inside the database it had just dropped."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
