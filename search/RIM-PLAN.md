# Round 2 · does a trace protect anything?

Registered before running. Keep the case 238 equations, seed 17, periodic 20 × 20 sheet and RK4 step 0.1. Write the filled square as in rk.py. At 150 the 24 high sites should surround 25 quiet sites. Define protection narrowly as preventing unwanted activation inside. A quiet sheet could equally be insensitive to useful signals.

## Paired interventions

1. Keep the outline intact.
2. Open a three-site gap in the middle of the top side by moving those sites one row outward.
3. Scatter all 24 uniformly without replacement outside the original 7 × 7 square, seeds 0–19. No control may directly touch the 5 × 5 measurement region.
4. Never write the square. This control has less stored activity and heat.

Move by swapping x and q with destination sites. Leave the entire heat field z unchanged. Thus the first three arms initially match exactly in total x, q and z and even interior state. Let the maps evolve freely for 20 units. Report any subsequent differences in counts and heat. Also challenge immediately as a control for the shared field.

## Disturbances and bets

Apply a uniform two-unit pulse at each level 0.68, 0.72, 0.76, 0.80, 0.84, 0.88, 0.92, 0.96, 1.00. Return to 0.52 for 30 units. Also test a sham at 0.52 and a 1.00 pulse confined strictly outside the original 7 × 7. Record the fraction of the inner 25 that ever exceed x=0.5 from pulse onset through recovery, the centre separately, mean peak x and final high counts. Average the nine uniform pulse fractions equally within each arm and seed. Report the full curve. No optimisation.

Predict less recruitment with a rim than with scatter or blank after the wait, strongest near the edge. Flag an advantage of at least 0.10 in the average against both. Expect a small local effect of opening the gap. A gap penalty of at least 0.10 or evidence of an outside-only invasion would challenge this local explanation. Expect no advantage under immediate matched challenge apart from thermal changes during the pulse.

Repeat with half steps. As a destructive control, replace heat everywhere by its spatial mean at the delayed challenge and disable diffusion from then on. The inside should behave identically if the relevant difference resides in heat and the local states match. Also freeze each pre-pulse heat map in place during the entire challenge. If this largely reproduces the effect, a static inhibition field suffices. Inspect a whole-sheet movie at 0.84 and the largest intact versus scatter difference if distinct. No claim of usefulness or of a special role for closure from a rim versus distant scatter alone.
