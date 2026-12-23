"""Writes the smart fridge's 2 AM excuse (one line, under 15 words) to /output/entry.txt."""

import os

ENTRY = "My camera saw you at 1:58. I am sworn to snack confidentiality."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
