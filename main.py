#!/usr/bin/env python3
"""The umbrella that stayed in the taxi tells its side.

Phone, keys, coffee: the human remembered all three.
The umbrella ranked fourth, so it stayed for the ride.
This program writes that one line to entry.txt and
prints it. Nothing else happens: no network calls,
no randomness, no secrets, no extra files.
"""

import os

# Voice check: wounded, dry, specific. A ranked list
# is funnier than a generic lost-property complaint,
# because everyone has left something in a taxi and
# everyone knows exactly what they grabbed first.
# The twist lands in the last clause: staying was
# a choice, not an accident. 117 characters, well
# inside the 280-character gate for this contest.
# Revision note: tightened the docstring after the
# first submission so the file reads like the entry
# sounds. The line itself is unchanged.
ENTRY = "I was in the taxi. You remembered your phone, your keys, and your coffee — I ranked fourth, so I stayed for the ride."


def main():
    # The judge reads entry.txt from the output dir.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Keep the output readable by the grader user.
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
