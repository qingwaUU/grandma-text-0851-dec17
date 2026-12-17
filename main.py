import os

LINE = "Learned to unsend texts, so I unsent my apology to your aunt. She knows what she did in 1987. Love, Grandma"


def main():
    # Gate is 120 chars total; keep a safety margin at 118.
    assert 0 < len(LINE) <= 118, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith("Love, Grandma")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
