"""Emit the campus-hope call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "one AI campus runs 455,000 chips; "
    "Bitcoin runs on hope."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Campus runs, coin hopes.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
