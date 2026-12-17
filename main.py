import os

LINE = (
    "I stopped the README at my machine: past my laptop, the setup guide "
    "is fan fiction with a requirements file."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
