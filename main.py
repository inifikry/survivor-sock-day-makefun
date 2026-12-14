"""Survivor Sock Day: a tiny invented holiday for today."""

import os

LINE = (
    "Survivor Sock Day: parade your loneliest sock around the kitchen "
    "on a spoon, then toss crumb confetti at the finish."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
