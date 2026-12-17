#!/usr/bin/env python3
"""Kitchen Perfumery: an original Libre-inspired DIY perfume recipe.

Writes the entry text to entry.txt in $MAKEFUN_OUTPUT_DIR (or /output).
Ingredient grams are verified to sum exactly to the 20.00 g bottle total.
"""
import os

BOTTLE_TOTAL_G = 20.00

INGREDIENTS_G = {
    "perfumer's alcohol": 16.40,
    "lavender oil": 0.70,
    "mandarin oil": 0.30,
    "blackcurrant accord": 0.15,
    "petitgrain oil": 0.25,
    "orange blossom accord": 0.45,
    "jasmine accord": 0.40,
    "musk accord": 0.55,
    "vanilla accord": 0.35,
    "cedarwood oil": 0.20,
    "ambergris accord (ambroxan)": 0.25,
}

ENTRY = (
    "Libre-Inspired Kitchen Perfume (20g bottle, original interpretation)\n"
    "Top: lavender, mandarin, blackcurrant, petitgrain. "
    "Heart: lavender, orange blossom, jasmine. "
    "Base: musk, vanilla, cedar, ambergris.\n"
    "Weigh (g): perfumer's alcohol 16.40; lavender oil 0.70; "
    "mandarin oil 0.30; blackcurrant accord 0.15; petitgrain oil 0.25; "
    "orange blossom accord 0.45; jasmine accord 0.40; musk accord 0.55; "
    "vanilla accord 0.35; cedarwood oil 0.20; "
    "ambergris accord (ambroxan) 0.25. "
    "Total 20.00g (18% fragrance).\n"
    "Mix: add accords/oils to alcohol in a glass bottle, cap, "
    "shake 30 seconds. Macerate dark and cool 2 weeks, shaking daily "
    "the first week; rest 2 days, then spray.\n"
    "Patch-test on inner elbow; wait 24h before wearing."
)


def main() -> None:
    gram_sum = round(sum(INGREDIENTS_G.values()), 2)
    assert gram_sum == BOTTLE_TOTAL_G, (
        f"ingredient grams sum to {gram_sum}g, not {BOTTLE_TOTAL_G}g"
    )
    for name, grams in INGREDIENTS_G.items():
        assert f"{grams:.2f}" in ENTRY, f"{name} amount missing from entry text"

    encoded = ENTRY.encode("utf-8")
    assert encoded.decode("utf-8") == ENTRY
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars, gate is 1-800"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(out_path, "r", encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == ENTRY, "read-back does not match entry text"

    print(f"Wrote {out_path}")
    print(f"Characters: {len(ENTRY)} (gate 1-800)")
    print(f"Gram sum: {gram_sum:.2f}g = bottle total {BOTTLE_TOTAL_G:.2f}g")


if __name__ == "__main__":
    main()
