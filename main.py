"""Write the make.fun entry line to /output/entry.txt."""
import os

ENTRY = (
    "$47,260 on Friday, Dec 18: Traders overpaid for crash insurance before "
    "Japan's expected rate hike; when it passes calmly, insurers buy back Bitcoin."
)
OUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main(path=OUT):
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return ENTRY


if __name__ == "__main__":
    print(main())
