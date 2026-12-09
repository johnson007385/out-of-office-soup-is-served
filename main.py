"""Write one out-of-office line to /output/entry.txt.

The entry is a single deterministic line: no randomness, no clock,
and no trailing newline, so every run produces identical output.
"""

import os

LINE = (
    "I'm out of office until Monday \u2014 at my grandmother's, "
    "where soup is served and Wi-Fi is not."
)


OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Create the output directory if needed and write the one line."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
