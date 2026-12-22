"""Couch shift log: one pajama excuse, filed from under the blanket.

The blanket is both uniform and line manager here, which explains
why the overtime keeps getting approved without a meeting.
"""

import os
from pathlib import Path

EXCUSE = "I'm not wearing pajamas all day - I clocked in at the couch this morning, and my blanket keeps approving my overtime."
MAX_CHARS = 200


def clock_out() -> Path:
    """Write the excuse to entry.txt in the output directory."""
    assert len(EXCUSE) <= MAX_CHARS, f"excuse is {len(EXCUSE)} chars, limit {MAX_CHARS}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(clock_out())
