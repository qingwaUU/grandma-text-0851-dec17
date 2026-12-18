"""Home in Nine Minutes — one-line entry, attempt 2.

Joke mechanism: grandma reports jury duty like a weather update, then
the middle sentence quietly convicts her own son — she can spot a liar
because she raised one. The court sending her home in nine minutes is
the button, and the warm sign-off lands right after the insult.
"""

import os

LINE = (
    "Jury duty today. Told them I can spot a liar — I raised your "
    "father. Home in nine minutes. Love, Grandma"
)


def validate(line):
    # Gate is 120 chars total; keep a safety margin at 118.
    assert 0 < len(line) <= 118, len(line)
    assert "\n" not in line and line == line.strip()
    assert line.endswith("Love, Grandma")
    assert "jury" in line.lower() and "nine minutes" in line
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
