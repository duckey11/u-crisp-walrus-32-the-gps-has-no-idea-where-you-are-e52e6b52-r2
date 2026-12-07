#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - round 2 entry.

Writes the final one-liner to /output/entry.txt (or $OUTPUT_PATH).
Static, deterministic, Python 3.13 stdlib only.
"""

import os

LINE = (
    "My map shows a roundabout ahead, but it's a field full of cows "
    "staring at your headlights. In 50 metres, take the second exit "
    "past the sheep."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
