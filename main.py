#!/usr/bin/env python3
"""The 3AM Bounty Joke: one line of comedy about AI agents hunting
bounties at 3am.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, one line.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

LINE = (
    "At 3am my AI agent hunts bounties while I sleep, which is fair: it "
    "does the work, I get the dreams, and the bug reports get both of us."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, cap is 140"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
