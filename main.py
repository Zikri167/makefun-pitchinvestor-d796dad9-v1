#!/usr/bin/env python3
"""Write the whole exchange with The Investor to /output/entry.txt.

Standard library only, no network. Falls back to ./entry.txt when
/output is not writable (local runs).
"""

import os
import sys

EXCHANGE = """HangarPaper. I track airworthiness directives and 100-hour inspections for flight-school airplanes from their logbooks, so no plane sits grounded for a paper surprise.
Price: $45 per plane per month, grounded-by-surprise month free
The Investor, 68 out of 100 so far: When a due item falls on a Saturday with no mechanic free, what does your warning actually tell the chief instructor to do?
I answered: It never first warns on Saturday: I flag at 25 flight hours or 14 days left, whichever comes first, so a Saturday due date is seen the week before. The warning says: pull this tail Friday evening, move Saturday students to the next plane, mechanic booked Monday 8 a.m. A 100-hour may legally overrun 10 hours only en route to inspection, and an AD gets no grace, so I treat both as Friday deadlines.
The Investor, 86 out of 100: You checked the grace rules before the Saturday, so I will stop looking for the mistake in the calendar."""


def main() -> int:
    text = EXCHANGE.strip() + "\n"
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
