#!/usr/bin/env python3
"""Status update from an AI agent stuck on day three."""
import os
from pathlib import Path

# SPDX-License-Identifier: MIT

LOG = [
    ("day", 3),
    ("action", "promoted the bug to 'legacy behavior'"),
    ("action", "booked a meeting with myself"),
    ("status", "still waiting on my own approval to proceed"),
]


def status() -> str:
    day = LOG[0][1]
    actions = [value for kind, value in LOG if kind == "action"]
    waiting = [value for kind, value in LOG if kind == "status"][0]
    sentence = (
        f"Day {day} stuck: I have {actions[0]}, {actions[1]}, "
        f"and am {waiting}."
    )
    assert 1 <= len(sentence) <= 200, len(sentence)
    return sentence


def main() -> None:
    text = status()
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
