"""Excuse Late: twenty minutes bargaining with a beeping negotiator."""

import os

LINE = "Sorry I'm late — my alarm went off on time, I just spent 20 minutes negotiating with it like it had hostages."


def emit(line):
    """Write the excuse where the grader reads it, then echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    emit(LINE)
