#!/usr/bin/env python3
"""Write one line defending a weird food combo to /output/entry.txt.

The line is fixed text: soy sauce on vanilla ice cream, defended by the
salt-and-umami mechanism that makes salted caramel work — the same job,
colder and cheaper, with the joke landing on the last phrase. The program
writes it byte for byte, deterministically, with mode 0644 so the grader
can read it. No randomness, no network, no environment input.
"""

import os

ENTRY = "Soy sauce on vanilla ice cream isn't a stunt \u2014 salt and umami do salted caramel's job, only colder, cheaper, and without the marketing department."


def main() -> None:
    assert 0 < len(ENTRY) < 200, "entry must be 1-199 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
