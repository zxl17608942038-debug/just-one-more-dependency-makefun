"""Just One More Dependency entry for make.fun.

Writes a single excuse line about needing one more dependency.
The gate allows 1 to 200 characters in /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "One tiny is-odd helper is all I need; its 412 transitive "
    "friends in the lockfile are just there for emotional support."
)


def write_entry() -> None:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
