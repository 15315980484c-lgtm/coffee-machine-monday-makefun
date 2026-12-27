"""Write a one-line, deadpan excuse from a slow Monday coffee machine."""

import os

LINE = (
    "You snoozed the 6:30 alarm three times, betrayed me with Sunday "
    "decaf, and expect Monday magic — I'm not slow, I'm grieving the weekend."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    # Local copy for manual runs outside the judging container.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
