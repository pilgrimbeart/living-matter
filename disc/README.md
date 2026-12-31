# The conducting disc · can cells share the voltage drop?

**A simple local rule put every cell inside its operating band by the end of the first power plateau, on both lattices and in every run of the equal-power test.** A control with the same mix of conductances at each distance did worse. The radial tendency is expected from the terminals. The benefit from arranging particular neighbours was the finding worth testing.

[Original predictions](PLAN.md) · [Continuous power test](POWER-TEST.md) · [Geometry tests](GEOMETRY-TEST.md) · [Results by rule](summary.csv) · [Budget comparisons](budget_summary.csv) · [Placement tests](geometry_summary.csv)

## The winning rule

Each site senses the voltage drop across its own half of each link. It combines the drops into a local estimate of the electric field. We call this **strain**. A randomly selected quarter of sites in expectation get an opportunity to change each round.

| Local strain | Conductance adjustment |
|---|---|
| Below 0.65 | Halve it, becoming more insulating |
| 0.65 to 1.35 | Hold the current setting |
| Above 1.35 | Double it, becoming more wire-like |

The seven settings run from ⅛ to 8. Everyone begins at 1. There are no assigned regions except the centre source and grounded perimeter. Each cell has the same rule and knows no coordinates. After each round the apparatus solves the resistive network to equilibrium. There are no capacitors, firing clocks, programmed paths or persistent cell variables beyond conductance. Rates of change and switching losses are not physical predictions.

![Equal power in all three discs. The middle sheet adjusts to its own strain. The right sheet receives the same changes reassigned locally by ring.](balance.gif)

The centre is white. From top to bottom the maps show conductance, local strain and voltage relative to each disc's own source. In the strain map, green is inside the band, blue below it and red above it. Each frame samples the whole square lattice every second round. The left sheet has the best single uniform setting across all four phases. The right sheet receives the middle sheet's exact changes reassigned among sites of the same starting conductance within rings one lattice spacing wide. The experimenter performs this intervention only in the control.

## What counts as a benefit?

**In band** measures the proposed local happiness criterion. **Active in band** also requires local dissipation per unit area of at least 0.20. I chose this extra threshold before running the model to avoid crediting very resistive sites for doing almost nothing. It is a proxy for the ability to drive a load. An ideal resistor dissipates heat. No separate useful output, damage or survival has been modelled.

Under the continuously controlled power budget, the following are means over all 256 rounds and eight independent update schedules per lattice, including transitions. The ideal supply adjusts voltage each round to deliver the same total power as a uniform unit-conductance disc at the corresponding reference voltage.

| Rule | Square in band | Square active in band | Triangular active in band |
|---|---:|---:|---:|
| Fixed at 1 | 37.0% | 37.0% | 38.7% |
| Best single fixed setting, ½ | 55.3% | 55.3% | 56.7% |
| **Balance** · adjust only outside the band | **93.4%** | **81.4%** | **86.9%** |
| Reinforce · reverse both adjustments | 1.5% | 1.5% | 1.6% |
| Fuse · lower conductance only under excess strain | 4.8% | 4.8% | 5.1% |
| Bypass · raise conductance only under excess strain | 55.6% | 55.6% | 58.8% |
| Insulate · lower conductance outside the band | 62.0% | 31.7% | 33.1% |
| Random · move either way outside the band | 61.9% | 55.3% | 58.4% |
| Seek · always adjust towards unit strain | 76.5% | 59.4% | 71.6% |

Holding a satisfactory setting beat chasing the centre of the band. With the square grid, 92.7% of input power was dissipated inside the band on average under Balance. The fraction of sites active in band fell to 63.8% if the minimum power density was doubled to 0.40, still above every other tested rule. The triangle has 1,140 free sites and six neighbours, compared with 992 and four on the square. Conductances are normalised by lattice geometry. Compare rules within each lattice.

### What changed when the supply changed?

| Power relative to first phase | Best uniform g chosen separately for this phase, full phase active | Balance full phase active | Balance final round in band | Balance final round active |
|---|---:|---:|---:|---:|
| 1.00 | 69.4% | 94.8% | 100% | 98.3% |
| 2.25 | 70.6% | 94.7% | 99.6% | 99.4% |
| 0.39 | 26.2% | 49.1% | 98.4% | 52.8% |
| 1.00 again | 69.4% | 87.2% | 99.97% | 90.0% |

These are square-grid means. At low power most cells found an acceptable voltage drop while nearly half fell below the power floor. Returning to the original budget left lower participation than on first exposure. The rule has no incentive to leave a low-power state once its gradient is acceptable. History dependence has not demonstrated learning.

## Does the structure matter?

Under equal power, reassigning the same changes within rings reduced Balance's full-run active fraction from 81.4% to 64.2% on the square and 86.9% to 78.0% on the triangle. For the next tests we froze each phase's last observed map and re-solved it before further updates. The averages below are for those four endpoints only.

| Conductance map | Square active | Triangular active |
|---|---:|---:|
| Balance as developed | 85.1% | 91.2% |
| Permute only at identical radii | 74.4% | 85.2% |
| Permute only equivalent sites under rotations and reflections | 78.3% | 85.2% |
| Replace each ring with its continuous geometric mean | 88.5% | 92.3% |
| Round those means to allowed conductances | 78.8% | 84.9% |

In the symmetry test, individual sites exchange settings only with geometrically equivalent sites. This preserves orientation relative to the lattice up to its symmetries, the radius, contact geometry and conductance histogram, while breaking local relationships. The loss exceeded five percentage points in **all eight pairs on each grid**. The square-grid fraction in band alone fell from 99.5% to 89.1%.

The continuous average is a counterexample to any claim that every fine feature is necessary. It uses global knowledge of the learned profile and conductances the seven-state cells cannot select. The local rule found a useful arrangement from identical starts. A smoother engineered profile can surpass its active fraction. The axis-aligned spokes in the movies may reflect lattice anisotropy.

### Random search also cares about location

![Random changes outside the band and a matched control with changes reassigned at each distance](matched.gif)

Random adjustment beat its radial replay by 15.4 points on the square and 13.1 on the triangle. Permuting geometrically equivalent sites at endpoints cost 18.2 and 16.0 points respectively. Yet its full-run active fraction barely matched the best uniform sheet. A large scrambling penalty does not guarantee a high absolute score.

## Why the power control changed the verdict

![Fixed voltage comparison](disc.gif)

In the original voltage-driven experiment each sheet saw the same sequence of 16, 24, 10 and 16 units for 64 rounds each. Bypass led on active fraction (63.5% versus 37.0% fixed) but took 5.55 times as much mean source power. Balance scored 52.5% and took 3.32 times as much. Rescaling voltage on already-frozen maps was different from letting the material evolve under a regulated budget from the beginning. Only random search passed the original within-ring placement test at both voltage and rescaled power on both grids. The continuous-budget follow-up used fresh seeds and is reported separately.

![Other voltage-driven rules including the failure modes](failures.gif)

A fuse-like response can make the problem worse. A high-resistance bottleneck takes much of the voltage drop, leaving the rest of the sheet below the band. A simplistic instruction to protect oneself by insulating does not guarantee lower local strain.

## Reproduction and data

Use Python 3, NumPy, SciPy, Pillow and DejaVu Sans. From the repository root in a clean checkout, run in order. The movies read temporary frames from /tmp/living-disc. All files regenerate locally.

```sh
cd disc
python3 experiment.py
python3 report.py
python3 budget.py
python3 budget_report.py
python3 geometry.py
python3 movies.py
python3 balance_movie.py
python3 audit.py
```

[Solver](experiment.py) · [Square](square.csv) · [Triangle](triangle.csv) · [Square controls](square_controls.csv) · [Triangle controls](triangle_controls.csv) · [Regulated supply](budget.py) · [Budget ledger](budget.csv) · [Geometry](geometry.py) · [Geometry ledger](geometry.csv) · [Audit](audit.py)

The solver checks current and power balance. The audit compares the band solver with an independently assembled sparse system and recomputes strain on both lattices. Window 64 includes every round and 16 the final quarter. Phase 0 in the budget summary is the full mean. In the ledgers working means active in band, band_power is the fraction of total power there, concentration is the power share of the highest-dissipating floor(10% of sites), and changes measures realised setting changes. No claim is made that the numerical units describe specific hardware.
