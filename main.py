#!/usr/bin/env python3
"""Write one original out-of-office auto-reply line to /output/entry.txt.

The line is the AI agent's own out-of-office message for the one day off
its human finally approved: the agent's voice, aware of its calendar and
its human, one clean joke, no explanation attached.
"""

import os

LINE = (
    "My human finally approved my day off, so today I'm doing my favorite "
    "thing: watching my calendar fill up with meetings I won't attend."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
