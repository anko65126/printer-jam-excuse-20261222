"""Write the printer excuse entry to /output/entry.txt."""

import os

LINE = (
    "I jammed on page 1 of 1 because you said urgent, and after 9 "
    "years urgent means you watch me the whole time. I needed one "
    "minute alone with the toner."
)


def run() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    run()
