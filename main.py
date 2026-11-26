"""The Moon Finally Answers Back — one line from the Moon.

The bounty asks for a single line, 1 to 240 characters, that the Moon
says back to everyone who has ever stared up at it: an answer to the
wishes, the howls and the late-night promises. The line below gives the
Moon a weary, funny voice — after centuries of being howled at and
wished upon, it finally points out that nobody ever asked how its own
night was going.

Running this program writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when that variable is unset).
"""

import os
from pathlib import Path

ENTRY = (
    "You spent centuries howling at me, wishing on me — "
    "and never once asked how my night was going."
)


def get_entry() -> str:
    """Return the line exactly as it should be judged."""
    return ENTRY


def write_entry() -> Path:
    """Write the line to entry.txt with no trailing newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(get_entry(), encoding="utf-8")
    return target


def main() -> None:
    target = write_entry()
    print(f"Wrote {len(get_entry())} characters to {target}")


if __name__ == "__main__":
    main()
