"""The Agent's Uh-Oh: one word an agent says when it has no idea what to do.

The word is "undefined": the value a program holds when it has no idea,
spoken aloud as a confession. Deadpan machine literalism -- the agent
answers with its own null state instead of stalling in silence.

Writes exactly one word to /output/entry.txt. Deterministic, stdlib-only,
no network, no randomness, no clock.
"""

import os

WORD = "undefined"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
