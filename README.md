# Living Matter

**What can a collection of simple local elements do to keep itself going that we would not have predicted from its parts?**

We want to discover mechanisms by which a group maintains itself, recovers from damage and eventually improves through experience. We leave the identity and boundaries of that group open. Give the elements no job, map, clock or reward. Let their behaviour tell us where to look.

## Current study · can an idle sheet help changing local loads?

**No substantial additional help from neighbours.** In the square disc, 78.3% of loaded cell-rounds were in the acceptable voltage band with directed adjustment. Allowing only the loaded cells to change their conductance achieved 77.2%. Random wriggling added just 0.1 percentage points over its loaded-only control. Neither rule passed the collective test on either lattice.

The directed sheet stopped adjusting between calls but kept drawing nearly as much power. Close this line. A future study needs a reason why improving the outcome requires other cells to act.

[Results and controls](demand/README.md) · [Predictions](demand/PLAN.md) · [Random adjustment](demand/random.gif) · [Directed adjustment](demand/service.gif) · [Settling between requests](demand/settling.gif)

## Earlier study · a conducting disc with a central supply and grounded rim

Cells double conductance when local strain is high, halve it when low, and leave it alone in between. Under the same changing power budget, 81.4% of the square sheet stayed in band with enough local power on average, compared with 55.3% for the best uniform setting. Reassigning changes among similar sites at the same distance reduced performance. A smoother externally computed profile could do better.

[Results and controls](disc/README.md) · [Plan](disc/PLAN.md) · [Equal-power movie](disc/balance.gif) · [Random search](disc/matched.gif) · [Fixed voltage](disc/disc.gif)

The load study above uses a fixed source with finite internal resistance.

## Previous study · rat on the wire

If a cell switches fewer than 15 times in 16 steps, it randomly nudges one parameter. Otherwise it leaves it alone. We tested seven parameters independently on whole sheets under common power challenges.

**Intake thresholds gave the highest output. Rest duration gave the largest improvement over blind changes.** Almost all the latter benefit survived giving each cell someone else's entire history of settings. Brief exploration followed by zero rest worked better than continuous searching.

[Results and controls](power/WIRE.md) · [Registered plan](power/WIRE-PLAN.md) · [Rest duration](power/wire_refractory.gif) · [Intake](power/wire_admission.gif) · [Resistance](power/wire_resistance.gif)

**Open question.** Can a local rule stop fruitless exploration without a centrally imposed stopping time?

## Previous study · can microscopic differences become useful?

**Under steady surplus, identical binary gates developed different intake patterns and sustained 99.99% of maximum switching.** The exactly uniform control reached 62.5%. Every site saw the same offer. Some accepted energy nearly every step and passed part of it to neighbours. The proportions changed with the lattice. Shuffling showed that a fixed arrangement was largely dispensable. Output during broadband noise was only 30.6%.

[Results and controls](power/SYMMETRY.md) · [Predictions](power/SYMMETRY-PLAN.md) · [Admission movie](power/symmetry.gif) · [Changing supplies](power/symmetry_drives.gif)

![Net exporters in gold and importers in turquoise](power/geometry.gif)

**Open question.** Does this benefit survive when the cells update at different times?

## Earlier study · identical cells under identical challenges

[Uniform challenges, admission tests and results](power/UNIFORM.md) · [On/off movie](power/gate.gif) · [Whole-sheet rule comparisons](power/uniform.gif)

Under steady overload an on/off input gate achieved 62.9% of the switching ceiling in isolation and 96.7% with neighbours. That gain disappeared with near-identical starts. A local limiter reached 100% alone. In the forced-input trial persistent specialisation reduced output.

The microscopic differences study above tests this starting-state dependence.

## Earlier power study · how much switching can a finite supply sustain?

[Power experiments and decision rules](power/PLAN.md) · [Working instructions](AGENTS.md)

**P0–P3 complete.** Inactive loads let a few overpowered neighbours operate but reduced overall switching by 3.7%. When every cell could dissipate surplus locally, linking the cells raised throughput by 8.7% over isolation under uneven supply. The gain fell short of the registered test for collective organisation.

[Results and whole-sheet movies](power/RESULTS.md) · [Shelter test](power/shelter.gif) · [Changing supply](power/supply.gif) · [Local response](power/stripe.gif)

The uniform study above tests whether particular cells repeatedly absorb the surplus.

## Queued study · when does it pay to be organised?

[Round 3 experiment sequence and decision rules](search/SURVIVAL.md) · [Working instructions](AGENTS.md)

**Planned, awaiting S0.** Give identical cells a running cost and a spatially uniform supply. Start with small independent differences. No enclosure, prescribed roles or designated beneficiaries.

1. Does interaction keep more of the original population operating than isolation and ordinary sharing?
2. Did the cells organise before any died?
3. Does scrambling their arrangement reduce survival while moving the whole sheet intact leaves it unchanged?

Require all three and replication on fresh populations. Record surprise separately. A beautiful pattern or selective response alone cannot pass. If a stage eliminates every candidate, publish the negative result and reassess the model.

## Earlier studies

The square in round 2 was supplied by the experimenter. We measured suppression and never established a benefit to the cells. The outline therefore fails the current test.

[Original 512 predictions](search/MATRIX.md) · [64 broadband predictions](search/noise.csv) · [Round 1 protocol](search/PROTOCOL.md)

## Round 2 · does the outline protect its interior?

At one pulse strength, **5 of 25** interior sites switched on inside an intact rim, compared with **25 of 25** for all 20 scattered controls. Copying just the heat into an unwritten sheet reproduced the five-site response. Stronger pulses erased the rim. Over the full sweep the advantage fell short of the registered threshold.

[Matched comparisons and movies](search/RIM.md) · [Plan](search/RIM-PLAN.md) · [Heat transfer tests](search/RIM-EXTRA.md)

## Round 1 · 576 of 576 complete

**A filled square can leave a hollow square.** In case 238, cells inhibit each other indirectly through a diffusing heat-like variable. After a short pulse, the interior switched off while the rim stayed active under uniform power. Break the coupling and the rim disappears. Erase a piece and it stays missing.

![Four full sheets after different filled pulses, including a step-sensitive bar](search/outline.gif)

Three cases crossed the surprise threshold. Two repeated. None showed a strong gain in maintaining activity through a local power cut. The noise-only electrical test produced zero switch closures across four runs.

[Results and challenges](search/RESULTS.md) · [Broadband power and voltage](search/NOISE.md) · [All 576 sheets in motion](search/ATLAS.md) · [Reproduce the experiments](search/REPRODUCE.md)

## Why this change?

[Electrical studies 1–7](ELECTRICAL.md) produced striking movies but ordinary loading and recovery explained much of what happened. They remain our baseline. [Neuron2025](https://github.com/pilgrimbeart/neuron2025) already explored ignition and exhaustion. [Learning Matter](https://github.com/pilgrimbeart/learning-matter) showed how an observer could read traces left in a medium. Here we want to know what the material itself can do with them.

[Open questions](QUESTIONS.md)
