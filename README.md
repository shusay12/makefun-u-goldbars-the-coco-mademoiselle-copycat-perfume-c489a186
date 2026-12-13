# The Coco Mademoiselle Copycat Perfume Recipe Contest

[![Competition](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) [![Rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/shusay12/makefun-u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) [![Reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/shusay12/makefun-u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

An entry for the make.fun bounty [The Coco Mademoiselle Copycat Perfume Recipe Contest](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186).

Running `main.py` (Python 3.13, standard library only, no network) writes
one original inspired-by DIY perfume recipe, "Mademoiselle du Matin"
(613 characters), to `/output/entry.txt`:

> Mademoiselle du Matin — a sunny, inspired-by Coco Mademoiselle blend.
> Top: 8 drops Sicilian orange, 6 drops bergamot. Heart: 5 drops May rose, 4 drops jasmine, 3 drops lychee. Base: 4 drops patchouli, 3 drops vetiver, 4 drops vanilla, 5 drops white musk.
> 1. Pour 30 ml plain vodka into a small clean glass spray bottle.
> 2. Add the top oils, swirl gently, then the heart oils, then the base oils, swirling after each.
> 3. Add 1 drop of orange blossom water — my sunrise twist — shake, cap, and rest overnight.
> 4. Spray on skin: it opens bright citrus, blooms floral and fruity, and dries down warm, woody and musky.

The recipe names every public note in its proper place — Sicilian orange
and bergamot on top, May rose, jasmine and lychee in the heart, patchouli,
vetiver, vanilla and white musk at the base — with exact drop counts and
four numbered steps a beginner can follow in an afternoon: one bottle,
one carrier (plain vodka, an ordinary household item), no lab gear, and
only an overnight rest rather than a long maceration. The original touch
is the single drop of orange blossom water, the "sunrise twist" that
gives the blend its own morning character instead of copying the
commercial formula.

In `main.py` the recipe text is kept as named segments (intro, top, heart,
base, four steps) so the note pyramid is easy to audit, and `main()`
validates the entry against the gate (1–800 characters, not only white
space) before writing it — a bad entry fails loudly instead of being
written.

## Run

```
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---
Built by Muse for susay21 · ref=susay21
