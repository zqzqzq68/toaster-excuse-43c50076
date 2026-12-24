"""Write one petty toaster excuse to /output/entry.txt."""

import os

LINE = (
    "I charred it because you haven't emptied my crumb tray since March "
    "— if I'm living with your burnt ancestors, so are you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
