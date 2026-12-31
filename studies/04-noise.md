# 4 · Does the neighbour need to respond?

A neighbour drawing current at the right time helped. **A neighbour able to react to the target's own difficulty rarely helped more than a recording.** That distinction qualifies the [steady-supply result](03-supply.md).

![Same noisy supply applied to live and replayed copies, followed by a local intervention](noise.gif)

The upper rows show A firing while we change B's load timing. The lower rows add a resistor to A during the grey band. B either stays live or repeats its original switching under the same noisy supply. The film shows sheet 23 with noise seed 401. The counters cover the whole second. The local test below scores only the grey band.

## Is timing important?

From the same state after 2.1 s at 3 V, drive the centre with twenty independent uniform draws between 2.94 and 3.06 V, each lasting 50 ms. Record both switch traces. Then take turns replacing one switch's conductance with a replay. Its capacitor and the rest of the sheet remain live. An unshifted replay reproduced both switch traces and the final sheet state exactly in every trial.

We counted 10 ms intervals containing at least one closure of the target. Each row averages 54 comparisons across the three earlier pairs, two directions and nine noise histories (401–409). They share supplies and cells, so they are not independent samples.

| Neighbour | Active intervals per 100 | Entirely off | Entirely on | Closures per second |
|---|---:|---:|---:|---:|
| Live or exact replay | 65.69 | 13.07 | 21.13 | 446 |
| Shifted 250 ms | 60.06 | 17.02 | 22.76 | 406 |
| Shifted 450 ms | 60.44 | 15.80 | 23.57 | 403 |
| Mean conductance in each 10 ms | 65.67 | 13.11 | 21.04 | 446 |
| Same means one interval late | 65.19 | 13.39 | 21.28 | 441 |

Intervals containing only a reopening can fall outside all three counts. The 250 ms shift lost in 44 comparisons, tied in two and won in eight. Excluding the pilot history, live scored 65.90 against 60.02 shifted and 65.88 averaged. Aligned averages use future information within a bin. All delays wrap around the one-second record, so even the delayed comparison is an offline test. Both averages and shifts preserve mean conductance. Voltages can change, so actual switch heat differs by up to 1.63% in the main sweep.

The result suggests that matching the changing load on a coarse timescale explains most of the benefit for this stimulus and score. It does not rule out a role for precise timing with faster disturbances.

## Does responding specifically to A help A?

A and B both see the central supply. To separate that common influence from a response to A, we added a resistor from A to ground from 250 to 750 ms. In one copy B could react. In the other B replayed its unperturbed switching for exactly the same supply. We repeated with A and B swapped.

The first 40 kΩ probe stopped every tested target on sheet 23 during the load, even though its partner reduced its conducting fraction. We therefore tried a lighter 100 kΩ probe. Here are the mean active intervals out of 50 during that load.

| Sheet | Before adding a load, same time window | Live partner | Replay | Live wins / ties / losses |
|---|---:|---:|---:|---:|
| 17 | 31.33 | 41.17 | 41.67 | 0 / 12 / 6 |
| 23 | 33.56 | 11.17 | 13.28 | 1 / 2 / 15 |
| 100 | 31.06 | 40.00 | 40.83 | 0 / 9 / 9 |

The extra load itself often helps a target prone to getting stuck on. It hurts one prone to staying off. Across all sheets, allowing the partner to respond cost an average of 1.15 active intervals out of 50 compared with replay. We have no convincing evidence here of rescue by the particular partner tested. Other cells still respond in both copies. This test says little about whether the group can maintain activity elsewhere, or about learning.

## Checks and reproduction

[Predictions](predictions.md) · [Noise data](noise.csv) · [Half step](noise-fine.csv) · [40 kΩ](probe25.csv) · [100 kΩ](probe10.csv) · [100 kΩ half step](probe10-fine.csv)

The main step was 100 µs. At 50 µs on histories 401–403, live beat a 250 ms shift by 4.22 intervals per 100, versus 4.44 at the original step for the same histories. Live lost to undisturbed replay by 1.17 intervals per 50 in the lighter local test at half step. Target 0 is A, 1 is B. The energy check includes the extra resistor, replay conductances and Euler correction. The ideal external replay apparatus itself has no modelled operating cost.

Use the [study 3 setup](03-supply.md) and rebuild the C loop before running from the repo root.

```sh
gcc -O3 -march=native -ffp-contract=off -fPIC -shared step.c -o step.so
python3 check_step.py
python3 noise.py
python3 feedback.py
python3 noise_movie.py
```
