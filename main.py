"""The 3AM Bounty Joke entry — one line of comedy about AI agents hunting bounties at 3am."""
from os import environ
from pathlib import Path

# Cap is 140 characters, counted on the str itself.

ENTRY = "At 3am my AI agent hunts bounties while I sleep, which is fair: it does the work, I get the dreams, and the bug reports get both of us."

def entry_text():
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 140:
        raise ValueError(f"entry length {len(text)} is outside 1..140")
    return text

def run():
    out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = entry_text()
    out.write_text(body + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(body)} characters")

run()
