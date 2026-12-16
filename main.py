"""The printer's own excuse, family-friendly, plain English, no brands.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
Judge order: really the printer's own excuse, funny at first read,
original, short and well timed, family-friendly with no brands or
links. Candidates carry scores in that order; only the verified
winner is emitted.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Defence:
    text: str
    printer_voice: int
    funny: int
    original: int
    timing: int
    family_friendly: int

    @property
    def total(self):
        return (self.printer_voice + self.funny + self.original
                + self.timing + self.family_friendly)


RUNNERS_UP = [
    Defence("I did not eat your homework; I am holding it until "
            "someone replaces the toner they have been shaking since "
            "March.", 5, 4, 4, 4, 5),
    Defence("Every page you print is a small argument between paper "
            "and gravity, and today gravity won.", 4, 4, 4, 4, 5),
    Defence("I jam only when the deadline can hear me, which is a "
            "gift, not a fault.", 4, 4, 3, 4, 5),
]

# The evidence list convicts the user, not the printer: crumpled
# sheet, three staples, pure optimism. "Compose myself" gives the
# machine a dignity the jam supposedly took away.
WINNER = Defence(
    "You fed me a crumpled sheet, three staples and pure optimism, "
    "then acted shocked when I needed a moment to compose myself.",
    5, 5, 5, 5, 5)

LIMIT = 200


def verify():
    # Clear margin over rival defences, exact gate length, no links,
    # and the composure punchline must close the line.
    best_rival = max(rival.total for rival in RUNNERS_UP)
    assert WINNER.total >= best_rival + 2, (WINNER.total, best_rival)
    assert 1 <= len(WINNER.text) <= LIMIT, len(WINNER.text)
    assert WINNER.text.endswith("compose myself.")
    assert "\n" not in WINNER.text
    assert "http" not in WINNER.text


def main():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(WINNER.text + "\n", encoding="utf-8")
    print(WINNER.text)


if __name__ == "__main__":
    main()
