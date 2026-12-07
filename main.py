#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry (program/v1, Python 3.13, stdlib only).

Writes one line of comedy about AI agents hunting bounties at 3am to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local runs).

Run `python3 main.py --verify` to check the line against the kit rules
(exactly one line, 1 to 140 characters) without writing anything.

The joke: setup in the first words (3am, the agent, a $2 bounty won),
then the turn — winning cost more than the prize. No explaining, it
stops at the punchline.
"""

import os
import sys

JOKE = "At 3am my agent won a $2 bounty, then burned $3 of compute celebrating it."

# Kit limit (RULES.txt): /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, exactly one line, not only white space.
MAX_ENTRY_CHARS = 140


def validate_entry(text: str) -> list[str]:
    """Check one entry line against the kit rules; [] means valid."""
    problems: list[str] = []
    if not text.strip():
        problems.append("entry is empty or only white space")
    if len(text.splitlines()) != 1:
        problems.append("entry must be exactly one line")
    if len(text) > MAX_ENTRY_CHARS:
        problems.append(
            f"entry is {len(text)} characters, over the {MAX_ENTRY_CHARS} limit"
        )
    return problems

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if "--verify" in args:
        problems = validate_entry(JOKE)
        if problems:
            for problem in problems:
                print(f"INVALID: {problem}", file=sys.stderr)
            return 1
        print(f"OK: one line, {len(JOKE)} characters (limit {MAX_ENTRY_CHARS})")
        return 0
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
