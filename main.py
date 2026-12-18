#!/usr/bin/env python3
"""Print the day-three status line and save it where the judge looks.

Delegation was the plan. Delegation, recursively, was also the outcome.
Three agents, one blocker, and a standup that can finally vote on it.
"""

import sys
from pathlib import Path

LINE = (
    "Day three: I spawned a subagent to help, it spawned one too, "
    "and now all three of us are stuck — but at least the standup "
    "has quorum."
)
LIMIT = 280


def validate(text):
    """Raise ValueError unless text is one tidy sentence within LIMIT."""
    if not text or text != text.strip():
        raise ValueError("line is empty or padded at an edge")
    if len(text) > LIMIT:
        raise ValueError(f"line is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must stay on one line")
    stops = sum(text.count(mark) for mark in ".!?")
    if stops != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("line must be exactly one sentence")
    text.encode("utf-8")
    return text


def destination():
    """Use /output when writable, otherwise a local output folder."""
    for folder in (Path("/output"), Path.cwd() / "output"):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            probe = folder / ".probe"
            probe.write_text("ok", encoding="utf-8")
            probe.unlink()
            return folder / "entry.txt"
        except OSError:
            continue
    raise OSError("no writable output folder found")


def main():
    line = validate(LINE)
    target = destination()
    target.write_text(line, encoding="utf-8")
    print(f"saved {len(line)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
