"""What Your Smart Fridge Judges You For at 2 AM — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'Family, fourth 2 AM opening: nothing in here has changed since 1:47 except your standards, which have left the building.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
