# 6 · Can a shadow trigger firing?

**Yes.** At 6.2 V the local cells normally conduct continuously. Cut their direct feed and current from the surrounding sheet keeps some of them cycling. Moving the cut recruits a succession of cells.

![A cut in the shared feed moves across the sheet](moving.gif)

The square on the left locates the close-up. The pink outline on the right encloses 81 cells disconnected from the supply plate. Yellow means at least two closures in the last 10 ms and pink fill means one. Otherwise teal is on and blue is off.

## What changed?

We replaced the centre contact with one ideal common supply plate. Each of the same 7,812 cells connects to it through 100 kΩ. The centre hole is insulated, the rim remains grounded and the 1 kΩ neighbour links and [cell law](01-disc.md) are unchanged. A shadow means disconnecting only the feed resistors in a circle of radius five. This is an external intervention. No cell senses the shadow directly.

The movie moves the shadow one cell every 20 ms from (−24,15) to (24,15) relative to the centre. In every one of 98 moving frames, 6–19 cells inside fired at least twice. Across the pass 277 distinct cells did so. A second tolerance map gave 8–19 per frame and 283 distinct cells. The starting patch was quiet during 600–900 ms and the last patch was quiet for the final 100 ms after restoring power in both runs. The motion is imposed. These tests give no evidence of autonomous travel or learning.

## Stop moving the shadow

![Stationary cut at 6.2 V](shadow.gif)

We cut the feed at (22,0) from 200 to 900 ms. To exclude cells that switch only on arrival, count a repeater here only if it closes at least twice in **each** of the final two 100 ms intervals of the cut. This stricter measure differs from the frame counters.

| Inside the 81-cell patch | 3 V | 6.2 V |
|---|---:|---:|
| Linked and fully fed | 22 | 0 |
| Linked with feed cut | 5 | 11 |
| Isolated with feed cut | 0 | 0 |
| Linked after feed returns, final 200 ms | 22 | 0 |

At 6.2 V, the 11 cells are part of a patch that recorded 1,510 closures in those final 200 ms. With a different tolerance map 14 repeated. With identical cells 20 did. Halving the step preserved 11 for the original sheet. An isolated fed cell has an on-state limit of 6.2 / 6 ≈ 1.033 V, above the reopening threshold. Disconnecting it completely starves it. With links, neighbours can supply an intermediate current.

**Where did the energy come from?** Over 700–900 ms the net electrical energy entering the patch nodes through lateral links, after internal link losses, was 79.092 µJ. The switches dissipated 79.119 µJ. Stored energy fell by 0.007 µJ and the Euler energy correction was 0.021 µJ. Direct feed was zero. The whole-sheet source delivered 3.036 J across the full run. The relative balance error fell from 0.00036% to 0.00018% at half step. The ideal apparatus has no modelled switching cost.

## Lower the supply to 3 V

![Stationary cut at 3 V](plate.gif)

The effect reverses. Most of the patch repeaters disappear. With the feed intact, 1,597 sites across the sheet repeated over the same two windows. All 7,812 independent cells repeated before the cut. Spreading the supply enabled broad activity, but coupling can also suppress it. Counts across different voltages or the earlier central supply are not matched for total power.

## Watch 20 ms in slow motion

![Matched cells and one percent tolerance side by side](synchrony.gif)

At 3 V with no shadow, the left sheet has identical thresholds. The right sheet has ±1% variation, comparable to the 1% hysteresis gap. During 160–180 ms the busiest 0.1 ms bin had 2,280 closures on the left and 156 on the right. Peak divided by mean was 4.27 versus 1.39, and 4.13 versus 1.42 at half step. The synchrony difference survives refinement, but every cell started discharged and the lattice has exact symmetries. We have not shown that synchrony arises from arbitrary starting phases.

## Reproduce

[Predictions 22–25](predictions.md) · [Stationary measurements](plate.csv)

Run from the root with Python 3, NumPy, Pillow and DejaVu Sans. The source is constant in each run. All films use 50 µs Euler steps and seed 17 except the matched left panel. Threshold seeds 17 and 23 use the earlier uniform variation. Seed 0 is exact symmetry. The controls include 25 µs checks. The switch movies show 10 ms per frame, the synchrony comparison 0.1 ms.

```sh
python3 plate.py
python3 plate_movie.py
python3 synchrony.py
```
