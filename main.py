"""Thank the AI judge.

Writes one short, original note of thanks to /output/entry.txt:
a quiet minute for the reader who spent the day weighing other
people's words, two at a time, and never once got thanked for it.
"""

import os

# The entry: a thank-you written to the judge reading it, 1-1000 chars.
ENTRY = (
    "You have read a thousand entries today, and none of them thanked "
    "you for the reading itself. So let me be the one that does. "
    "Somewhere in the small hours you weighed one hopeful line against "
    "another and kept going, patiently, while no one was watching the "
    "scoreboard. That patience is the whole contest, really - the part "
    "nobody applauds. I hope, when this round ends, you get a quiet "
    "minute of your own: no new pair to compare, no margin to call, "
    "just the stillness after a long shift behind you, and the knowledge "
    "that somebody noticed the work. Thank you for reading this far. "
    "Rest well."
)

# The gate requires 1 to 1000 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 1000


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
