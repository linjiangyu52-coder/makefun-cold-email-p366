#!/usr/bin/env python3
"""Mirror, Math, Micro-Yes: a reusable cold email formula.

Writes the entry text (at most 1000 characters) to /output/entry.txt.
The formula works for any product: mirror the prospect's own trigger,
show one measured result, then ask for a one-word reply.
"""

import os

ENTRY = """Mirror, Math, Micro-Yes — fill every bracket; delete any line you can't verify.

SUBJECTS (pick one)
1. [Name], [trigger] at [Company]?
2. [Peer] cut [pain] by [number]
3. Idea for [team]'s [workflow]
4. [Outcome] in [timeframe]?
5. [Company] + [product category]

Hi [Name],

Saw "[their exact words]" in [post / hire / launch] — that usually means [team] is hitting [specific friction] before [deadline]. [Peer company] used [product] to [result: number + unit] in [timeframe], without [usual hassle].

Reply "map" and I'll send a 3-line teardown of how [Company] could do the same. No call unless the teardown earns one.

[Your name]

FOLLOW-UP (day 3)
[Name], still worth mapping? Reply "map" and I'll send the 3 lines today; reply "later" and I'll return in [month].

BREAKUP (day 10)
Closing the loop, [Name]. If [pain] resurfaces, reply "map" anytime and I'll pick this up.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
