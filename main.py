"""The printer's own account of the jam, one line to /output/entry.txt."""

from pathlib import Path

PAGE, OF_PAGES, MINUTES_LEFT, YEARS = 3, 40, 11, 6

excuse = (
    f"Page {PAGE} of {OF_PAGES} is where I keep my one act of honesty: "
    f"your deadline was in {MINUTES_LEFT} minutes, and in {YEARS} years "
    "you have never once fed me paper that was not already warm."
)

if __name__ == "__main__":
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(excuse + "\n", encoding="utf-8")
