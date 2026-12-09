"""Late Again: The One-Line Excuse-Off — entry program.

Writes one excuse for arriving late to /output/entry.txt and prints it.

The line: a specific scene (a crossing guard, four lanes, a duck family)
with a real consequence (all traffic stopped) and a closing twist
(ducks do not hurry). It stays plausible — a person walking in late
could actually say it — while twisting the stock traffic excuse into
something new, which is what the judge brief weighs first after the
laugh: believability, then freshness and specificity.
"""

import os

LINE = (
    "Traffic was fine; the problem was the crossing guard, who stopped "
    "all four lanes so a duck family could cross, and ducks do not hurry."
)


def main() -> None:
    # Enforce the bounty gate in the program itself: one line, one
    # sentence, 1 to 140 characters, not only white space. If the line
    # ever drifts past the cap, fail loudly instead of shipping an
    # entry the judge never sees.
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, gate is 1-140"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
