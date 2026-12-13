"""Write one short, simple DIY perfume recipe to /output/entry.txt.

The recipe is "Mademoiselle du Matin", an original inspired-by blend in the
spirit of Coco Mademoiselle, built from its public notes and simple enough
for a beginner to mix at home in an afternoon with ordinary ingredients:

- Top: Sicilian orange and bergamot (bright citrus opening).
- Heart: May rose, jasmine and lychee (floral, lightly fruity bloom).
- Base: patchouli, vetiver, vanilla and white musk (warm, woody, musky
  dry-down).

The recipe is a fixed text, so running this program twice produces
byte-identical output. Python 3.13, standard library only, no network.
The gate requires 1 to 800 characters of non-blank UTF-8 text; the entry
is validated against those bounds before it is written.
"""

import os

# The recipe text, kept as named segments so the note pyramid is easy to
# audit against the public notes: the top (citrus), the heart (floral and
# fruity), the base (warm, woody, musky), then four ordered steps a beginner
# can follow in one afternoon. The wording below is the entry itself and
# must not change: any edit here changes the judged text.
INTRO = "Mademoiselle du Matin \u2014 a sunny, inspired-by Coco Mademoiselle blend.\n"
TOP_NOTES = "Top: 8 drops Sicilian orange, 6 drops bergamot. "
HEART_NOTES = "Heart: 5 drops May rose, 4 drops jasmine, 3 drops lychee. "
BASE_NOTES = "Base: 4 drops patchouli, 3 drops vetiver, 4 drops vanilla, 5 drops white musk.\n"
STEP_1 = "1. Pour 30 ml plain vodka into a small clean glass spray bottle.\n"
STEP_2 = "2. Add the top oils, swirl gently, then the heart oils, then the base oils, swirling after each.\n"
STEP_3 = "3. Add 1 drop of orange blossom water \u2014 my sunrise twist \u2014 shake, cap, and rest overnight.\n"
STEP_4 = (
    "4. Spray on skin: it opens bright citrus, blooms floral and fruity, "
    "and dries down warm, woody and musky."
)

ENTRY = (
    INTRO
    + TOP_NOTES
    + HEART_NOTES
    + BASE_NOTES
    + STEP_1
    + STEP_2
    + STEP_3
    + STEP_4
)


# Gate bounds from the competition rules: entry.txt must be UTF-8 text of
# 1 to 800 characters, not only white space.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 800


def validate_entry(text: str) -> None:
    """Fail loudly, before writing, if the entry would fail the gate."""
    if len(text) < MIN_ENTRY_CHARS:
        raise SystemExit(
            f"entry is empty: need at least {MIN_ENTRY_CHARS} character(s)"
        )
    if len(text) > MAX_ENTRY_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_ENTRY_CHARS} "
            "character gate limit"
        )
    if not text.strip():
        raise SystemExit("entry is only white space: the gate requires text")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
