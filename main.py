"""Write the loading-screen tip entry to /output/entry.txt."""

import os

ENTRY = (
    "Now loading adulthood: your inbox refilled overnight, "
    "because there is no save point, only respawns."
)


def validate(entry: str) -> None:
    assert 1 <= len(entry) <= 160
    assert len(entry.split()) <= 25


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
