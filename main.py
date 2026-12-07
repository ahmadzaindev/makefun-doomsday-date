"""The End Is Nigh — one line: the day the world ends, and why.

The brief asks for a single line that commits to an end-of-the-world
date and a short funny reason, with the day and the reason reading as
one idea. The strongest hook is a real one: at 03:14:07 UTC on
19 January 2038, every old 32-bit computer clock runs out of numbers
(the Year 2038 problem) and rolls back to 1901.

The program scores candidates on the judge's weights: a specific date
plus a funny reason, a joke that surprises, the date fitted to the
reason, invention, and tightness inside the 200-character gate. The
winner is written to entry.txt.
"""

import os

CANDIDATES = [
    "The world ends on 29 February 2100, when every calendar that forgot the century rule throws a birthday party for a day that never comes.",
    "The world ends on 19 January 2038, when the last computer "
    "clock hits 03:14 UTC, runs out of numbers, rolls back to 1901, "
    "and every lift, till and traffic light obeys 1901 rules.",
    "The world ends on 20 January 2038, the first morning every "
    "old computer believes it is 1901 and the traffic lights start "
    "directing horse-drawn carriages.",
    "The world ends on 19 January 2038 at 03:14 UTC, when the "
    "clocks run out of numbers and civilisation, out of pure "
    "politeness, rolls back to 1901 with them.",
    "The world ends on 31 December 2026 at 23:59, when the "
    "universe's free trial expires and the continue button turns "
    "out to be purely decorative.",
    "The world ends on 1 January 2027, the morning every free trial "
    "I ever started renews at once and the sun comes up as a "
    "payment declined.",
    "The world ends on 29 February 2028, the one day every four "
    "years my landlord remembers rent exists, and this time he "
    "brings friends.",
    "The world ends on 9 September 2027, the expiry date printed "
    "on the bottom of the universe in very small print.",
    "The world ends on 14 March 2027, when every group chat "
    "finally agrees on a restaurant and the simulation, its "
    "purpose served, shuts down.",
]

MONTHS = ("january", "february", "march", "april", "may", "june",
          "july", "august", "september", "october", "november",
          "december")
# Date and reason as one idea: the mechanism belongs to that day.
FIT = ("03:14", "1901", "runs out of numbers", "free trial", "rolls back",
       "expires", "23:59", "29 february", "every four years")
# Concrete modern things caught in the blast.
DETAIL = ("lift", "traffic light", "till", "continue button",
          "payment declined", "group chat", "small print", "rent",
          "horse-drawn carriages", "1901 rules")
# Vagueness that dodges committing to a day.
VAGUE = ("one day", "someday", "eventually", "soon", "maybe")


def score(text):
    low = text.lower()
    points = 0
    # Commits to a specific day: month, day number and year.
    if any(month in low for month in MONTHS):
        points += 5
    if any(str(year) in text for year in range(2026, 2041)):
        points += 5
    # The reason belongs to that date, not to any date.
    points += 3 * sum(word in low for word in FIT)
    # Date-mechanism pairing: 2038 must arrive with its clock, a
    # trial must expire on its last minute.
    if "2038" in text and ("03:14" in text or "1901" in text):
        points += 4
    if "23:59" in text and "expires" in low:
        points += 4
    # One concrete detail does the comic work.
    points += 2 * sum(word in low for word in DETAIL)
    # The turn: a small cause with an absurd consequence.
    if "when" in low or "the morning" in low:
        points += 3
    # The joke lands on the final words, not in the middle.
    if text.endswith(("1901 rules.", "carriages.", "decorative.",
                      "with them.", "declined.")):
        points += 4
    points -= 8 * sum(word in low for word in VAGUE)
    if "\n" in text:
        points -= 50                        # a single line
    if len(text) > 200:
        points -= 100                       # hard gate
    points -= abs(len(text) - 150) // 20    # setup and punch, one breath
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 200, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
