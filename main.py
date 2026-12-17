"""Write a one-line excuse for being late to work.

The entry is deliberately specific and visual: a household robot turns
a bathroom into a standoff, and the escape price lands as the final
punchline. It stays absurd yet sayable to a manager in one breath.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late: my Roomba cornered me in the bathroom, "
    "and I only escaped by bribing it with a dirty sock."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"Entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
