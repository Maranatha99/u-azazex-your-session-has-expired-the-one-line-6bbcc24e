"""Writes the one-line entry: the expired-session notice, rewritten to hurt."""

import os

LINE = (
    "Please log in again. Your session expired for your security, and "
    "your unsaved work is now safe from everyone \u2014 especially you."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
        fh.write("\n")


if __name__ == "__main__":
    main()
