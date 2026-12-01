"""Fortune in One Breath entry.

Writes a single fortune-cookie line for a reader in 2026.
The line treats uncertainty as weather to prepare for,
rather than a storm to outrun.
"""

from pathlib import Path

FORTUNE = "Uncertainty is not a storm to outrun, but weather to dress for."
OUTPUT_PATH = Path("/output/entry.txt")


def write_fortune() -> None:
    if not 1 <= len(FORTUNE) <= 80:
        raise ValueError("fortune must fit the 1-80 character slip")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(FORTUNE, encoding="utf-8")


def main() -> None:
    write_fortune()


if __name__ == "__main__":
    main()
