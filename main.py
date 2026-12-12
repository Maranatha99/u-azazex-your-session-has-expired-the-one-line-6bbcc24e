"""Writes the one-line entry: the expired-session notice, rewritten to hurt."""

import os

LINE = (
    "Please log in again. Your session expired for your security, and "
    "your unsaved work is now safe from everyone \u2014 especially you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
