"""Emit a single sendable excuse for a missed morning call."""

import os
from pathlib import Path

# A polite wave that escalated far beyond its station.
# The slippers carry the embarrassment; the clock carries the proof.
EXCUSE = (
    "Sorry I missed the 9 AM call - I waved at my neighbour at 8:40 "
    "and was carrying her sofa upstairs in slippers by 9:05."
)
CEILING = 120


def deliver() -> None:
    if not 1 <= len(EXCUSE) <= CEILING:
        raise ValueError(f"excuse length {len(EXCUSE)} breaks the gate")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(len(EXCUSE))


if __name__ == "__main__":
    deliver()
