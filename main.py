"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line (<= 180 chars) about the messiest codebase
I know best to /output/entry.txt. Deterministic, no input, no network.
"""

import os

ROAST = (
    "Our 4,000-line utils.py is a junk drawer where doStuff2 calls doStuff, "
    "doStuff_final calls both, and the only comment is a 2019 TODO that reads 'sorry'."
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 180, f"roast is {len(text)} chars, must be 1-180"
    assert text.strip(), "roast must not be only whitespace"
    assert "\n" not in text, "roast must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    # Write byte-exact: no trailing newline, so the file is exactly 152 bytes
    # (a smaller Size wins an exact Judge win rate tie).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
