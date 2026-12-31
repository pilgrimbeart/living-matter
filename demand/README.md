# Does an idle sheet help when a cell draws power?

**Verdict — stop this line.** The material returned to a quiet state. Most recovery under load came from the requesting cells adjusting their own conductance. Letting all the other cells adjust added at most 1.1 percentage points to average service in any of the four comparisons. Neither rule passed the collective test.

[Predictions and decision rules committed before the runs](PLAN.md) · [Paired results](pairs.csv) · [All window means](summary.csv)

## The decisive comparison

![Each trial branches from one state into frozen, loaded-only and whole-sheet responses](service.gif)

A request switches on a load across each of 50 randomly chosen cells for 32 rounds. Green means a loaded cell has voltage in range and orange means it is outside. Blue sites are not requesting power. Each new request in this movie starts from the same pre-load state in all three panels, after the live sheet has had 48 rounds of rest. This is the first square-grid seed, with directed adjustment. The movie skips the rest periods.

A **service score** of 80% means the voltage gradient was in the Goldilocks band for 80% of loaded cell-rounds. It does not mean 80% of the energy was used, nor that 80% of cells completed an uninterrupted 32-round task. All results below use all six requests per run and eight paired seeds per lattice.

| Voltage-only rule and grid | Freeze at each request | Only unloaded cells adjust | Only loaded cells adjust | Everyone can adjust | Added by letting neighbours adjust |
|---|---:|---:|---:|---:|---:|
| Random, square | 46.71% | 46.97% | 62.65% | 62.76% | +0.10 pp |
| Random, triangular | 54.90% | 55.40% | 70.27% | 70.09% | −0.18 pp |
| Directed, square | 47.54% | 49.26% | 77.22% | 78.30% | +1.08 pp |
| Directed, triangular | 51.57% | 52.27% | 80.81% | 81.22% | +0.41 pp |

The loaded-only control retains the actual conducting network and its history, including passive redistribution of current. At the start of **each** request, it disables conductance changes elsewhere. This isolates the incremental contribution of those changes during the call. It does not imply that individual cells could operate without the circuit.

The declared minimum was five percentage points on both lattices and a positive gain in at least seven of eight pairs on each. Directed adjustment produced positive differences in 8/8 and 7/8 respectively, but even its largest seed-level gain was only 2.21 points on the square and 1.07 points on the triangle. For Random the differences were small and changed sign. Replaying the live maps at rotated demand locations also lost most of the recovery. Adjusting the right sites mattered, and the loaded sites accounted for nearly all of it.

## A comfortable voltage is an imperfect measure of readiness

With directed adjustment, **every** site was in band in the last 16 rounds before first use on both lattices. On the square sheet, the mean immediate success rate across the six requests was 47.54%. It rose to 84.19% during the last eight rounds of each request.

| Load conductance relative to the starting cell | First round | Loaded cells adjust, full call | Whole sheet adjusts, full call |
|---|---:|---:|---:|
| Light, 0.25 | 86.50% | 97.58% | 97.68% |
| Medium, 0.50 | 43.63% | 88.29% | 88.52% |
| Heavy, 1.00 | 12.50% | 45.79% | 48.69% |

A parallel load raises the local conductance. When this reduces the local voltage drop too far, a cell can reduce its own conductance. That leaves more of the existing current available to the load. The cell need not know a request has arrived. Under a sufficiently heavy load even the most insulating setting cannot always restore the voltage. Any further recovery would have to involve redistribution elsewhere. Heavy demand gave the largest directed gain from neighbours, still below the criterion.

## What about the arrangement before demand?

Freeze the sheet after the first 192 rounds, before it has seen any requests. Test that same map throughout the sequence. Separately, permute the settings among cells at exactly equal radius, averaging four permutations per seed. This preserves the radial grading. Compare to the best single conductance across seven uniform settings.

| Preformed sheet | Uniform best | Preformed | Same-radius shuffle |
|---|---:|---:|---:|
| Random, square | 21.50% | 45.42% | 44.14% |
| Random, triangular | 23.58% | 54.20% | 50.78% |
| Directed, square | 21.50% | 44.67% | 44.30% |
| Directed, triangular | 23.58% | 47.84% | 48.90% |

There is a large advantage over a uniform resistor sheet. Most of it survives disturbing the finer arrangement. No comparison clears the five-point placement criterion. Also, the source has finite resistance and its output is not fixed. For example, before first use the directed square sheet drew 1,617 model power units versus 1,004 for the best uniform sheet. The earlier [disc study](../disc/README.md) measured general voltage comfort. Here the question is what that structure does for an actual load.

## Does exploration stop?

![The two rules forming and settling between the same six calls](settling.gif)

Dark dots mark actual changes this round. The maps show conductance. Timing is sampled more closely at load transitions. [See the same three-way service comparison for Random](random.gif).

| Rule and grid | In band before use | Changing per round before use | In band late in rests | Changing per round late in rests |
|---|---:|---:|---:|---:|
| Random, square | 94.52% | 1.077% | 98.51% | 0.297% |
| Random, triangular | 97.64% | 0.485% | 99.20% | 0.156% |
| Directed, square | 100% | 0% | >99.99% | 0.00026% |
| Directed, triangular | 100% | 0% | >99.99% | 0.00011% |

All windows here are the final 16 rounds of the indicated intervals. Random narrowly missed the initial quietness threshold on the square grid. In that window it attempted changes at 1.35% of sites per round, including blocked moves at the conductance limits. Directed adjustment passed the quietness test on both grids.

**Quiet conductances still carried current.** With directed adjustment on the square, mean ideal-source draw was 1,614 units during requests and 1,594 late in the rests. During requests approximately 865 units were lost inside the source, 735 dissipated in the adjustable conductors and 13.79 reached the separate loads. Of those 13.79, 11.18 reached loads while they were in band, or 0.69% of total draw during calls. This low fraction partly reflects sparse demand and a continuously energised resistive network. We have no model of the cost of changing a setting. No energy-saving claim follows from a low change rate.

## Model and reproduction

The supply is a fixed 32-unit voltage source with series resistance equal to the initial sheet resistance. Each cell has the same four or six adjustable half-links as in the original disc. A temporary load adds a parallel branch on each half-link, so it experiences the local voltage and adds no shortcut to ground. There is no current requirement for happiness. Each round a site gets a 25% chance to act. It holds in the voltage-gradient band [0.65, 1.35]. Outside, Random steps either way. Directed (Balance in the data) doubles conductance above the band and halves it below, within [⅛, 8].

Fresh starting sheets have 992 or 1,140 identical conductors. The first 192 rounds form the sheet. Each of six calls selects 50 or 57 sites without replacement, with repeated selection allowed between calls. Each load size occurs twice per run. Only the live sheet continues between calls. All runs are dimensionless model tests. There are no batteries, disconnected sleeping switches, nonlocal control messages or imposed helpers.

From a clean checkout with Python 3, NumPy, SciPy, Pillow and DejaVu Sans, run these steps in order. The movie and audit scripts read temporary frames from /tmp/living-demand.

```sh
cd demand
python3 simulate.py
python3 analyse.py
python3 movies.py
python3 audit.py
```

[Simulator](simulate.py) · [Analysis](analyse.py) · [Movies](movies.py) · [Independent checks](audit.py)

[Square Random](square_random.csv) · [Square Balance](square_balance.csv) · [Triangular Random](triangle_random.csv) · [Triangular Balance](triangle_balance.csv)

The audit solves the sparse network including the source node independently at the first and last round of each request for the first seed of each lattice and rule, across five arms. It checks currents, power, voltages and load accounting against the main solver. The main solver checks the power ledger on every distinct solution. In the CSVs, h is the demand conductance. The best uniform arm is fixed2 (g=0.5). Late call means eight rounds, late rest and formation mean 16. The replay arm reads a prescribed tape, so its adjustment counters do not represent local decisions. Source is ideal-source power before internal loss. The window means include overlapping windows and must not be added together.
