# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/competitions/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Saripudin7/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/rank.svg)](https://make.fun/competitions/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Saripudin7/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/reward.svg)](https://make.fun/competitions/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

One complete donut recipe for 1 kg of high-protein flour, written by
`main.py` to `/output/entry.txt` as a single line of text.

## What it does

`main.py` (Python 3.12, standard library only) writes a fixed, deterministic
recipe text: exact amounts for flour, yeast, sugar, eggs, milk, butter and
salt; kneading, proofing and frying steps with times and temperatures; two
topping variations (vanilla glaze and cinnamon sugar); and three fail-proof
tips for donuts that are not greasy, rise fully and stay soft.

The entry is a constant string, so every run writes byte-identical output.
The program validates it against the gate before writing: 1–1000
characters, a single line, not only whitespace.

## Run it

```sh
python3 main.py
```

It writes `/output/entry.txt` (928 characters).

## Recipe at a glance

- Dough: 1000 g high-protein flour, 11 g instant yeast, 120 g sugar,
  15 g salt, 2 large eggs (100 g), 450 ml warm milk (35°C), 80 g soft
  butter, 1 tsp vanilla — about 55% hydration.
- Knead 8 min, add butter, knead 7 min more; rest 10 min; proof 60 min
  at 28°C; roll 1.5 cm thick, cut 8-cm rings, proof 30 min.
- Fry at 175°C, 60–90 sec per side; drain on a wire rack.
- Toppings: vanilla glaze, cinnamon sugar. Tips: hold oil at 170–180°C,
  proof until a gentle poke springs back slowly, glaze while just warm
  and cool on a rack, never stacked.

## License

MIT — see [LICENSE](LICENSE).
