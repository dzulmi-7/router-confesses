import os

LINE = "I drop connection 9pm every night not because I'm broken, but I've seen search history and I need you go outside."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
