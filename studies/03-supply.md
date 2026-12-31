# 3 · Can a live neighbour beat a resistor?

**Yes, if the resistor has to stay the same.** With a live neighbour, each pair kept firing across a wider range of supply voltages. At the edges a resistor retuned for each new supply could do the job too.

![Paired supply steps and recovery](supply.gif)

Watch the gold rows. When supply falls in the upper sheet, both targets with fixed loads stick **off**. When supply rises in the lower sheet, they stick **on**. In the live copies the neighbours ease off or draw more current as needed. The white rows use a voltage-dependent resistor. Each bar counts closures over 10 ms. With no closures the line shows the fraction of time conducting.

## How wide is the window?

We stepped the central supply independently to 49 settings from 2.880 to 3.120 V, 5 mV apart. Each run started from the same 3 V state for that seed. A target had to close at least twice in each of the last two 100 ms windows of a 500 ms hold. These are inclusive sampled ranges, with no gaps.

| Sheet | Both live | Fixed at 3 V calibration | Voltage-dependent resistor |
|---|---|---|---|
| 17 | 2.925–3.010 V (18) | 2.945–3.010 V (14) | 2.930–3.005 V (16) |
| 23 | 2.995–3.100 V (22) | 3.000–3.060 V (13) | 3.010–3.085 V (16) |
| 100 | 2.930–3.000 V (15) | 2.960–3.000 V (9) | 2.935–3.000 V (14) |

For a replacement column we watch A with B replaced, then B with A replaced in a separate copy. Both tests must pass. All other cells and capacitors stay live. The first two pairs come from [study 2](02-pair.md). For a fresh check we took the closest pair of repeaters within √10 pitches in the first eligible seed starting at 100. Seed 100 qualified with (3,6) and (0,7). We screened with 1 ms state samples over two 100 ms windows, then scored at full resolution. These three close pairs cannot establish prevalence.

## Could a better resistor do it?

- **Try 21 fixed conductances.** For sheet 23 at 3 V, target A kept firing with B set anywhere from 0 to 20% of the way from open to closed, in 5% steps. At 3.095 V it needed 80–100%. B showed the same separation (0–25% versus 80–100%). Sheet 17 also had disjoint sets at 2.930 and 3.010 V. Extending the live and 3 V calibrated tests to 2 s at those four settings preserved the outcomes.
- **Let the resistor sense local voltage.** Its conductance rises linearly from open to closed between the original thresholds and clips outside. It recovers some of the range. Quadrupling the slope around the midpoint still misses at least one live endpoint per sheet. In the film the white traces on sheet 23 briefly restart on return to 3 V. Even an undisturbed copy with this replacement stops at 3 V, so this is no evidence of lasting damage.
- **Give the resistor the answer.** At each live endpoint and at 3 V we measured each partner's mean conductance over the final 200 ms, then reran from the initial state with that fixed value. Both directions passed at all seven distinct sheet/voltage combinations at both time steps. On sheet 23, B went from about 12% conducting at 2.995 V to 95% at 3.100 V. The cell achieves that change with only local voltage and its existing switch.

The live partner provides automatic load regulation. This experiment supplies no evidence of learning, and precise timing was unnecessary for the endpoint tests. It remains open whether timing matters under a changing supply within a run.

## Checks and reproduction

[Predictions](predictions.md) · [Per-target results](sweep.csv) (1 means sustained, blank means untested). The [disc](01-disc.md) is unchanged. After 2 s at 3 V we estimate duty over 100 ms, then branch. The movie includes an extra 100 ms at 3 V before the step and 200 ms after returning. Halving the 100 µs step preserved all live and fixed joint ranges. The variable resistor was rechecked at the endpoints and 3 V. The C loop accelerates the same synchronous Euler update. An independent Python check compares 400 steps against direct link currents, capacitor energy and losses including the replacement load and Euler correction.

Run from the root with the earlier Python dependencies and GCC on Linux.

```sh
gcc -O3 -march=native -ffp-contract=off -fPIC -shared step.c -o step.so
python3 check_step.py
python3 -c 'from supply import fresh; print(fresh())'
python3 supply.py
python3 -c 'from supply import pairs,sweep; [sweep(s,50) for s in pairs]'
python3 extremes.py
python3 shunt.py
python3 -c 'from shunt import edges,recovery,rematch; edges(); recovery(); rematch()'
python3 supply_movie.py
```
