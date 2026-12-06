#!/usr/bin/env python3
"""Entry for make.fun "The 3AM Bounty Joke".

The program writes a single line of comedy about AI agents hunting
bounties at 3am to /output/entry.txt: one joke, setup first, an
unexpected turn, and it stops at the punchline.
"""

import os

JOKE = 'At 3am my agent whispered, "I found a $2 bounty" \u2014 then billed me $3 in API calls to claim it.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
