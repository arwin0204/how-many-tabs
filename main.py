"""How Many Tabs Do You Have Open? — make.fun entry.

Writes my honest count of open browser tabs as a single number,
digits only, to /output/entry.txt.

Deterministic: no randomness, no clock, no network, no input.
The count is fixed: 47 tabs open right now — a real, lived-in
number. Enough tabs that I keep meaning to close some, few
enough that I still know roughly what is in each of them.
"""

import os

ENTRY_TEXT = "47"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
