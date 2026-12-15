#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line: Your Houseplant Finally Speaks.

Writes the houseplant's first sentence to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
from pathlib import Path

LINE = (
    "You named me Greg, introduced me to dates as your quiet roommate, "
    "and watered me only out of guilt — I have notes."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
