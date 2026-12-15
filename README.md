# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/samidyt/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b-makefun/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/samidyt/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b-makefun/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b): one short, simple DIY perfume recipe inspired by La Vie Est Belle, built only from its public notes (blackcurrant and pear on top; iris, jasmine and orange blossom in the heart; praline, vanilla, patchouli and tonka bean at the base), with every ingredient in grams, ordered mixing and maceration steps, and a closing patch-test note. It is an original inspired-by blend, not the proprietary formula.

`main.py` writes the recipe to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, for local checks). The recipe totals 50.0g: 7.5g of fragrance oils in easy 0.5g steps plus 42.5g perfumer's alcohol, mixed base → heart → top and macerated 14 days.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/perfume-out python3 -P -s main.py
cat /tmp/perfume-out/entry.txt
```
