#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life."""

import os
from pathlib import Path

TIP = (
    "Tip: Change the smoke-detector battery now; at 3 in the morning, its "
    "low-battery chirp becomes a one-song concert demanding encores."
)


def main() -> None:
    override = os.environ.get("OUTPUT")
    if override:
        Path(override).write_text(TIP, encoding="utf-8")
        return

    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(TIP, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(TIP, encoding="utf-8")


if __name__ == "__main__":
    main()
