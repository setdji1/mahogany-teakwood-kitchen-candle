import os

ENTRY = 'Mahogany Teakwood Inspired-by Kitchen Candle (my original blend, from public notes only)\nOne 240 ml heatproof jar, about 70 mm wide; lavender lifts, woods carry.\nWeigh: 200 g soy container wax; 16 g candle fragrance (8% load): 6 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender — check each oil allows 8% in candles. Wick: 1 pre-tabbed cotton wick sized for 70 mm, about 1 g. Fill: 216 g.\n1. Stick wick dead-centre in the clean, dry jar; hold upright with a peg or wick bar.\n2. Melt wax in a jug in simmering water, never direct heat, to 75°C; take off heat.\n3. At 65°C add all four oils; stir gently 2 minutes to bind them through the wax.\n4. Pour slowly at 60°C down the jar wall to limit bubbles, leaving 1 cm headspace; straighten wick.\n5. Cool undisturbed 24 hours, lid, and cure 10-14 days. Trim wick to 5 mm before lighting.\nSafety: burn on a heatproof surface away from drafts, children and pets, never unattended or over 4 hours; stop with 1 cm wax left.\n'

WAX_G = 200
FRAGRANCE_G = 6 + 5 + 3 + 2  # mahogany, teakwood, oak, lavender
TOTAL_FILL_G = WAX_G + FRAGRANCE_G

def main():
    # Guard the recipe maths and the 1000-character entry limit.
    assert FRAGRANCE_G == 16
    assert TOTAL_FILL_G == 216, TOTAL_FILL_G
    assert len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
