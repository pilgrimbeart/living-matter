# Round 1 · what defied prediction?

[Protocol](PROTOCOL.md) · [512 predictions](MATRIX.md) · [64 noise predictions](noise.csv) · [576 results](results.csv) · [9 reruns](checks.csv) · [Movie atlas](ATLAS.md)

We ran the registered cases in order. **Three crossed the surprise threshold. Two survived the first checks. Neither helped cells keep cycling inside the interruption.** The most interesting effect was a stationary pattern that the maintenance test could never reward.

Each row used one parameter setting and one shared starting seed. The predictions came from combining expectations about the ingredients. The automated test covered a specific measurable part of each prediction. Falling below threshold does not confirm the entire verbal forecast. The comparisons share equations and inputs, so counts describe this search only.

| ID | Prediction under test | Observed excess W over isolation | Review |
|---|---|---:|---|
| 210 | Little variation within equally driven columns under a gradient | 0.1345 | Persistent sparse sites with slow positive feedback and heat exchange. Replicated. |
| 238 | Little spatial variation once both pulsating spots stop | 0.1298 | An outline of the final spot with competing local processes and heat exchange. Replicated. |
| 296 | No relative improvement in cycling as supply falls | 0.1575 | Rejected. Cycling fell from 1% to zero. The isolated control fell further. One new seed missed the threshold. |

The registered limit was +0.12. All three scored S=1, L=0. Another 35 scored S=0, L=1 and 538 scored zero on both. No higher scores. Signed tests miss large negative departures such as 149 (about −0.21). None of the [64 broadband histories](NOISE.md) showed cycling inside the disconnected patch.

## 238 · what exactly was remembered?

The initial schedule stimulates two different places at different rates. At t=80 the last filled spot had 13 high sites. Eight remained at 120. To separate retention from the later power cuts, follow-ups held the entire sheet at 0.52 from 80 onwards. At 200 those eight sites were still high. Omitting the last pulse left zero. Giving just the last pulse produced the same eight. The earlier train was dispensable.

![Filled inputs and surviving patterns, original Euler step](outline.gif)

The geometry tests came **after** spotting that all eight were edge cells. We wrote each shape for two time units and compared survivors with the pixels having at least one of their four neighbours outside the shape. The movie shows the original Euler calculation. A separate [Runge–Kutta implementation](rk.py) checked the result for longer.

| Filled input | Inner boundary | Euler at 200, step 0.1 | RK4 at 600, steps 0.1 and 0.05 |
|---|---:|---:|---:|
| Point | 1 | 1 | 1 |
| Disc radius 2 | 8 | 8 | 8 |
| Disc radius 3 | 16 | 16 | 16 |
| Disc radius 4 | 20 | 20 | 20 |
| Square 7 × 7 | 24 | 24 | 24 |
| Bar 3 × 11 | 24 | 14 | 24 |

At 0.52 every RK4 survivor map matched pixel for pixel at both observation times. Halving the Euler step also restored the complete bar. **The supply matters.** At 0.50 only the square's four corners survived. At 0.54 the smallest disc retained 12 sites including interior pixels. These are finite observations with continuing input.

A plausible explanation follows from the equations. Activity creates local heat, which suppresses activity. Heat diffuses away more easily where a hot site borders cool neighbours. Two mutually inhibiting local processes can hold the resulting contrast. The local rules include competition and diffusion explicitly. They have no edge detector or knowledge of the stimulus geometry.

- Isolating sites or cutting heat exchange at 120 eliminated the eight survivors. The result also held on a 40 × 40 sheet with exchange.
- Erasing one left seven. Erasing all left zero. There was no repair.
- A common pulse at 150 changed the response of previously inactive sites. Compared with an unwritten twin, peak activity was lower by 0.216 next to the square's rim and 0.025 elsewhere among inactive sites. This demonstrates an effect on later dynamics. Whether that helps the material remains open.

[Geometry and probe](outline.csv) · [Independent integration](rk.csv) · [Ablations](thermal.csv) · [Follow-up predictions](CHALLENGES.md)

## 210 · which sites stay high?

![Heat exchange and erasure in 210 and 238](heat.gif)

Nine sites survived under uniform follow-up power at 200. Starting every site identically removed the variation within columns and left no high sites at 200. Removing exchange also eliminated them. The sheet amplified starting differences. After erasing all ten high sites at 120, two different sites became high. Both had residual activity before the erasure. None of the original ten recovered. An initial erasure trial mistakenly maximised positive feedback in this model. We discarded it and repeated with both activity and feedback reset to zero.

## Did coupling help during damage?

In 540 of 576 cases no patch site met the cycling criterion during either 6 × 6 cut. The largest mean gain over isolation was 4/36. No central 2 × 2 site qualified. The test favours oscillators and eliminates the only input to some production laws. Failure here cannot exclude other forms of maintenance.

![Small interruptions with and without links](small.gif)

We ran [two more severities for every case](scale.csv) and [three checks each](scale_checks.csv) on all 74 changes exceeding 25 percentage points in magnitude. These tests are exploratory.

- With a 2 × 2 cut, 46 gains exceeded 25 points and 40 held up. In 009, 137, 192 and 384 disconnecting exchange removed the apparent rescue. Every interrupted site borders driven neighbours.
- With half supply on 6 × 6, 13 gains exceeded 25 points. Only 477, 479 and 480 passed all checks. All share spring coupling and slow negative feedback. Nine of 15 large losses repeated too. In [longer runs](long.csv) isolated sites could eventually cycle and the measured advantage depended on step size. A range threshold can reward a transient.

**Decision.** Retire cycling under a complete cut as the sole test of function. Keep it as a control. The next comparison should ask whether the arrangement of an existing trace changes the fate of other sites during a later disturbance. Compare a closed rim with scattered sites matched for activity and heat, a broken rim and an unwritten twin. Freeze the predicted direction and measurement before running it. No present result establishes learning or autonomous self-maintenance.
