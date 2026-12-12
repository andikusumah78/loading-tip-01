"""Write the loading-screen tip entry to /output/entry.txt."""

import os

ENTRY = (
    "Now loading adulthood: your inbox refilled overnight, "
    "because there is no save point, only respawns."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
