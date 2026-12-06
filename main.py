#!/usr/bin/env python3
"""Write one line -- a cat's name and why it is called that -- to entry.txt."""

import os

LINE = "Biscuit, because he kneads the same cushion every night at two in the morning like he's still trying to bake it."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    if not LINE or len(LINE) > 280 or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be one line of 1 to 280 characters")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
