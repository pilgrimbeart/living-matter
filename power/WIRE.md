# Rat on the wire · change when unhappy

**Selfish search changed which settings survived. We found little evidence that it mattered where those settings ended up.** The most successful adjustable parameter was the intake threshold. Rest duration gave the largest advantage over blind adjustment, but allowing only a short spell of exploration did much better still.

[Registered plan](WIRE-PLAN.md) · [Follow-up tests](WIRE-CHECK.md) · [Results and paired comparisons](wire_summary.csv) · [All discovery runs](wire.csv)

## The rule

Every 16 steps each cell counts its own switches. At 15 or more it keeps its setting. Otherwise it takes one random step up or down along the allowed range. At an endpoint either direction takes it inward. The cell never asks how its neighbours are doing or even whether its previous change helped. Everyone starts with the same setting, almost the same charge and an identical supply.

The seven experiments each vary just one quantity. The supply is common to the entire sheet, with 512 steps each at steady 1.35, steady 1.55, broadband averaging 1.35, then back to 1.35. There is no spatial prompt. Each percentage below is switches per original site per step, averaged over the full four phases and 12 paired seeds on 32 × 32 sheets. This measures switching capacity used, not energy efficiency or survival. The target of 15/16 is an external design choice embedded in each cell.

## First screen

| Mutable parameter | Change if unhappy | Best uniform fixed | Fixed random | Blind changes | Adaptive alone |
|---|---:|---:|---:|---:|---:|
| Coupling resistance | 51.90% | 51.90% | 51.90% | 51.90% | 51.90% |
| Intake threshold | **80.34%** | 51.90% | 79.30% | 79.32% | 25.83% |
| Switching threshold | 69.19% | 51.90% | 65.48% | 68.04% | 18.68% |
| Refractory duration | 57.97% | 51.90% | 39.77% | 38.69% | 21.38% |
| Positive feedback | 78.91% | 52.02% | 78.63% | 78.54% | 29.10% |
| Export tendency | 51.90% | 51.90% | 51.90% | 51.90% | 51.90% |
| Directional sensitivity | 51.90% | 51.90% | 51.90% | 51.90% | 51.90% |

The blind sheet gets the same signed attempted moves, including zeros, randomly reassigned at each 16-step boundary. It inherits the search volume from the live population. Fixed random settings are independent draws, held throughout. The uniform control is the best single grid point over the full sequence. The summary also gives phase-specific best settings. The previous fixed [Memory rule](SYMMETRY.md) scored [80.69%](wire_memory.csv) under this same sequence. None of these searches beat that reference overall.

Resistance was our first bet. Changing a conductance cannot produce flow between two sites with identical charge. The tiny differences here decayed before they produced different switching decisions. The [whole-sheet movie](wire_resistance.gif) shows settings continuing to wander under identical activity. The same limitation applies to both directional rules with these starts.

## A striking win against the wrong comparison

![Whole sheets with changing rest durations, blind changes and static random durations](wire_refractory.gif)

Top is switching over 16 steps. Bottom is the setting in use during those steps, before the next change. Dark means low. Each panel contains every site of seed 1. A zero rest is dark in the lower panel. It is the only setting that can sustain 15 switches out of 16. A longer rest caps the owner's rate at half or less. Slow sites must keep searching while a successful zero-rest site can stop. This asymmetry makes blind search an easy opponent.

Only rest duration passed the initial five-point test against all four controls on both sheet sizes. It beat the best fixed duration in all 12 pairs at each size. The stronger controls ask whether the same population mix works equally well when different sites own the settings.

| Rest-duration test | 32 × 32 | 64 × 64 fresh seeds |
|---|---:|---:|
| Change if unhappy | 57.97% | 58.15% |
| Blind changes | 38.69% | 38.82% |
| Reshuffle the exact setting distribution every block | 57.12% | 57.30% |
| Reassign whole setting histories to different sites | 57.83% | 58.02% |
| Stagger the assessment times | 59.42% | 59.56% |
| Explore for 64 steps, then set everyone's rest to zero | **70.80%** | **73.58%** |

The last comparison keeps the energy differences generated during the opening 64 steps. It was specified after seeing the first screen. It is an imposed stop, not self-discovered behaviour. It beat ongoing rest adjustment in every pair at both sizes. A plausible explanation is that early exploration breaks synchrony while ongoing random rests repeatedly prevent switches. We did not isolate the minimum necessary exploration time.

## The best absolute performer

![Whole-sheet intake threshold evolution under four common power conditions](wire_admission.gif)

| Phase | Self-adjusting intake | Blind changes | Fixed random | Self-adjusting rest |
|---|---:|---:|---:|---:|
| Steady 1.35 | 97.97% | 97.50% | 97.69% | 76.25% |
| Steady 1.55 | 93.41% | 90.98% | 90.82% | 58.02% |
| Broadband | 31.21% | 30.88% | 31.02% | 25.27% |
| Return to 1.35 | 98.78% | 97.93% | 97.69% | 72.33% |

Under broadband, no intake assessment met the target on the original sheet set. Every site kept searching. The rest-duration trials also recorded almost no happy blocks. The rule cannot tell whether its own choice or the environment is responsible for a miss.

The advantage of intake adjustment over blind changes was repeatable but small, about one percentage point overall. Reassigning entire intake histories cost 0.52 points on the small sheet and 0.55 on the larger one. Unlike changing rests, continued intake adjustment beat brief exploration (71.84% and 74.65% for brief intake exploration).

## Did the arrangement matter?

Freeze the final settings, continue at 1.35 and compare intact and randomly permuted maps. Also apply both maps to fresh, equally initialised sheets. The observer performs these interventions in diagnostic copies only.

| Mean loss from shuffling, percentage points | 32 continuation | 32 fresh | 64 continuation | 64 fresh |
|---|---:|---:|---:|---:|
| Intake | 0.99 | 1.00 | 0.98 | 0.97 |
| Rest | 0.15 | 0.10 | 0.13 | 0.10 |

Neither reached the five-point criterion. On the larger sheets the intact map did outperform the shuffled one in all 12 pairs for both settings in both comparisons. There is a small placement effect. Most of the output survived scrambling. Do not equate the five-point decision rule with a test of statistical significance.

**Decision.** Close the seven-way screen. There is a useful population-level selection effect, but no large advantage from matching settings to particular cells or positions. The next question is whether a cell can learn when to stop exploring by comparing its recent performance with its own past instead of chasing an unreachable absolute target. A future test must beat brief exploration and reallocated histories, with its scoring rule fixed before running.

## Data and reproduction

[Controls](wire_controls.csv) · [Replication](wire_replication.csv) · [Extra controls, 32](wire_extra32.csv) · [Extra controls, 64](wire_extra64.csv) · [Simulator](wire.cpp) · [Audit](wire_audit.py)

Use a clean checkout, Python 3, NumPy, Pillow, DejaVu Sans and g++ with OpenMP. Run from the repository root. Seeds can be simulated in parallel within a family. The reference uses the prior compiled D model. Inputs and temporary movie frames use /tmp, so run one reproduction at a time. The first translation check caught order-dependent round-off at the wraparound seam. We discarded that pass, recomputed flux sums in a fixed local order and reran the screen. The exact translation checks passed on both sizes.

```sh
cd power
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared symmetry.cpp -o dynamics_d.so
g++ -std=c++17 -O3 -ffp-contract=off -fopenmp wire.cpp -o /tmp/wire_sim
export OMP_NUM_THREADS=6
python3 wire.py
python3 wire_extra.py
python3 wire_movie.py
python3 wire_audit.py
```

The main and extra ledgers repeat self runs for matching, not additional evidence. fixed0 is the lowest setting. k0–k8 are counts after the final adjustment of a phase. early and late cover 128 steps each. happy and adjust are fractions of assessments. For replay, histogram and brief controls adjust counts actual changes. In wire_summary.csv phase 0 means the mean over all four phases. Named comparisons are separate 512-step continuations. Memory is an external comparator, not the feedback gain family. Assessment staggering leaves physical updates synchronous. Sensing and search energy costs are omitted.
