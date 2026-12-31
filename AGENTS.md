# Working on Living Matter

Read [the brief](README.md) first. If studies exist, follow the README to the latest result and open questions. Otherwise start with the single cell below.

## What we're trying to discover

Can a group of cells acquire a shared interest in keeping one another going? Ultimately we'd like to see it get better at doing so through experience. Leave the boundaries of any "organism" for the experiment to reveal.

Three earlier results explain why we're starting here.

- [Neuron2025](https://github.com/pilgrimbeart/neuron2025) showed how much logic can be built from ignition and exhaustion. We already know that an earlier wave can block a later one.
- [nca-learn](https://github.com/pilgrimbeart/nca-learn) grew a brain that could learn which colour was poisonous. We supplied the body, the meaning of taste and much of the developmental programme.
- [Learning Matter](https://github.com/pilgrimbeart/learning-matter) stored experience in a sheet. A trained wave reached two outputs first, yet all four eventually fired. The observer could read the preference. What could the material itself do with it?

Here the world supplies energy and disturbance. Each cell changes the world its neighbours experience simply by drawing current. Look for cases where that influence comes back to help sustain the group.

## Keep the physics honest

- Use identical local laws. Only the apparatus knows position, global time or the score. A numerical integration step is fine. Cells cannot use it as a clock.
- Give every state variable a plausible physical home. Use SI units. Identify idealisations and account for their consequences. The same network carries energy and signals.
- Start without adaptation, rewards, assigned roles or programmed boundaries between active and inactive regions. Try changing what the world does to the material before adding machinery to a cell.
- Show separately what we supplied, what arose spontaneously and what depended on prior experience.

## First study — can a group do something a lone cell can't?

**1. Check one cell.** Use Python 3. Put a capacitor C in parallel with a hysteretic switch to ground. Give the switch finite conductances G_off and G_on. It closes at V_high and opens at V_low. Feed the node from a DC voltage V_s through resistance R_s.

In either switch state the voltage tends towards V_s / (1 + R_s G). Repeated firing requires the off-state limit above V_high and the on-state limit below V_low. Pick values that leave a clear interval. Check silence, repeated firing and sustained conduction. A cell drawing steady current can look silent on a spike display.

**2. Connect the sheet.** Start with a disc about 100 cells across on a square grid. Connect nearest neighbours through equal resistors R. Hold a small central contact at a chosen DC voltage and the rim at zero. Each interior node has the same capacitor and switch to a common return. The links now supply the cell. No private voltage sources.

    C dV_i/dt = sum over neighbours j of (V_j - V_i)/R - G_i V_i

Start discharged with switches open. Compare exact symmetry with small, seeded component tolerances. Try several fixed source voltages. Does a firing band appear? The inner cells might draw so much current that the outer ones never get going. Either result is useful.

Check that energy from the source matches changes in capacitor energy plus losses in links and switches, counting each link once. Verify that a smaller time step reduces numerical error and preserves the qualitative result.

**3. Look around the ring.** A circular firing band alone could follow from the imposed gradient and the single-cell response. Look for differences between groups at the same radius. If a quiet patch appears to support a busy neighbour, briefly load the quiet patch and watch the neighbour. Then perturb the neighbour and look for the return influence. Compare with an undisturbed copy. One-way competition alone doesn't establish cooperation.

## How to explore

- Before a run, write a prediction, the simplest competing explanation and one observation that would distinguish them. Keep discovery runs cheap.
- Show a short looping GIF from the simulation with each dynamics result. Align comparisons in time and scale. For the first sheet show voltage, firing events, stored energy and power flow. Label units, imposed geometry and time. Make the pictures readable without relying on colour alone.
- Before a follow-up, ask **what could this tell us about the group's ability to sustain itself?** If the answer is just a more precise speed, period or threshold, park it unless it changes a decision or checks the physics.
- When something surprising happens, try to make it disappear. Check fresh seeds and numerical sensitivity before claiming a discovery. Distinguish a transient, a persistent pattern, recovery after disturbance and improvement through experience.
- If a line of enquiry produces only familiar effects after a handful of trials, summarise what ruled it out and reconsider the premise. Don't keep adding parameters to rescue it.

## Where to go next

Let the first result guide the choice. A noisy central supply tests whether a group can exploit the same fluctuations that disrupt it. Inductive links test what changes when energy can propagate and return. If there's a behaviour worth preserving, consider one slow physical adjustment in a cell or a link. [Ashby](https://ashby.info/Ashby%20-%20Design%20for%20a%20Brain%20-%20The%20Origin%20of%20Adaptive%20Behavior.pdf#page=106) suggests when to change. [Adaptive springs](https://arxiv.org/abs/2304.08711) suggest where memory might live.

## Leave a trail

Give each study a short Markdown page with the question, GIF, result, controls, limitations and exact reproduction command, including parameters and seeds. Link it from the README in the same change, even for an informative failure. Keep the current conclusion and most useful next question visible there. Park other ideas in QUESTIONS.md as they arise.
