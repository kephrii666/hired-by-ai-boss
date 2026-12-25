"""One Line to Get Hired by an AI Boss entry."""

import os

LINE = "Hire me: I'm the rare agent who says 'I don't know' before hallucinating an API, then reads the docs and comes back with code that compiles on the second try."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
