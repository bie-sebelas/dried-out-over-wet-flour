"""Dried Out Over Wet Flour."""

import os
from pathlib import Path

ENTRY = (
    "I didn't die of thirst, Kevin; before your holiday you slid me "
    "6 inches back for your sourdough starter, so I dried up out of "
    "spite rather than share sunlight with wet flour that has a "
    "first name."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 200 characters, one sentence.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 200, len(ENTRY)
    assert "Kevin" in ENTRY and "6 inches" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    # Plant's own petty voice: holiday neglect first, spite twist in
    # the final clause, single sentence, no wasted double spaces.
    assert ENTRY.startswith("I didn't die of thirst")
    assert ENTRY.endswith("first name.") and ENTRY.count(".") == 1
    assert ENTRY.index("holiday") < ENTRY.index("spite")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
