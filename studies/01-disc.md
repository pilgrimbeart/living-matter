# 1 · Where does the firing go?

A single cell has a broad range of supplies that keep it firing. Can we get a whole ring of them? [Predictions and alternatives](predictions.md)

![Three voltages applied to one cell](cell.gif)

The 1 µF capacitor has a parallel switch to ground (0.1 µS open, 50 µS closed). It closes at 1 V and reopens at 0.9 V. With a 10 kΩ feed, the two DC limits straddle both thresholds for **1.001 < supply < 1.35 V**. Starting discharged, we saw zero, twelve and one closures respectively in 120 ms. At 1.6 V the cell ends up conducting continuously at 1.067 V. Halving the Euler step from 10 to 5 µs preserved the counts.

## The disc mostly latches

![Same threshold tolerances and supply, two reopening thresholds](disc.gif)

The top row uses the original cell. The bottom row narrows hysteresis to 10 mV nominal. Bright squares mark any closure in the last 25 ms. Each switch panel shows the central 23 × 23 sites. The other maps show the full disc with square-root brightness. Outflow sums power sent down links towards lower voltages, measured at the sending end. The display saturates at 2 mW. Supply power is sampled at the beginning of the last step.

We imposed a 3 V contact within radius 2, ground from radius 50 outwards, four 1 kΩ links per interior site and a common return. All cells start open at zero. Seed 0 means identical cells. Other seeds multiply both thresholds at each site by the same uniform random factor in [0.99, 1.01].

| Supply | Ever closed, identical / seed 17 | Repeated in both late windows |
|---|---:|---:|
| 1.5 V | 36 / 37 | 0 / 0 |
| 3 V | 136 / 136 | 0 / 0 |
| 6 V | 272 / 268 | 0 / 0 |

With the original gap, every cell that ever closed was conducting at 2 s. We counted a repeater if it closed at least twice in **each** of 1–1.5 and 1.5–2 s.

**Why narrow the gap?** Four fixed neighbours act like a 250 Ω feed. Switching on near 1 V changes current by about 50 µA, moving the local equilibrium by only about 12 mV. A 100 mV excursion would need help from moving neighbours. We changed one component characteristic for the entire sheet.

| 3 V, narrow gap | Repeaters | Closures in final 500 ms | At half step |
|---|---:|---:|---:|
| Identical | 4 | 1,332 | — |
| Seed 17 | 5 | 1,665 | 1,662 |
| Seed 42 | 4 | 1,309 | 1,326 |

The identical sheet picked the four compass points at radius seven, each firing 333 times in the last window. This preserves lattice symmetry. With tolerances the sites shift and rates differ, even at equal radius. The imposed variation can explain that. Neither case establishes spontaneous specialisation. [Do these sparse cells need one another?](02-pair.md)

## Energy and reproduction

At 3 V, seed 17, narrow gap, 100 µs steps, the source delivered 75.6828 mJ. Links dissipated 47.7285 mJ, switches 27.4505 mJ and capacitors retained 0.5082 mJ. Summing voltage times outward current over both ends of a link gives its loss once. Forward Euler leaves a negative residual equal to minus the sum of C(ΔV)²/2 over steps and cells. Its magnitude fell from 0.00585% to 0.00272% at 50 µs. For the wide gap it fell from 0.0139% at 200 µs to 0.0056% at 100 µs. Threshold crossings are rounded to steps. We idealise the switch control as instantaneous and lossless, with no parasitics or power cost for sensing.

From the repo root with Python 3, NumPy and Pillow plus DejaVu Sans for the GIFs, run

```sh
python3 cell.py
python3 sheet.py
python3 -c 'from sheet import run
for seed in (0,17,42):
    run(3,seed,.99,.0001)
    if seed: run(3,seed,.99,.00005)'
python3 movies.py
```

The wide sweep uses 200 µs steps. The film compares both gaps at 100 µs. All disc runs here last 2 s. Tested with Python 3.12, NumPy 2.3.5 and Pillow 13.
