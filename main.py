"""Umbrella Vanishing entry, first draft after team review.

Umbrella voice with a grievance: a summer as a walking stick earns
a retirement on a taxi floor.
"""

import os

LINE = (
    "I did not vanish in the rain; I retired to a taxi floor after "
    "you used me as a walking stick all summer."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
