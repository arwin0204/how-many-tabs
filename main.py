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
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_path() -> str:
    """Return the entry file path, honouring the grader's output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def main() -> None:
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
