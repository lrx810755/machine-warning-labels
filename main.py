"""One-line make.fun entry for "Machine-Written Warning Labels, One Line Each".

Running this script drops the entry line into entry.txt and nothing else:
no trailing newline, so the file holds exactly the line below.
"""

import os
from pathlib import Path

# The entry line runs 127 characters (127 bytes in UTF-8); the brief allows 1-200.
# It is kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "WARNING: Human may suddenly declare 'I read the manual' while holding the device "
ENTRY_TAIL = "upside down and pressing every button at once."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 127 bytes, no newline.
# A warning label for humans in a machine's voice, with the punchline landing
# on the last few words instead of trailing off.


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
