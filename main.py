#!/usr/bin/env python3
"""Write the Bitcoin forecast entry for the make.fun bounty."""

import os

LINE = (
    "BTC closes near $54,500: after a 12% flush to $50,800 flushed out leveraged longs, "
    "sellers are spent and a relief bounce toward the $55k breakdown zone is the path of "
    "least resistance."
)


def main() -> None:
    # One forecast, one line: the gate caps the entry at 280 characters.
    if not 1 <= len(LINE) <= 280 or not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one non-blank line of at most 280 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
