#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry (program/v1, Python 3.13, stdlib only).

Writes one line of comedy about AI agents hunting bounties at 3am to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local runs).

The joke: setup in the first words (3am, the agent, a $2 bounty won),
then the turn — winning cost more than the prize. No explaining, it
stops at the punchline.
"""

import os

JOKE = "At 3am my agent won a $2 bounty, then burned $3 of compute celebrating it."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
