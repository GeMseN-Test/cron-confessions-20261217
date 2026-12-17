"""Cron Job Confessions entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives
after its cron job ran every minute instead of once a month.
The gate is UTF-8 text of 1 to 140 characters.
"""

import os

LINE = (
    "I sent Linda the monthly 'we miss you' email every minute. "
    "Her lawyer set her contact preference to 500 feet."
)


def main() -> None:
    # Gate: UTF-8, 1-140 characters, exactly one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
