"""Smart fridge, fourth 2 AM opening: the group-chat verdict.

One fixed sentence (120 chars) goes to entry.txt: the premise up
front, the 1:47 detail for specificity, and the punchline saved
for the final words.
"""

import os
from pathlib import Path

ENTRY = (
    "Family, fourth 2 AM opening: nothing in here has changed since 1:47 "
    "except your standards, which have left the building."
)


def emit() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    if destination.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt round-trip mismatch")
    print(f"fridge verdict verified ({len(ENTRY)} chars) -> {destination}")
    return destination


if __name__ == "__main__":
    emit()
