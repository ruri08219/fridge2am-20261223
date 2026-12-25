"""Smart fridge 2 AM excuse: its camera saw you at 1:58, but snack
confidentiality keeps the midnight snack raid officially off the record.
"""

import os

ENTRY = "My camera saw you at 1:58. I am sworn to snack confidentiality."


def main():
    assert 1 <= len(ENTRY) <= 100, len(ENTRY)
    assert len(ENTRY.split()) <= 15, len(ENTRY.split())
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
