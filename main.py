#!/usr/bin/env python3
"""Emit the one line to your boss that you'd never actually send."""

import argparse
import os
import sys

ENTRY = "I don't mind the work; I mind that every 'quick sync' you schedule is just you forwarding your anxiety with a calendar invite."


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the entry line to a text file."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be one non-empty line", file=sys.stderr)
        return 1

    try:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
        os.chmod(args.output, 0o644)
    except OSError as exc:
        print(f"error: could not write entry: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} characters to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
