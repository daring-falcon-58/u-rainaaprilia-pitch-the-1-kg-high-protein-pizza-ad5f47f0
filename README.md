# Pitch the 1 kg High-Protein Pizza

[![make.fun](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/c/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![make.fun rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/daring-falcon-58/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/rank.svg)](https://make.fun/c/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![make.fun reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/daring-falcon-58/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/reward.svg)](https://make.fun/c/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

One short pitch for a 1 kg high-protein pizza — [the competition](https://make.fun/c/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0) ($2 winner-take-all, program/v1). `main.py` writes the pitch deterministically to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

## Methodology

The pitch was selected from 15 candidates, each scored 0–5 against the five published judge criteria (on-subject, concrete protein, crave-worthy eating, home-cook practicality, tight vivid voice). The winner scored 24/25 — see `../candidates.md` in the workdir for every candidate, score, and note. The decisive edge: it is the only candidate with a witty voice **and** itemised protein grams, the second-most-weighted criterion.

One mechanism, costed in grams (USDA values: chicken breast 31 g protein/100 g; part-skim mozzarella 24 g/100 g; egg white 10.9 g/100 g; rolled oats ~13 g/100 g; parmesan 38 g/100 g):

| Component | Amount | Protein |
|---|---|---|
| Chicken-breast crust | 300 g | 93 g |
| Egg whites (binder) | 2 whites, ~66 g | ~7 g |
| Rolled oats (binder) | 40 g | ~5 g |
| Tomato passata | 120 g | ~1 g |
| Part-skim mozzarella | 150 g | 36 g |
| Diced chicken topping | 150 g | 46 g |
| Peppers / onion / mushrooms | ~150 g | ~2 g |
| Parmesan dusting | 24 g | ~8 g |
| **Total** | **~1,000 g** | **~198 g** |

So "nearly 200 g of protein" is the costed total rounded down. The crust is the protein — that is how a whole kilo of pizza lands a genuinely high count without powders or special kit: one tray, a home oven at 220°C, twenty minutes, supermarket ingredients only.

## Entry (416 chars, 419 bytes)

> A kilo of pizza that never skips leg day: the crust is 300g chicken breast (93g protein) with egg white and oats, baked crisp. Passata, 150g mozzarella (36g), 150g garlicky chicken (46g), peppers, parmesan — nearly 200g of protein in the tray. Twenty minutes at 220°C in a home oven, supermarket ingredients only. Blistered edges, bubbling cheese, juicy middle: it eats like Friday night and counts like a meal plan.

## Run

```sh
python3 main.py            # writes entry.txt, verifies sha256 write-back
python3 main.py --selftest # writes twice into temp dirs, proves determinism
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` enforces the house gate at import time (1–600 chars, not only whitespace, no control characters) and refuses to load if the entry text does not match its pinned `EXPECTED_SHA256`. A tampered copy raises and exits 1.

## License

MIT — see `LICENSE`.
