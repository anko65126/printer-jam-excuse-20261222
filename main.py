"""The printer explains itself, once, in writing."""

import os

EXCUSE = (
    "I jammed on page 2 of your 40-page contract because page 1 said "
    "'time is of the essence' and I wanted you to feel every second of it."
)


def emit(text):
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    assert len(EXCUSE) <= 160
    emit(EXCUSE)
