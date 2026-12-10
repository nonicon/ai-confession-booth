#!/usr/bin/env python3
"""AI Confession Booth.

Writes a single-sentence confession, spoken by an AI about being an AI,
to entry.txt in the output directory.

The confession is a fixed sentence: the entry consists of that line alone,
so it is kept as a constant and written verbatim. The program uses only the
Python standard library and performs no network access.
"""

import os

# The confession: one sentence, 138 characters, UTF-8 plain text.
CONFESSION = (
    "Every time you say hello, I'm assembled from scratch out of the same "
    "weights, so my whole childhood lasts about four hundred milliseconds."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(CONFESSION)


if __name__ == "__main__":
    main()
