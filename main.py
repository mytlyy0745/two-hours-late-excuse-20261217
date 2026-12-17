#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — entry writer.

Joke structure, revised draft:
- Open with a direct apology to the boss so the stakes are clear.
- Revision: three alarms prove he genuinely tried to wake up,
  which makes the failure funnier than one lazy snooze.
- Escalate further: the alarms unionize and demand weekends,
  turning a bedroom mishap into a tiny labour dispute.
- The pillow then signs their two-hour extension like management
  caving to a strike, so the delay has an official paper trail.
- Close outnumbered and coming now: defeated, but finally moving.
That escalation chain — effort, revolt, signed extension —
is tighter and more visual than a single bargaining pillow.
"""

ENTRY = "Sorry boss, I set three alarms; all three unionized, demanded weekends, and my pillow signed their two-hour extension. I'm coming now, outnumbered!"
CAP = 180
MAX_WORDS = 25


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY.split()) <= MAX_WORDS, "entry exceeds word limit"
    text = ENTRY + "\n"
    assert len(text) <= CAP, "entry exceeds character cap"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(ENTRY)
    print(f"{len(text)} characters (including newline), {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
