# Save the Burnt Rice — Vent, Buffer, Damp Towel

[![make.fun](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![Rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/indra260/save-burnt-rice-1217/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![Reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/indra260/save-burnt-rice-1217/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

Entry for the make.fun bounty "Save the Burnt Rice: A Three-Step
Kitchen Rescue": exactly three short steps written deterministically
to `/output/entry.txt`, using only a pot, lid, spoon, bowl, and towel.

The rescue in one breath: off the heat with the lid ajar so the
smoky steam escapes instead of soaking back in, spoon the pale rice
top-down into a bowl and stop 1 cm above the scorch (rinsing the
spoon if it browns, so no char travels), then spread the rice and
cover it with a wrung damp towel for five minutes to absorb the
remaining smoke without adding water, and fluff with a spoon tip
so the grains stay separate — no bread, no fork, no shopping trip.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program checks
its own output against the 1–280 character gate and the exact
three-step shape before writing.
