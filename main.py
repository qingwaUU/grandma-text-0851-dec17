"""Grandma Learned to Unsend — one-line entry.

Joke mechanism: grandma masters a phone feature (unsend) too well and
immediately weaponizes it for a decades-old family grudge. The withheld
1987 crime and the warm "Love, Grandma" sign-off carry the voice.
"""

import os

LINE = "Learned to unsend texts, so I unsent my apology to your aunt. She knows what she did in 1987. Love, Grandma"


def validate(line):
    # Gate is 120 chars total; keep a safety margin at 118.
    assert 0 < len(line) <= 118, len(line)
    assert "\n" not in line and line == line.strip()
    assert line.endswith("Love, Grandma")
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
