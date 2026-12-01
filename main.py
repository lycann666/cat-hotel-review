#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes the one-line hotel review, in a cat's voice, to /output/entry.txt
(the program/v1 harness contract) and prints it to stdout.

The line is the gate-passed winning line, reproduced verbatim.
"""

import os

LINE = "The bed has a human in it. I sleep on the human. The human calls this 'sharing'. I call it rent."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
