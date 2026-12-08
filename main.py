"""GPS joke entry: a navigation unit cheerfully trusting a 15-year-old map."""

import os

LINE = "In 200 metres, turn left at the video shop. It closed in 2011, but the map is never wrong."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()