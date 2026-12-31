# Predictions before running

1. A lone cell with R_s = 10 kΩ, C = 1 µF, G = 0.1 or 50 µS and thresholds 0.9 and 1 V should cycle for 1.001 < Vs < 1.35 V. A single startup crossing could masquerade as firing. Check repeated crossings and the final switch state at 0.8, 1.15 and 1.6 V.
2. With 1 kΩ links I expect a thin firing band between latched and idle cells. But four stiff neighbours could hold the switch inside its hysteresis window indefinitely. Look for repeated closures in two late intervals, compare identical cells with 1% threshold spread and check equivalent sites under reflections and quarter turns. If the band freezes, test whether reducing hysteresis lets the same network keep cycling.

3. The first 3 V symmetric disc latched. Try 0.99 V reopening. A 50 µA change against 4 mS local conductance gives about 12.5 mV, enough to span 10 mV. A busy ring could now just be independent oscillators. Freeze each site's neighbours at their late mean and test the single-cell inequalities. Look especially for repeated closures where this fixed feed would not cycle. Compare seeds and step sizes.

4. Four of five repeating cells in seed 17 at 50 µs fail the mean-feed test. I suspect each just drives its own surroundings up and down. Freeze every other switch at its 2 s state while leaving the RC sheet live. If a target stops while its intact twin continues, other switching matters. Check a second seed and a shorter step. This only tests dependence on this timescale and at this frozen phase.

5. Seed 17's (3,−6) stopped. Predict that (0,−7), the closest repeating site, matters through its average load. Hold one switch open, closed or at its previous time-averaged conductance, and test the other in both directions. If both extremes suppress firing but the mean restores it, a suitable static load suffices. If the mean fails too, test more static loads before attributing the effect to timing.

6. Opening either switch stopped its partner at 100 µs. Predict the partner stays conducting from excess voltage, instead of starving. Measure state directly and try a fresh threshold map (seed 23), using the nearest two repeating sites if available. A distant pair need not show the effect.

7. Seed 23 reversed the effect. If this pair sits near the low-current edge, holding either closed should still leave its partner open at 50 µs. A reversal on refinement would undermine the interpretation.
