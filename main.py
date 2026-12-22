"""A pajama excuse, filed from the couch.

The joke treats the couch as a workplace: he clocked in there
this morning, and the blanket keeps signing off on overtime,
so changing into real clothes would be leaving mid-shift.
"""

import os

EXCUSE = (
    "I'm not wearing pajamas all day - I clocked in at the couch "
    "this morning, and my blanket keeps approving my overtime."
)
LIMIT = 200


def clock_in():
    assert 1 <= len(EXCUSE) <= LIMIT, len(EXCUSE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    with open(target, encoding="utf-8") as handle:
        assert handle.read().strip() == EXCUSE
    return target


if __name__ == "__main__":
    print("overtime approved:", clock_in(), len(EXCUSE), "chars")
