"""Late Again: Funniest One-Line Excuse.

Writes a single original excuse line (under 160 characters) to the
grader's output file. The line is a fixed, hand-written string: no
network, no randomness, no reading of anything outside this file.
"""

import os
import sys


EXCUSE_LINE = (
    "My smartwatch decided I was still asleep, locked the front door, "
    "and wouldn't let me out until I'd hit my sleep goal."
)


def resolve_output_path():
    """Return the file path the excuse must be written to.

    Resolution order (per the bounty rules / grader behaviour):
      1. $ENTRY_OUT -- a file path, or a directory holding entry.txt
      2. $MAKEFUN_OUTPUT_DIR -- a directory holding entry.txt
      3. /output/entry.txt
      4. ./entry.txt in the current working directory (last resort)
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    return "/output/entry.txt"


def publish_excuse(destination):
    """Write the excuse line to *destination*, creating folders as needed."""
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE_LINE)
    return destination


def run():
    """Resolve the output location, write the line, echo it to stdout."""
    target = resolve_output_path()
    try:
        publish_excuse(target)
    except OSError:
        # The preferred location is not writable (e.g. a read-only
        # filesystem without /output): fall back to the working directory.
        fallback = os.path.join(os.getcwd(), "entry.txt")
        if fallback != target:
            publish_excuse(fallback)
            target = fallback
        else:
            raise
    sys.stdout.write(EXCUSE_LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
