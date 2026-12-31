# 2 · Can two cells keep each other firing?

**Each can supply a load the other needs. A resistor can do the same job.** We found two pairs near opposite edges of the firing window. [Disc setup](01-disc.md) · [Predictions](predictions.md)

## Take one switch out of action

![Seed 17, opening either switch stops the other](pair.gif)

A and B are three columns and one row apart. Each row starts from the same sheet at 2.1 s. For 100 ms we replace one switch with its open, closed or time-averaged conductance, leaving its capacitor and all other cells live. Then we release it for 100 ms. Its threshold state continues to track voltage during substitution. The mean uses the fraction of time conducting in the preceding 100 ms. The intact copy runs alongside.

In seed 17, holding either switch **open** leaves its partner continuously **on**. Removing a current drain gives the other cell too much supply to reset. At the mean conductance both partners retain their usual firing counts.

![Seed 23, closing either switch stops the other](pair23.gif)

In fresh seed 23 the closest repeating pair showed the reverse. Holding either **closed** leaves its partner continuously **off**. Their normal conducting fractions are only 10% and 15%, compared with 71% and 80% in the first pair.

| Switch changed → cell measured | Intact | Open | Closed | Mean | After release of suppressing load |
|---|---:|---:|---:|---:|---:|
| 17 A → B | 25 | 0 | 38 | 25 | 24 |
| 17 B → A | 36 | 0 | 46 | 36 | 35 |
| 23 A → B | 18 | 26 | 0 | 19 | 19 |
| 23 B → A | 12 | 25 | 0 | 12 | 10 |

Counts cover the last 50 ms of each 100 ms interval at 100 µs steps. At 50 µs all four suppressions and recoveries persisted. The mean loads gave 25, 37, 21 and 14 closures versus 25, 36, 21 and 14 intact. Check the GIFs for transients. Both directions are separate interventions. The load change can propagate through other cells. These selected examples say little about prevalence.

## How we found the first pair

![Freeze all other switches at 2 seconds, seed 17](freeze.gif)

With each site's four neighbours held at their late mean voltages, only one of the five repeaters in seed 17 satisfies the lone-cell cycling inequalities. But this removes passive electrical feedback too. We therefore froze all other switches at their instantaneous state at 2 s and let all capacitors evolve. Four of five continued firing, and all four did in seed 42. At 50 µs steps all five continued in seed 17. The blanket freeze depends on which states we happen to capture. That prompted the controlled substitutions above.

**Limit.** The data show reciprocal sensitivity and recovery. No evidence yet that the timing of one cell's switching is necessary for the other to keep going, or that experience improves anything. A more demanding test would vary the central supply while comparing each live partner against the same fixed resistor fitted at 3 V. Does switching widen the range where both can keep firing?

From the repo root, using the [same dependencies](01-disc.md), run

```sh
python3 freeze.py
python3 pair.py
python3 movies.py
```

All branches use the 3 V disc with 0.99 reopening ratio. Freeze uses seeds 17 and 42 at 100 µs and 17 at 50 µs. Pair uses 17 and 23 at both steps. Coordinates are relative to the centre, positive y down. Films use 100 µs. Substitutions are passive conductances. The energy audit covers the baseline disc, excluding any apparatus cost of imposing the interventions.
