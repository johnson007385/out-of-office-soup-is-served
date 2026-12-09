"""Write one out-of-office line to /output/entry.txt."""

import os

LINE = (
    "I'm out of office until Monday \u2014 at my grandmother's, "
    "where soup is served and Wi-Fi is not."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
