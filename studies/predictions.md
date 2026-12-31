# Predictions before running

1. A lone cell with R_s = 10 kΩ, C = 1 µF, G = 0.1 or 50 µS and thresholds 0.9 and 1 V should cycle for 1.001 < Vs < 1.35 V. A single startup crossing could masquerade as firing. Check repeated crossings and the final switch state at 0.8, 1.15 and 1.6 V.
2. With 1 kΩ links I expect a thin firing band between latched and idle cells. But four stiff neighbours could hold the switch inside its hysteresis window indefinitely. Look for repeated closures in two late intervals, compare identical cells with 1% threshold spread and check equivalent sites under reflections and quarter turns. If the band freezes, test whether reducing hysteresis lets the same network keep cycling.

3. The first 3 V symmetric disc latched. Try 0.99 V reopening. A 50 µA change against 4 mS local conductance gives about 12.5 mV, enough to span 10 mV. A busy ring could now just be independent oscillators. Freeze each site's neighbours at their late mean and test the single-cell inequalities. Look especially for repeated closures where this fixed feed would not cycle. Compare seeds and step sizes.

4. Four of five repeating cells in seed 17 at 50 µs fail the mean-feed test. I suspect each just drives its own surroundings up and down. Freeze every other switch at its 2 s state while leaving the RC sheet live. If a target stops while its intact twin continues, other switching matters. Check a second seed and a shorter step. This only tests dependence on this timescale and at this frozen phase.

5. Seed 17's (3,−6) stopped. Predict that (0,−7), the closest repeating site, matters through its average load. Hold one switch open, closed or at its previous time-averaged conductance, and test the other in both directions. If both extremes suppress firing but the mean restores it, a suitable static load suffices. If the mean fails too, test more static loads before attributing the effect to timing.

6. Opening either switch stopped its partner at 100 µs. Predict the partner stays conducting from excess voltage, instead of starving. Measure state directly and try a fresh threshold map (seed 23), using the nearest two repeating sites if available. A distant pair need not show the effect.

7. Seed 23 reversed the effect. If this pair sits near the low-current edge, holding either closed should still leave its partner open at 50 µs. A reversal on refinement would undermine the interpretation.

8. At higher supply the live partner should spend more time on and sink extra current. At lower supply it should release current. A resistor matched at 3 V cannot do both. Compare the same target under live and matched feeds at 2.94–3.06 V in 5 mV steps. Require at least two closures in each of the last two 100 ms windows of a 500 ms hold. Count both directions separately and also require both targets to pass. If any gain is merely a transient or a poor choice of resistor, longer holds or a better fixed load should remove it.

9. The 2.94 V edge still has both seed 17 cells cycling. Extend the grid on both sides to bracket the ranges. Expect seed 17 to benefit mainly at low supply, seed 23 at high supply given their starting loads. Recheck with 50 µs steps. At opposite ends of each live range try the same set of static loads. Overlap would weaken the case for changing load.

10. For an independent check take the first seed from 100 upward with two repeaters within sqrt(10) pitches at 3 V, using the nearest pair and breaking ties in row order. Predict improved joint coverage, but distant or poorly matched cells could have little benefit. Count all grid points including any losses.

11. A continuously varying, memoryless shunt might do as well as a firing partner. Replace only the partner with conductance that rises linearly from OFF at its lower threshold to ON at its upper threshold, clipped outside. No fitting. Compare the same 49 voltages. Similar coverage would mean ordinary voltage regulation suffices for most of the gain. This is a removal control, not a change to the cells under study.

12. For the film, start at 3 V, step seed 17 down to 2.93 V and seed 23 up to 3.095 V, then return to 3 V. Expect the fixed-load targets to stick off and on respectively, then recover. Look for any lasting loss in the live or memoryless controls.

13. The linear shunt misses both ends of seed 23. Perhaps the slope alone is too shallow. Increase it fourfold about the midpoint, keeping the same limits, on all three sheets. Check the two live endpoints and 3 V, also at 50 µs. If it spans both ends we cannot credit switching for that advantage. Check the slow return in the seed 23 film against an undisturbed variable-load copy.

14. Give the resistor the live partner's measured mean conductance at each test voltage, even though a single resistor could never know it. If this restores the endpoints the remaining gap can be explained by miscalibration. If not, look for a role for timing or fluctuations.

15. Supply noise. From study 3's 3 V state apply twenty independent 50 ms voltage levels uniformly within 3 ± 0.06 V (noise seed 401). Score the fraction of 10 ms bins with a target closure, each direction separately. I predict fewer empty bins live than with a 250 ms circular shift of the other site's switch trace. But the slow load envelope alone could explain this. Replace each 10 ms of that trace by its mean conductance. If it matches live behaviour, fine timing is dispensable at this resolution. Require exact replay to reproduce the unperturbed trajectory. Test all three pairs.

16. Pilot seed 401 produced one reversal and one tie. Repeat on fresh noise seeds 402–409. I expect the shift to cost more active bins on average than removing individual pulses. Shift the 10 ms means one bin later too. A result as good as the aligned mean would suggest loose timing suffices. Use a second long shift (450 ms), half steps for 401–403, and count fully ON/OFF bins separately. Record actual switch heat as duty matching need not match energy.

17. Is there feedback beyond simply following the same supply? Add an external 40 kΩ resistor across A for the middle 500 ms of each 1 s noise trace. Compare a live B to B replaying its own undisturbed trace for that exact supply. Repeat in reverse. B may ease off, rescuing A from starvation, but if A was already stuck on it may instead cancel a useful load. Expect the largest positive effect in sheet 23 (low duty), little or negative effect elsewhere. Compare 10 ms active bins in the loaded half-second and partner duty, starting with 401–403. A tie would favour common supply tracking. The apparatus supplies the shunt, no new cell rule.

18. At 25 µS, sheet 23's partner eased off but the target stopped completely. Try one smaller disturbance (10 µS) on all sheets to avoid this floor. Repeat 401–409 and halve the step for 401–403. If responsive copies still show no consistent gain, park the claim that reaction to a local disturbance is important under this protocol.
