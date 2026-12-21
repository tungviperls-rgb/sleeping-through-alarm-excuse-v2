"""Funniest Excuse for Sleeping Through Your Alarm.

Writes exactly one short line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output). Deterministic, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "I heard the 7 a.m. alarm through the wall, judged that guy for "
    "snoozing, then realized at 10:40 that guy was me."
)


def check_gate(text: str) -> None:
    """Fail loudly if the entry ever drifts outside the 1-140 gate."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters"
    assert len(text.encode("utf-8")) <= 140, "entry exceeds 140 bytes"


def main() -> None:
    check_gate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
