# C · What does a local voltage gradient do to a conducting disc?

The user specifies a central source and a grounded circular edge. This replaces the previous uniform supply. Geometry is an experimental condition. No cell knows its radius, direction, location, total power, or how anyone else is doing. No preassigned wires or holes.

## Circuit and perception

Use dimensionless units. Centre contact radius 2 at voltage V, grounded exterior at radius 18, free sites strictly between on a unit square lattice. Each free site owns a half-resistance 1/(2g) on each incident edge. The halves are in series. Ideal terminals add zero resistance. Solve Kirchhoff's current law to equilibrium before each round of conductance changes. No stored charge. Verify current balance and that source power equals total dissipation every round.

Each cell senses only its own voltage differences. For each half-link double the absolute drop to estimate the local field in that direction. Define strain S as the square root of the sum of those squared estimates divided by 2 for four neighbours, 3 for six. This returns the gradient magnitude for a linear field. Local dissipation is g S² on the square grid. For the triangular check scale each half conductance by 1/√3 so local power per unit area is again g S².

All sites start at g=1. A conductance change moves one notch on [1/8, 1/4, 1/2, 1, 2, 4, 8], clipped at the endpoints. Wires and insulators are relative, not ideal. A random quarter of sites in expectation get an opportunity each round, using independent Bernoulli draws. Changes use the previous solution simultaneously. No learning rate or adaptation cost is charged. The only spatial randomness is timing and random choices.

## Sequence and predictions

Drive for 64 rounds each at V=16, 24, 10 and 16 again, keeping all states. Measure before each update and freeze the last observed map of each phase for diagnostics. Start each rule afresh, seeds 1–8, PCG64, matched schedules across rules. Inside [0.65, 1.35] a site holds unless stated. Plus increases conductance. Minus decreases it.

| Rule | Below band | Above band | Prediction before simulation |
|---|---|---|---|
| Fixed | Hold | Hold | Centre overstressed, periphery underused |
| Balance | Minus | Plus | Spread the drop by making the centre conductive. Expect rings and more in band |
| Reinforce | Plus | Minus | Thin high-drop barriers and shielding, likely poor total utilisation |
| Fuse | Hold | Minus | Choke near source. Low power and little work |
| Bypass | Hold | Plus | Extend low-strain paths from centre. Risk drawing much more power |
| Insulate | Minus | Minus | Isolate the interior or periphery. Lower current may hide poor participation |
| Random search | Random ± | Random ± | Local selection may stabilise irregular routes but drift under overload |
| Seek centre | Minus below 1 | Plus above 1 | Even inside band, converge towards S=1. Risk persistent oscillation |

## Tests against misleading appearances

- Report whole-sheet fraction in band (happiness), above and below, source power, fraction of power dissipated in band, distribution of conductances, changes and spatial concentration. The primary functional proxy is the fraction in band also dissipating ≥0.20 per unit area. This modelling choice prevents silent insulation counting as useful. Show raw band occupancy too. Dissipation is only a proxy for possible work. Neither power efficiency nor survival follows from this definition.
- Compare equal-weight means of all four phases and separately the last 16 rounds of each phase. Include every uniform fixed g for the functional comparison. A gain of ≥10 percentage points over the best fixed sheet on the full run in ≥7/8 seeds warrants inspection. Do not select only survivors or a convenient voltage.
- At each phase endpoint keep the external voltage and shuffle g globally and within radial bins one pitch wide, four draws each. Solve the new circuit without adaptation. Also rescale voltage on every frozen map and the uniform g=1 control to the source power of the original uniform g=1 disc for that phase. Global shuffle tests placement. Within-ring shuffle preserves the radial trend. Do not mistake a radial gradient alone for spontaneous breaking of rotational symmetry.
- Require a mean ≥5-point benefit versus within-ring shuffling in ≥7/8 paired seeds over phase endpoints at both equal voltage and equal power for evidence of useful finer organisation. Check the same comparison on a triangular lattice with fresh seeds 101–108. Report failure if only radial grading helps. Run all rules on both grids. Treat any angular structure as provisional because the lattice breaks continuous symmetry.
- Render whole-sheet movies of conductance and experienced field, including controls and failures. Check the strongest rule against the budget, the competing rules and changes in drive. Keep thresholds fixed and register any follow-up separately.
