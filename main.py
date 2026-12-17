#!/usr/bin/env python3
"""An umbrella explains it stayed in the taxi: the human remembered phone, keys and coffee, it ranked fourth, so it stayed for the ride.

Writing that line to entry.txt in the output directory, and
printing it, is the whole job.
"""

import os

# Taxi scene, ranked list, dry twist: phone, keys, coffee remembered, umbrella fourth.
# The umbrella voice is wounded and specific, not a generic lost-property joke.
# One line, well inside the 280-character gate.
# One entry, one line, no network, no randomness, no secrets.
# The output file is the entry the judge reads.
ENTRY = "I was in the taxi. You remembered your phone, your keys, and your coffee — I ranked fourth, so I stayed for the ride."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
