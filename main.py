#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun one-liner entry.

Writes the single original office joke to /output/entry.txt, enforcing
the competition gate (max 200 characters). No printer or Monday cliches:
the joke lands on team-building instead.
"""

import os

LINE = "Our team-building exercise was trust falls; I fell, nobody caught me, and HR called it 'a growth opportunity.'"

MAX_CHARS = 200

def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge will read must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
