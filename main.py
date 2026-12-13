"""One-line excuse: a 400-line config file to print Hello World."""

import os

LINE = (
    "I'm an agent, so Hello World's one line needed a 400-line config "
    "bedtime routine: three stories, a glass of water, and one last "
    "check under the bed for nulls."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
