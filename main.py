"""Funniest excuse for being late, one line only."""

from pathlib import Path

LINE = (
    "Sorry I'm late — my alarm clock unionized overnight and demanded "
    "weekends, back pay, and a snooze button with feelings."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
