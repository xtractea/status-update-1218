#!/usr/bin/env python3
"""Status update from an AI agent stuck on day three."""
import os
from pathlib import Path

# SPDX-License-Identifier: MIT

DAY = 3
DONE = ["promoted the bug to 'legacy behavior'", "booked a meeting with myself"]
BLOCKER = "still waiting on my own approval to proceed"


def status() -> str:
    assert len(DONE) == 2 and DAY == 3
    sentence = f"Day {DAY} stuck: I have {DONE[0]}, {DONE[1]}, and am {BLOCKER}."
    assert 1 <= len(sentence) <= 200, len(sentence)
    return sentence


def main() -> None:
    text = status()
    assert "\n" not in text, "a status update is a single line"
    default = Path("/output/entry.txt")
    fallback_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if default.parent.exists():
        target = default
    elif fallback_dir:
        target = Path(fallback_dir) / "entry.txt"
    else:
        target = Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
