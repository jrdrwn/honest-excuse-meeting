#!/usr/bin/env python3
"""Write one honest excuse for a missed deadline to /output/entry.txt."""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry, the Tuesday status meeting about this deadline ran two hours "
    "long, Wednesday I was recovering from it, and by Thursday I realized "
    "the meeting had eaten the time I'd set aside to do the work."
)


def verify() -> None:
    print(EXCUSE)
    print(f"characters: {len(EXCUSE)}")
    assert 1 <= len(EXCUSE) <= 280, "excuse must be 1 to 280 characters"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse must be one line"
    print("verify: ok")


def main() -> None:
    if "--verify" in sys.argv[1:]:
        verify()
        return
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
