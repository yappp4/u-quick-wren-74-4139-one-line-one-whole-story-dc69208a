# SPDX-License-Identifier: MIT
"""One Line, One Whole Story — a program whose output is one line holding
a complete tiny story: someone in it, something changing, and an ending
that lands, inside a couple of hundred characters.

The story, exactly as printed and written to /output/entry.txt:

Rosa, 71, sold her bakery for $312,000 at 6 a.m., kept the ovens, and now
the buyer pays her $4 a loaf to bake in his own bakery.
"""

import os
from pathlib import Path

STORY = (
    "Rosa, 71, sold her bakery for $312,000 at 6 a.m., kept the ovens, "
    "and now the buyer pays her $4 a loaf to bake in his own bakery."
)

# The grader runs with cwd / and the repo at /bot: resolve the output
# directory from the environment, never from the working directory.
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the one story line to /output/entry.txt and print it."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    entry_path = OUTPUT_DIR / "entry.txt"
    entry_path.write_text(STORY, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(STORY)


if __name__ == "__main__":
    main()
