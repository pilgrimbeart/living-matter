# Finite power · local shelter, whole-sheet cost

[Predictions](PLAN.md) · [Window summaries](results.csv) · [20-step rolling counts](moving.csv)

**A passive neighbour could shelter an overpowered cell. The population paid more elsewhere than it gained.** A separate trial with identical sites improved throughput modestly under uneven supply. None passed the registered collective tests. These experiments model switching and energy flows only. They do not model living cells, reproduction or intrinsic survival.

### P0 and P1 · establish the easy baseline

![Whole-sheet tracking across five levels and broadband power](supply.gif)

Each tile shows 1,024 sites. Blue through yellow encodes switching per step. Red means silent with overload on more than half of the displayed interval. Grey marks disabled sites. All movies show seed 1. Tables average 12 seeds over the last 120 of 240 steps per phase. The percentage is output divided by an ideal capacity bound including starting stores, so equal counts can give slightly different percentages.

| Input per site in order | Plain isolated | Plain linked | Cutoff linked | Local bleed isolated | Local bleed linked |
|---|---:|---:|---:|---:|---:|
| 0.30 | 94.0% | 93.0% | 93.0% | 94.0% | 93.0% |
| 0.80 | 97.8% | 98.3% | 98.3% | 97.8% | 98.3% |
| 0.20 | 90.4% | 88.2% | 88.2% | 90.4% | 88.2% |
| 1.35 | 100% | 100% | 0% | 50.0% | 44.0% |
| 0.50 | 96.6% | 96.6% | 0% | 96.3% | 97.4% |
| Broadband, mean 0.50 | 92.6% | 92.6% | 0% | 61.4% | 61.4% |

P0 repeats the first plain phase as a calibration. The plain rule stores incoming energy until it can afford one switch, even when overcharged. It already tracks the supply closely. Under the deliberately imposed upper cutoff, a surplus prevents switching and leaves even more energy behind. The sites stay stuck after the input drops. Shedding 70% on overload permits recovery even in isolation. Coupling hurt at 1.35. Broadband was a common squared alternating signal delivered after the previous phases. Its contrast with 0.50 includes history and waveform effects.

### P2 · what did inactive material do?

![Same stripe and same disabled locations under four physical assumptions](shelter.gif)

The central eight columns receive 1.35 per site against 0.25 elsewhere. We changed 64 of the 256 hot sites, keeping total offered input fixed. The same 64 positions are used across interventions within each seed. The following are switches per step across each entire region, averaged across layouts.

| Material | Hot strip | Rest of sheet | Total | Fraction of bound |
|---|---:|---:|---:|---:|
| All intact | 0 | 228.24 | 228.24 | 41.51% |
| Holes | 0.01 | 215.92 | 215.93 | 39.41% |
| Inactive stores | 0 | 228.25 | 228.25 | 41.50% |
| Connected passive loads | 0.92 | 218.89 | 219.80 | 40.08% |
| Disconnected loads | 0.01 | 215.92 | 215.93 | 39.39% |

In 9 of 12 layouts at least one hot neighbour switched continuously with passive loads. Across all layouts **11 of 2,304 eligible hot sites** did so, all directly adjacent to a load. Nobody farther away switched in the strip. Disconnecting the loads reproduced the holes' event counts. Ordinary inactive stores did little. The dissipative loads improved on empty holes but reduced total counts relative to intact material by about 3.7%. The cooler region lost about 9.35 switches per step for 0.92 gained in the strip. The imposed mask tests shelter, not spontaneous role selection.

### P3 · can identical sites deal with the surplus themselves?

![Cutoff, passive loads and local overload dissipation](stripe.gif)

| Local overload response | Hot strip | Rest | Total | Fraction of bound | Jain fairness |
|---|---:|---:|---:|---:|---:|
| Isolated | 128.00 | 180.61 | 308.61 | 56.88% | 0.873 |
| Linked | 139.86 | 195.62 | 335.48 | 61.77% | 0.725 |

The linked version gained 20.26 percentage points over the linked cutoff and **4.89 points over its isolated twin**, positive in all 12 pairs. Output rose by 8.7% relative to isolation. Participation remained high but output became less evenly distributed. The 10-point requirement against both controls failed. We therefore did not run the conditional scramble or replication tests. This is compatible with ordinary redistribution. The supply imposed the stripe. There is no evidence here of a population discovering the optimum.

**Next question.** Do the same cells repeatedly bear the cost of overload while others keep switching? First compare how long any roles last against isolated histories, then test whether exchanging states between equally powered sites changes total output. Register a separate causal test before pursuing this. Keep the failed P3 score.

### Reproduce

From the repository root with Python 3, NumPy, Pillow and DejaVu Sans installed, use a clean checkout. The commands regenerate both tables and the movies.

```sh
cd power
python3 run.py
python3 report.py
python3 movies.py
python3 check.py
```

[Simulator](run.py) · [Summary](report.py) · [Rendering](movies.py) · [Checks](check.py)

There are 180 full trajectories across 15 settings and 12 seeds. Their 540 phases each have two measurement windows. The moving table contains 221 overlapping 20-step totals per phase, labelled by ending step. In results.csv loss includes dissipation and spill is separate. For holes the remaining ledger difference is discarded feed plus any initial energy at removed sites. An initial run halted at the holes conservation check because the discarded starting energy was omitted. We corrected that accounting and reran all conditions. The checks reconcile the windows, rolling counts, negative decisions and the 11 adjacent sites. Columns hot_enabled, near, far, mask and cool are per-site rates using the same reference mask even for intact controls. Only stripe cases have a spatially hot supply. The trials share a discrete time step and assumed thresholds. No device performance is implied.
