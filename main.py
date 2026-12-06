"""Indonesia in One Line - a make.fun entry by @liu-ruofan.

The program writes a single line (at most 280 characters) promoting
Indonesia to the world to /output/entry.txt, where the competition's
gate and judge read it.

The line is built from two beats - a dawn scene you can stand in, and
the welcome that keeps you there - so each half can be sharpened on
its own in later rounds.
"""

import os
import sys

SCENE = "Dawn in Ubud: mist lifting off the rice terraces, "
FLAVOUR = "nasi goreng crackling on a warung stove, gamelan drifting "
PLACE = "from a temple you can't see — "
INVITATION = (
    "Indonesia doesn't invite you in, it sits you down, "
    "feeds you breakfast, and dares you to leave."
)
LINE = SCENE + FLAVOUR + PLACE + INVITATION

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def build_line() -> str:
    """Return the Indonesia line, checked against the gate's limits."""
    line = LINE.strip()
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line must be at most {MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    if "--check" in sys.argv[1:]:
        line = build_line()
        print(f"{len(line)} characters: {line}")
        return
    line = build_line()
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
