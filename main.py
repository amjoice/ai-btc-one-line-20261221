import os

LINE = (
    "Bitcoin will outperform AI stocks over the next 12 months: AI must "
    "re-earn perfection every quarter, while Bitcoin is fixed supply "
    "meeting new money."
)
assert 1 <= len(LINE) <= 180


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
