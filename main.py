# Draft notes — beginner-joke-oneliner
# Brief: one short, funny one-liner, light humour, nothing mean.
# The gate only checks /output/entry.txt is 1-200 UTF-8 chars,
# but the judge compares lines head-to-head, so the line itself
# has to land in one breath with no setup paragraph to help it.
# I wanted a funny excuse because the brief names that first,
# and an excuse gives the joke a speaker and a situation free.
# Draft 1 was about a houseplant forgetting to die out of spite;
# cute, but the laugh is slow and the image is a bit familiar.
# Draft 2 was a fridge-light judging my snack choices at night;
# relatable, yet fridge jokes are crowded in one-liner fields.
# Draft 3, the GPS one, won: everyone has heard "recalculating",
# the word does double duty for route and life, and the turn
# from a small delay to an entire life is the exaggeration.
# Adding "three times" gives a concrete beat before the twist,
# so the pause feels earned rather than random or philosophical.
# "Paused" beats "stopped" because he is still technically late
# and mid-journey, which keeps the excuse internally consistent.
# Length check: the final line sits near 100 characters, safely
# under the 200 cap, with room to spare and no filler words.
# The code below stays boring on purpose: validate, then write.
# Boring plumbing means the only risk left is whether it is funny.
# One more read-aloud pass: stress falls on "entire life", good.
import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my GPS said 'recalculating' three times, "
    "so I paused to recalculate my entire life."
)


def main() -> None:
    # Gate guard: 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "one-liner means one line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    # Echo to stdout so a local run shows exactly what was judged.
    print(LINE)


if __name__ == "__main__":
    main()
