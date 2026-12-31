# What happens when every site sees the same challenge?

**Refusing surplus at the source worked better than burning it off.** Sharing charge helped cells with crude on/off inputs under steady overload. Persistent specialisation appeared in a different trial and reduced output.

No cells, regions or structures were selected for a job. Each live trial has one rule, one spatially uniform supply and a periodic sheet. Initial stored energy is the sole spatial difference. The apparatus changes power over time. All permutations and translations are separate controls after development. No score, clock reading or global signal is fed back to the cells.

## G · What if a cell can refuse power?

[Predictions](GATE-PLAN.md) · [288 runs](gates.csv) · [Model](gates.py)

![Switching and refusal in the same whole sheets](gate.gif)

Top shows fraction of steps switching. Bottom shows the fraction of input refused. Frames start at single steps then sample 12-step windows every 24 steps. Both movies use seed 1. Tables average 12 paired seeds over steps 241–720. Each cell can switch at most once per step. Percentages are fractions of that ceiling, **not energy efficiencies**. The supply is 1.35 units per step on average over the full run, and one switch costs one unit.

| Intake rule | Steady | Alternating | Broadband | Equal-weight mean |
|---|---:|---:|---:|---:|
| Forced, isolated | 50.0% | 30.0% | 34.1% | 38.0% |
| Forced, linked | 44.4% | 30.0% | 34.1% | 36.2% |
| On/off, isolated | 62.9% | 28.3% | 30.3% | 40.5% |
| On/off, linked | 96.7% | 28.3% | 30.1% | 51.7% |
| Limit to headroom, isolated or linked | 100% | 80.0% | 69.4% | 83.1% |
| Limit and offer excess to neighbours | 100% | 80.0% | 69.4% | 83.1% |

The binary gate admits the entire packet only if it fits. The continuous limiter admits just enough to avoid crossing the upper switching threshold. The latter is a deliberately supplied local solution. It won without collective organisation. The one-hop routing test passed essentially zero additional energy during measurement because neighbours had no spare headroom when surplus was offered.

### Where does the power go?

Energy per linked site per step under steady supply, with storage drift below 0.0001.

| Rule | Offered | Used for switches | Lost internally | Never admitted |
|---|---:|---:|---:|---:|
| Forced | 1.350 | 0.444 | 0.906 | 0 |
| Binary | 1.350 | 0.967 | 0.018 | 0.365 |
| Limited | 1.350 | 1.000 | 0.033 | 0.317 |

Refusal means the source keeps the unused energy. The model assumes costless admission control, with no mechanism for using the retained energy later. A physical reflector would require a model of propagation and what happens to returned energy. These results cannot establish system-wide energy savings in a source that must dump the surplus. The binary rule has the lowest internal loss here. The limiter switches slightly more and carries a larger leaking reserve.

### B · Does the on/off gain need stable neighbours?

[Follow-up predictions](BINARY-PLAN.md) · [240 runs](binary.csv) · [Controls](binary.py)

| Initial charge and size | Isolated | Linked | Shuffle once | Shuffle every step |
|---|---:|---:|---:|---:|
| [0,1), 32 × 32 | 62.88% | 96.73% | 96.75% | 99.64% |
| [0,1), 64 × 64 | 62.87% | 96.74% | 96.74% | 99.66% |
| 0.5 ± 0.001, 64 × 64 | 62.92% | 62.92% | 62.92% | 62.92% |
| Exactly 0.5, 32 × 32 | 62.92% | 62.92% | 62.92% | 62.92% |

An isolated site can be too full to accept the next whole packet and too empty to switch. It then waits for leakage. Neighbours at different stages can move charge across that gap. The tests support this explanation. Translation reproduced the live trajectory. Disrupting stable neighbourhoods did no harm. Repeated reshuffling is an artificial mixing control with different transport, never an eligible design. No persistent role passed. A broad initial spread mattered. The gain disappeared with nearly identical starting conditions and did not extend to the changing challenges.

## U · Did cells spontaneously specialise under forced intake?

[Registered grid](UNIFORM-PLAN.md) · [468 primary rows](uniform.csv) · [Control continuations](uniform_controls.csv) · [Negative-result check](UNIFORM-CHECK.md) · [Replication](uniform_check.csv)

![Full populations under uniform forcing, including the persistent underperforming pattern at top left](uniform.gif)

The upper left sheet developed spatial structure under constant power. No input drew those lines. The rows use steady 1.35, alternating 30 steps each at 0.60 and 2.10, and squared broadband drive. The middle column is the highest throughput linked rule per row, taking the first tie. The right uses that same rule in isolation. Each frame averages 12 steps.

Across all three challenges the mean switching rates were as follows.

| Loss on overload | Alone | Weak exchange | Standard exchange | Contrast-dependent |
|---|---:|---:|---:|---:|
| 50% | 20.20% | 20.20% | 20.20% | 20.20% |
| 70% | 38.03% | 38.02% | 36.16% | 38.03% |
| 90% | 40.88% | 40.88% | 40.87% | 40.88% |

Only the 70% standard case under steady supply passed the persistence criterion, in 12 of 12 seeds. The registered quartiles were hard to interpret because many cells tied. Counting literal silent sites separately, 925 of 12,288 never switched during measurement. They imported an average 0.140 units per step on top of their own 1.35. **No cell in those runs switched more often than its isolated counterpart.** The whole sheet fell from 50% to 44.4%. One shuffle reduced it further to 42.7%, but repeated mixing restored 49.8%. An existing arrangement can outperform one disruption while still being worse than independence.

On fresh 64 × 64 sheets with broad initial charges the result repeated in 12 of 12 runs. Output was 44.5% before a low-power interval and 43.1% after returning to overload. Only 9.4% of the originally silent cells remained silent on average. With tiny initial differences both plateaus yielded 50% and no roles. No eligible linked rule beat the best eligible isolated reference by the required five points. The unrestricted plain reference bypasses the cutoff and is excluded from that comparison.

## Decision and reproduction

Close this grid. We found a benefit of exchanging charge under one input constraint and a cost of persistent differentiation under another. Neither demonstrates spontaneous optimisation from near-identical starts. The next challenge worth testing is whether a common time-varying input can generate the useful phase spread from tiny fluctuations and sustain it after the input settles. Register the comparison before running. No spatial pattern or assigned diversity should be supplied.

Use Python 3, NumPy, Pillow and DejaVu Sans. From a clean checkout the following regenerates the outputs. The audit checks stored energy ledgers, agreement between repeated conditions and GIFs.

```sh
cd power
python3 uniform.py
python3 uniform_controls.py
python3 uniform_check.py
python3 gates.py
python3 binary.py
python3 uniform_movies.py
python3 verify_uniform.py
```

[Grid](uniform.py) · [Control selection](uniform_controls.py) · [Size and initial spread](uniform_check.py) · [Movies](uniform_movies.py) · [Audit](verify_uniform.py)

The controls table repeats isolated references for each selected rule. Correlations of constant fields are recorded as zero. Flow is positive for net imports. In gates.csv refused is the original offer declined, redirected is the portion taken up elsewhere and unadmitted is the difference. All rates in that table are per site per step. The broadband mean in the measured window can differ slightly from the full-run mean. These are simultaneous discrete updates with ideal thresholds and no physical switching costs beyond the energy ledger.
