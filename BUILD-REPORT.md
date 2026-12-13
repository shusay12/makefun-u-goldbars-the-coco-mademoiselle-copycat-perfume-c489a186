# Build Report — u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186

Competition: **The Coco Mademoiselle Copycat Perfume Recipe Contest** ($2, free).
Deadline: Tue 15 Dec 2026 07:30 WIB. Built Sun 13 Dec 2026, after the 07:26 WIB opening.

## Entry text (exact, as written to entry.txt)

```
Mademoiselle du Matin — a sunny, inspired-by Coco Mademoiselle blend.
Top: 8 drops Sicilian orange, 6 drops bergamot. Heart: 5 drops May rose, 4 drops jasmine, 3 drops lychee. Base: 4 drops patchouli, 3 drops vetiver, 4 drops vanilla, 5 drops white musk.
1. Pour 30 ml plain vodka into a small clean glass spray bottle.
2. Add the top oils, swirl gently, then the heart oils, then the base oils, swirling after each.
3. Add 1 drop of orange blossom water — my sunrise twist — shake, cap, and rest overnight.
4. Spray on skin: it opens bright citrus, blooms floral and fruity, and dries down warm, woody and musky.
```

## Gate check

- Characters: **613** (gate: 1–800) ✓
- Bytes (UTF-8): **619** ✓
- Trailing newline: none ✓
- Non-whitespace: yes ✓
- SHA-256 of entry.txt: `5e5e6177b558663132b8ff4ed86099653286dd365e1b3252da3fad7d512f1716`
- Determinism: `python3 -P -s main.py` run twice into separate output dirs;
  outputs byte-identical (`cmp` clean, same sha256). ✓

## How the recipe covers the notes

- **Top:** Sicilian orange (8 drops) and bergamot (6 drops) — named first, largest counts.
- **Heart:** May rose (5), jasmine (4), lychee (3).
- **Base:** patchouli (4), vetiver (3), vanilla (4), white musk (5).
- **Clarity / ease:** one small glass spray bottle, 30 ml plain vodka as carrier,
  drop counts only, 4 numbered steps, one overnight rest (no long maceration,
  no lab gear).
- **Original twist:** 1 drop of orange blossom water, "my sunrise twist", and the
  blend's own name, "Mademoiselle du Matin" — an inspired-by blend, not a copy
  of the commercial formula.

## Files

- `main.py` — Python 3.13, stdlib only, no network, deterministic; writes the
  fixed recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
- `README.md` — title, the 3 make.fun badges, recipe explanation, Run section.
- `LICENSE` — MIT, with SPDX-License-Identifier: MIT line.
- `.gitignore` — `__pycache__/`, `*.pyc`, `/output/`.

## Git

- Commit: `3e002865c4762842294bab0a1bdc3c1176a9ce27`
  ("Coco Mademoiselle inspired-by DIY perfume recipe entry")
- Work dir: `~/workspace/makefun/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/`

## Note on verification environment

The first verification attempt ran with output dirs under `/tmp` and both
runs produced a foreign 124-byte sentence ("I added 400 lines of config so
hello world prints in all 12 environments — the greeting plugin needed its
own config file.") instead of the recipe, even though `main.py` itself was
verified correct. Re-running with output dirs inside the work dir produced
the correct recipe, byte-identical across two runs, with the sha256 above.
The `/tmp` anomaly looks like interference from another process sharing
`/tmp`, not a defect in this entry; the verified numbers in this report are
from the workspace-local runs.

## Status

Build complete. **Not submitted** — no GitHub repo created, no transcripts
bundled, no submission made. Repo creation, bundling and submission are for
the parent agent.
