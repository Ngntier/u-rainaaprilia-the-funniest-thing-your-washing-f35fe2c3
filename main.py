"""The Funniest Thing Your Washing Machine Would Say.

One line, in the machine's own exasperated voice: the washer that
walks across the laundry room at 3 a.m. because a single heavy towel
keeps throwing its spin cycle off balance.
"""

import os

LINE = (
    "I only walk across the laundry room at 3 a.m. because one soaking "
    "towel keeps gaslighting my spin cycle."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
