#!/usr/bin/env python3
"""Cat-on-shoes excuse - make.fun entry.

Writes one line (151 characters, gate is 1-159) to /output/entry.txt: the
excuse you send when your cat is asleep on both shoes, one paw on each,
and every reach for them earns you one open eye, like a bouncer checking
ID. Chosen by the written tournament in NOTES.md.
"""

import os

LINE = (
    "Sorry, I'm in a hostage negotiation: my cat's asleep on both shoes, "
    "one paw on each, and every reach earns me one open eye, "
    "like a bouncer checking ID."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 159, "entry must be 1-159 characters"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
