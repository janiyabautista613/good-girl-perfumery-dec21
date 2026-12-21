# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/janiyabautista613/good-girl-perfumery-dec21/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/janiyabautista613/good-girl-perfumery-dec21/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

Entry for the make.fun bounty
[Good Girl, Inspired: A Kitchen Perfumery Recipe](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13):
a program that writes one short DIY recipe for an inspired-by perfume using
only the public notes of Carolina Herrera Good Girl — almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao and vanilla.

## What it writes

`main.py` writes the recipe to `/output/entry.txt` (989 characters, inside
the 1000-character gate) and prints it. The recipe is a 50.0 g batch at a
15% scent load:

| Layer | Note | Grams |
| --- | --- | ---: |
| Top | sweet almond | 0.7 |
| Top | coffee | 0.6 |
| Heart | tuberose | 1.7 |
| Heart | jasmine sambac | 1.8 |
| Base | tonka bean | 0.9 |
| Base | cacao | 0.8 |
| Base | vanilla | 1.0 |
| — | scent total | 7.5 |
| — | perfumer's alcohol | 42.5 |
| — | batch total | 50.0 |

The floral heart (3.5 g of the 7.5 g scent) leads, coffee stays a supporting
top note, and the almond/tonka/cacao/vanilla base carries the sweetness.
Mixing order (base, heart, top last), a 4-week maceration/curing rest with a
week-2 strip test, and a 24-hour patch test are all in the 989 characters,
along with cosmetic-grade-only, no bitter-almond oil, keep-from-flame and
follow-the-supplier-limit safety notes.

## Run and test

```sh
python3 main.py         # writes /output/entry.txt, prints the recipe
python3 test_recipe.py  # asserts length, grams, sums, curing, patch test
```

No dependencies; Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
