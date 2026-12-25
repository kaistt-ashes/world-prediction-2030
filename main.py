"""Funniest One-Line World Prediction for 2030.

Writes one funny yet eerily plausible plain-text prediction about
everyday human life in 2030 to /output/entry.txt.
"""

import os

LINE = (
    "In 2030, married couples will stop arguing about chores and start "
    "arguing about whose AI assistant promised the other's it would do them."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
