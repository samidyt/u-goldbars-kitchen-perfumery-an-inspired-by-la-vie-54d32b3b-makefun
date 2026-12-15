"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set, for local checks).
Original blend built only from the fragrance's public notes.
"""

import os

ENTRY = """La Vie Est Belle-inspired kitchen perfume, 50.0g total
Original beginner blend from public notes only.

Weigh fragrance oils on a kitchen scale:
Top: blackcurrant 0.5g, pear 1.0g
Heart: iris 0.5g, jasmine 1.0g, orange blossom 0.5g
Base: praline 1.5g, vanilla 1.5g, patchouli 0.5g, tonka bean 0.5g
Perfumer's alcohol 42.5g (7.5g oils + 42.5g = 50.0g)

Mix in order:
1. Put a clean glass spray bottle on the scale and tare to zero.
2. Add base, then heart, then top oils, taring and swirling after each group.
3. Add the alcohol slowly, cap tightly, shake gently for 30 seconds.
4. Label with date; macerate 14 days in a cool dark cupboard, shaking daily, then rest 2 days.
Patch test first: dab a little on inner elbow, wait 24 hours, and do not use it if irritation occurs."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
