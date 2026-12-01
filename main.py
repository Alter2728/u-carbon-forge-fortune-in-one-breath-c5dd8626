"""Fortune in One Breath.

Writes one fortune-cookie line to /output/entry.txt for a person living
in 2026: amid constant refresh, keep one true thing unrefreshed.
"""

from pathlib import Path

ENTRY = "When everything refreshes, keep one true thing unrefreshed."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
