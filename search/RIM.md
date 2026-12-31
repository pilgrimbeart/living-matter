# Round 2 · a local shadow of heat

[Registered comparison](RIM-PLAN.md) · [All 2,024 runs](rim.csv) · [Follow-up bets](RIM-EXTRA.md) · [238 follow-up runs](rim_extra.csv) · [Case 238 origin](RESULTS.md)

**A rim makes nearby cells harder to activate. We found no evidence that the sheet needs a closed boundary for that effect.** The stored heat alone could reproduce the response at the most informative pulse strength. Calling suppression useful assumes that the pulse is unwanted.

## The paired experiment

![Activity above, stored heat below, cumulative crossings at bottom](rim.gif)

Each panel is the whole 20 × 20 sheet. Top shows activity x, middle shows heat z on a scale capped at 0.5. The white box marks the 25 test sites. Bottom maps show which of those sites ever exceeded x=0.5 after pulse onset. Playback slows around the pulse. The example uses 0.72, the largest difference in the registered sweep.

Write a filled square and let its 24-site rim stabilise. Swap active sites with quiet ones to shift three sites one row out or scatter all 24 outside the square. These interventions preserve total activity, competing state, the entire heat map and the interior at the instant of rearrangement. A fourth sheet receives no writing pulse. Wait 20 units, then challenge the entire sheet for two units and watch for another 30.

All rearranged sheets still had 24 high sites at challenge. They had since developed different heat distributions. Mean interior heat was 0.169 for the rim, 0.156 for the shifted side and 0.018 for scatter. Total heat was actually greater for scatter (23.44 versus 20.46). The unwritten control has essentially zero heat.

| Uniform pulse | Intact | Shifted side | Scattered, 20 layouts | Unwritten |
|---|---:|---:|---:|---:|
| 0.68 | 0 | 0 | 0 | 25 |
| 0.72 | 5 | 8 | 25 | 25 |
| 0.76, 0.80, 0.84, 0.88, 0.92, 0.96, 1.00, each | 25 | 25 | 25 | 25 |
| Mean fraction activated | 80.0% | 81.3% | 88.9% | 100% |

The rim reduced recruitment by **8.89 percentage points** against scatter and 20 against blank. The registered criterion required at least 10 against both. The shifted side cost 1.33 points. The very centre responded equally often in all three written arms. All interior sites returned below threshold by the end. Neither sham nor outside-only pulses activated any interior sites in the live comparison, even on the blank sheet. There was no incoming wave to block.

## What carried the effect?

With no wait, the three written arms averaged the same 80% recruitment. Flattening each heat field to its own mean and removing diffusion at challenge gave 88.9% for all three after the wait. Freezing the heat map instead gave 80%, 81.3% and 99% at step 0.1. That last intervention also prevents new heat from turning sites off, so many stayed high artificially. It is a poor model of recovery.

![The heat transplant comparison at 0.72](rim-heat.gif)

In a separate follow-up, immediately before the 0.72 pulse we erased the rim while leaving heat in place, transferred just its heat field to a blank sheet, or replaced the rim's heat with the blank field. The first two reproduced the same five interior crossings as the intact sheet. The cold rim allowed all 25. Thus **the spatial heat field was sufficient at this strength**, even without the active sites that generated it. Across the 17 finer levels, the mean counts were 8.12 intact and 8.82 heat only. The ongoing dynamics still matter.

Moving three sites three rows away opened a gap even for diagonal neighbours. At 0.72 a side gap recruited ten, a corner gap seven. The extra crossings appeared close to the displaced sites. A steep local response combined with diffusing inhibition explains the data without a special rule for enclosure. This comparison cannot exclude every effect of closure at other scales.

## The trace itself can be lost

![Stronger challenge at 0.84](rim-strong.gif)

| Pulse | Interior crossings | Original rim sites high after recovery |
|---|---:|---:|
| 0.730 | 9 | 24 |
| 0.735 | 9 | 16 |
| 0.740 | 13 | 4 |
| 0.745 | 21 | 0 |
| 0.755 | 25 | 0 |

A disturbance can erase the structure while some of its influence is still observable in the response. This finer sweep was exploratory. The original coarse score stands. At present there is no evidence for repair, learning, or a survival benefit. The next comparison should ask whether the trace can selectively attenuate a repeated input while leaving an equally strong unfamiliar one detectable.

## Checks and reproduction

The model is dimensionless. Heat is a state variable, not a calibrated energy measurement. All layouts use one base sheet. The 20 scatter seeds change placement only. The cases are related controls, not independent samples. At half step all live activation counts, final counts and finer sweep activation maps agreed. Frozen scatter averaged 98.98% at half step. A separate NumPy implementation checks all three integrator modes over a nonuniform pulse.

Use the [round 1 environment](REPRODUCE.md) including model.so for the shared movie helpers. From the repository root run the following in a clean checkout. The scripts regenerate both CSVs and three GIFs.

```sh
cd search
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared rim.cpp -o rimlib.so
python3 rim.py
python3 rim_summary.py
python3 rim_extra.py
python3 rim_movie.py
python3 rim_check.py
```

In rim.csv the fraction and centre columns refer to crossings at any time, and final_inside and final_all are counts at the end. The follow-up mask is a 25-character row-major bitmap of the interior from top left. final_rim counts high sites at the original 24 coordinates.
