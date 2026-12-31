# Microscopic differences grow into sustained energy sharing

**Every cell can switch almost every step even when some take a packet only about half the time.** On a 32 × 32 square sheet, a binary gate with one feedback variable reached 99.993% of switching capacity under steady surplus. The original gate reached 62.5%. Perfectly identical starts with the new rule also reached 62.5%. Nothing in the input specified a shape or role.

[Predictions and six rules](SYMMETRY-PLAN.md) · [Observations](symmetry.csv) · [Implementation](symmetry.cpp) · [Runner](symmetry.py)

## What is being shared?

![Whole sheets with four and six neighbours. Gold exports to neighbours, turquoise imports.](geometry.gif)

Every site is offered 1.35 units of energy each step. A switch costs 1 unit. A site accepts the whole packet or none. Before switching it exchanges stored energy with neighbours. Higher stores send energy towards lower stores. A site can both give and receive on different links. The movie colours the **net** transfer averaged over the displayed interval. An exporter sends more to neighbours than it receives. An importer receives more than it sends. Both can take energy from the external supply. No site creates energy.

In the 480-step measurement window, 49.3% of sites on the square grid were net exporters. On the triangular grid 65.4% were. We changed which sites count as neighbours, keeping the total exchange coefficient fixed. We imposed no pattern. The geometry test used 12 fresh starts per grid.

To test role persistence independently of future flows we also grouped sites by the sign of their gate bias just before measurement. Numbers below are means per group, per site and per step. Positive net imports mean energy received from neighbours.

| Grid | Starting bias | Packets accepted | Net imports | Switches |
|---|---|---:|---:|---:|
| Four neighbours | Positive | 99.2% | −0.329 | 99.997% |
| Four neighbours | Zero or negative | 51.8% | +0.318 | 99.977% |
| Six neighbours | Positive | 98.1% | −0.305 | 99.993% |
| Six neighbours | Zero or negative | 31.6% | +0.595 | 99.995% |

These are group averages. The bias sign and flow classifications are close but not identical. Bias signs matched their initial classification about 98% of the time. On the square grid 96% of neighbouring biases had opposite signs. On the triangular grid 65% did. An odd-sized 33 × 33 square also sustained 99.995% output. [Geometry prediction](SYMMETRY-GEOMETRY.md) · [Results](symmetry_geometry.csv)

## How did the differences arise?

![Intake and switching over time for the original gate, feedback and a perfectly flat control](symmetry.gif)

All sites began at 0.5 stored energy, with a single independent perturbation of at most one millionth, or one billionth in replication. The feedback rule, called Memory in the tables, adjusts the admission threshold by a local bias. Each step it multiplies the old bias by 1.6, adds the difference between mean neighbour charge and its own charge, and clips the result to ±0.15. The bias starts at zero. A packet is accepted if the resulting pre-exchange charge would be at most 2.1 plus bias. The switching window itself remains fixed at 1 to 2.1.

Positive feedback is designed in. The spatial arrangement and division of intake are outcomes. The sheet can amplify a difference already present. Exact symmetry is preserved. The top movie row counts switches and the bottom counts admissions. Unlike neighbours means adjacent sites making different admission decisions on a step. Each panel averages the indicated interval. The movies skip steps later in the run.

## Results against the registered tests

All trials spent their first 720 steps under the indicated challenge, followed by 960 steps at steady 1.35. Scores below are fractions of the maximum switch count during the **last 480 steady steps**, averaged across 12 seeds. They do not measure energy efficiency or performance during noise.

| Admission rule | Steady throughout | After alternating | After broadband | Passing seeds on 64 × 64 in that order |
|---|---:|---:|---:|---|
| Original | 62.50% | 62.71% | 62.78% | 0 / 0 / 0 |
| Instant contrast | 62.50% | 62.71% | 62.78% | Not selected |
| Memory | 99.993% | 99.996% | 99.992% | 12 / 12 / 12 |
| Competition | 99.983% | 99.990% | 99.984% | 12 / 12 / 12 |
| Cautious | 98.81% | 62.71% | 98.80% | 12 / untested / 11 |
| Risk | 97.04% | 97.05% | 97.04% | 12 / 3 / 7 |

Each discovery result above 95% passed in all 12 seeds, including both half-windows, at least 10% unlike adjacent decisions and at least 15 points of gain versus isolation, original links and a flat twin. Memory sustained above 99.99% on average during a further 4,800 steps in each larger-sheet condition. The risk rule failed two replications.

![Same feedback rule under steady, alternating and broadband challenges](symmetry_drives.gif)

**Changing power remains a weakness.** During the first 720 steps Memory achieved 98.82%, 31.78% and 30.59% respectively. The original binary gate achieved 63.33%, 28.47% and 30.35%. Under broadband the improvement was negligible. The earlier continuous limiter can reach 100% in isolation at steady surplus. That benchmark accepts fractional packets. It remains a simpler solution if permitted.

## What was necessary?

Interventions began on separate copies at step 1,200. Under steady supply on 32 × 32, keeping the bias rule but stopping energy exchange reduced mean output to 10.00%. Removing the bias rule but keeping exchange yielded 96.69%. The sheet already had useful differences by then. Averaging both fields yielded 12.55%. This control can lock in a common nonzero bias and differs from the original flat start. Translation preserved the trajectory exactly.

On 12 further seeds, flattening charge alone left 99.79% output and zeroing bias alone left 99.99%. Either remaining field could sustain recovery. Across seven fresh constant supplies from 1.05 to 1.65, three met both the 95% output and 15-point improvement tests (1.25, 1.35, 1.45). At 1.65 output fell to 88.62%. After a drop to 0.60 and separately after a rise to 1.55, output exceeded 99.98% over the last 240 steps back at 1.35. [Follow-up predictions](SYMMETRY-CHECK.md) · [Data](symmetry_check.csv)

The strongest counterexample to a story about a necessary checkerboard was shuffling complete charge and bias pairs. A single shuffle left square-grid output at 99.96%. Mixing every step gave 99.28% on the square and 99.84% on the triangular grid. The predicted five-point loss failed on both. Mixing changes transport and preserves each site's charge–bias relationship. The evidence supports useful local differentiation and energy exchange. It does not show that stable neighbours, any particular pattern or permanent roles are necessary. [Mixing prediction](SYMMETRY-MIX.md) · [Data](symmetry_mix.csv)

## Limits and reproduction

Time steps are simultaneous. The supply retains refused energy. Threshold sensing and control have no modelled energy costs. This is a dimensionless switching model. It establishes neither survival nor learning. The outstanding question is whether the effect depends on all devices updating simultaneously.

From the repository root with Python 3, NumPy, Pillow, DejaVu Sans and g++, regenerate in a clean checkout. The main script checks conservation, symmetry and translation. The separate NumPy calculation checks the first 30 steps and reproduced the steady mean to six decimal places on the follow-up seeds. Near-zero energy SD in the main ledger can suffer cancellation. The gates use direct admission disagreements and full-precision state comparisons.

```sh
cd power
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared symmetry.cpp -o dynamics_d.so
python3 symmetry.py
python3 symmetry_check.py
python3 symmetry_geometry.py
python3 symmetry_mix.py
python3 symmetry_movie.py
python3 geometry_movie.py
python3 symmetry_audit.py
```

[Audit](symmetry_audit.py) · [Independent check](symmetry_check.py) · [Geometry](symmetry_geometry.py) · [Shuffling](symmetry_mix.py) · [Movies](symmetry_movie.py) · [Flow movie](geometry_movie.py)
