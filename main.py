"""A grandma reports her pickleball win in the family chat.

The humor comes from the mismatch between the warm sign-off and the
ruthless score: she did not just win, she shut out a man decades younger
without dropping a single point. When he asks for her secret, the answer
is not training or talent but decades of raising five kids who all needed
the same single bathroom at the same time. That daily scramble built the
reflexes, positioning, and competitive streak that now show up on the
court. The flat, matter-of-fact delivery sells it: "no mercy" lands like a
household rule, and then "Love, Grandma" softens it back into a sweet
family update, which makes the brag funnier.
"""

import os

LINE = (
    "Pickleball update: beat a 34-year-old 11-0. He asked my secret. "
    "Five kids, one bathroom, no mercy. Love, Grandma"
)


def validate():
    assert 0 < len(LINE) <= 118, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "line must not contain a newline"
    assert LINE == LINE.strip(), "line must be stripped"
    assert LINE.endswith("Love, Grandma"), "line must end with 'Love, Grandma'"
    assert "pickleball" in LINE.lower(), "line must mention pickleball"
    assert "one bathroom" in LINE, "line must mention one bathroom"
    assert "11-0" in LINE, "line must mention the 11-0 shutout"
    assert "34-year-old" in LINE, "line must mention the 34-year-old opponent"


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
