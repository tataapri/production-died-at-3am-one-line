#!/usr/bin/env python3
"""One Line on Why Production Died at 3 AM.

Writes a single line explaining why production went down at 3 AM to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Python 3.13, standard library only.
"""

import os

ENTRY = (
    "At 3 AM a cron job nobody has owned since 2019 woke up, "
    "dropped the sessions table, and went back to sleep."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
