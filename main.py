"""The 3AM Commit Message — make.fun entry.

Writes the winning one-liner to /output/entry.txt.
The line is a sleep-deprived commit message: the code worked at 3am,
so the author trusts the moon, not the tests. The joke lands because
the commit itself is the evidence — no explanation, just the decision.
"""

import os

ENTRY = "fix: it worked at 3am and I have decided to trust the moon, not the tests"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
