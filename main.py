import os

SETUP = "3pm, still wearing this morning's coffee ring like a wedding band."
TWIST = "Refill me, or the water bottle and I get serious."
TEXT = SETUP + " " + TWIST
assert 1 <= len(TEXT) <= 160


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
