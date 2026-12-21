import os

LINE = (
    "Five more minutes, alarm — we both know I won't be "
    "a better person if I get up now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
