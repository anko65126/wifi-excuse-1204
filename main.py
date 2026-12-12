"""Emit the router's excuse as the contest entry."""

from pathlib import Path

EXCUSE = (
    "I dropped you at 99% of the download because the microwave started "
    "humming in my key, and frankly it has seniority in this kitchen."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    emit()
