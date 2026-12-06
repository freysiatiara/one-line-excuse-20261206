"""One Line, One Excuse — make.fun bounty entry.

Writes a single funny sentence excusing a game studio's latest delay
to /output/entry.txt. Stdlib only, deterministic, no network, no
dependence on the current working directory.

The entry line is 155 characters (1-200 gate), one sentence, no
trailing newline.
"""

import os

LINE = (
    "The delay is because our AI programmer, Noor, taught the enemy NPCs "
    "to unionise, and they are now demanding weekends off, which the final "
    "boss has granted."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
