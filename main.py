"""The printer's own excuse, family-friendly, plain English, no brands.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
The judge weighs, in order: really the printer's own excuse, then funny at first read, original, short and well timed, family-friendly with no brands or links.

Runner-up candidates were scored 1-5 on each criterion in that order;
only the winning text below is written out.
"""

import os

RUNNERS_UP = {
    'I did not eat your homework; I am holding it until someone replaces the toner they have been shaking since March.': (5, 4, 4, 4, 5),
    'Every page you print is a small argument between paper and gravity, and today gravity won.': (4, 4, 4, 4, 5),
    'I jam only when the deadline can hear me, which is a gift, not a fault.': (4, 4, 3, 4, 5),
}

WINNER = 'You fed me a crumpled sheet, three staples and pure optimism, then acted surprised when I needed a moment to compose myself.'


def main():
    assert 1 <= len(WINNER) <= 200
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(WINNER + "\n")
    print(WINNER)


if __name__ == "__main__":
    main()
