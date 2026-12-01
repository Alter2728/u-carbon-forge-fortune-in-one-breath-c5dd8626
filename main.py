"""Fortune in One Breath.

Writes one fortune-cookie line to /output/entry.txt for a person living
in 2026: dress for uncertainty instead of trying to outrun it.
"""

from pathlib import Path

ENTRY = "Uncertainty is not a storm to outrun, but weather to dress for."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
