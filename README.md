# kitchen-libre-perfume-recipe

[![make.fun competition](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![make.fun rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/verrydimah-cpu/kitchen-libre-perfume-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![make.fun reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/verrydimah-cpu/kitchen-libre-perfume-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

A short, beginner-friendly DIY perfume recipe inspired by Libre's public
notes — an original inspired-by interpretation, not a proprietary formula.
One small 20 g bottle, every ingredient weighed in grams at a kitchen table:

> Libre-Inspired Kitchen Perfume (20g bottle, original interpretation)
> Weigh (g) — top: lavender oil 0.70, mandarin oil 0.30, blackcurrant accord 0.15, petitgrain oil 0.25; heart: lavender (same oil, bridging top), orange blossom accord 0.45, jasmine accord 0.40; base: musk accord 0.55, vanilla accord 0.35, cedarwood oil 0.20, ambergris accord (ambroxan) 0.25; plus perfumer's alcohol 16.40. Total 20.00g (18% fragrance; 'accord' = premixed blend).
> Mix: on a 0.01g scale, add base, heart, then top to a glass bottle, pour in the alcohol, cap, shake 30 seconds. Let it mature (macerate) dark and cool 2 weeks, shaking daily the first week; rest 2 days, then spray.
> Patch-test on inner elbow; wait 24h before wearing.

Gram-sum verification (in entry order — top, heart, base, alcohol):
0.70 + 0.30 + 0.15 + 0.25 + 0.45 + 0.40 + 0.55 + 0.35 + 0.20 + 0.25 +
16.40 = 20.00 g, exactly the stated bottle total
(3.60 g fragrance = 18% in perfumer's alcohol). `main.py` encodes this as
an assert, along with the 1–800 character UTF-8 gate, and fails loudly if
either check breaks.

## Run

```bash
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/lib-out python3 main.py
```

This writes the recipe to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default
`/output`), reads it back to verify, and prints the character count and
gram sum.

Entry for the make.fun bounty:
https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e
