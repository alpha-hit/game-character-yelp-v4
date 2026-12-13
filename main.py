"""Your Game Character's One-Line Yelp Review of How You Play.

Three original candidates drafted for round 2:
1. Star rating, tutorial-boss deaths, offline lag excuse, potion hoarding.
2. Two stars because a saved potion was finally used by accident at full health.
3. One star for rolling into walls, hoarding elixirs, and rage-quitting early.

The sharpest is candidate 1: it stacks numbered, concrete gamer sins and
ends on the twist that the hoarded potions' "later" never arrives.
"""

import os
from pathlib import Path

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Sin #47: died to the tutorial boss again, "
    "blamed lag in a single-player game, and saved his 312th potion "
    "'for later.' It is later. He is dead."
)


def validate(entry: str) -> None:
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 0 < len(entry) <= 199, f"entry length {len(entry)} exceeds 199"
    assert entry.isascii() or all(ord(c) < 0x3000 for c in entry)
    # Yelp-style star rating must lead the review.
    assert entry[0] in "\u2605\u2606", "entry must start with a star rating"
    assert "\u2605" in entry[:5] and "\u2606" in entry[:5]
    # Concrete habit markers.
    for marker in ("tutorial boss", "312th potion", "single-player"):
        assert marker in entry, f"missing concrete detail: {marker}"


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out = Path(output_dir) / "entry.txt" if output_dir else Path("./entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    readback = out.read_text(encoding="utf-8").rstrip("\n")
    assert readback == ENTRY, "readback mismatch"
    validate(readback)
    print(readback)
    print(f"chars={len(readback)} lines=1 path={out}")


if __name__ == "__main__":
    main()
