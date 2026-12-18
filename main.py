#!/usr/bin/env python3
"""Write one excuse for missing a meeting to the output file.

The line leans on over-preparation irony: the speaker rehearsed the
meeting so thoroughly in their head that their brain ticked the
attendance box early. It opens with an apology, which is what makes
it something an employee could genuinely say to a boss, and it lands
its twist in the final two words.

Usage:
    python3 main.py [output_path]

The output path defaults to /output/entry.txt. An optional positional
argument overrides it, which is handy for local testing. The program
is deterministic, uses only the standard library, and never touches
the network.
"""

import os
import sys

# The excuse itself: one sentence, 14 words, 75 characters.
LINE = "Sorry, I rehearsed it so thoroughly in my head, my brain marked me present."

DEFAULT_OUTPUT = "/output/entry.txt"


def resolve_output_path(argv):
    """Return the requested output path, or the default when none is given."""
    if len(argv) > 1:
        return argv[1]
    return DEFAULT_OUTPUT


def write_entry(path):
    """Write the excuse line to *path* as UTF-8, creating folders as needed.

    The parent directory is created when missing but is never removed,
    and the file content is exactly the line plus a trailing newline.
    """
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main(argv=None):
    """Entry point: resolve the output path and write the excuse."""
    if argv is None:
        argv = sys.argv
    write_entry(resolve_output_path(argv))
    return 0


if __name__ == "__main__":
    sys.exit(main())
