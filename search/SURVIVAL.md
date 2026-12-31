# Round 3 · When does it pay to be organised?

**Status — planned. No results yet.** The first run is S0. No previous case qualifies. In particular, we supplied the square in case 238 and never showed that suppressing activation helped any cell persist.

## The claim we are trying to earn

Under the same resource supply, initially interchangeable cells spontaneously arrange their activity so that more of the original population can keep operating. Destroying that arrangement removes a substantial part of the advantage.

Before opening a movie, answer all three questions with recorded numbers.

| Question | Required evidence | What fails |
|---|---|---|
| Who benefits? | A larger fraction of all original cells can still pay their running cost. Track which cells gain and which lose. | More flashes, less activity, a larger surviving fraction of a hand-picked region |
| Who organised it? | Local interactions create spatial relationships before the first death under spatially uniform supply. | A drawn shape, a prescribed role, a favourable patch of input, clustering left by deaths |
| Does that organisation matter? | Survival beats isolation and simple sharing. Scrambling the arrangement hurts survival more than moving the whole sheet intact. | Passive pooling alone, imposed synchrony, a striking but dispensable pattern |

A result can be surprising and fail all three. Report it separately. The stretch result is repeatable survival where **every** isolated counterpart fails. Survival over a finite experiment cannot establish indefinite persistence.

## One minimal world

This is a proposed model of energy-limited devices. It adds a running cost because case 238 could remain inactive forever without consequence. It makes no claim about a physical implementation. A cell cannot collect another unit of fuel once it has failed. No reward, recognition of kin, intentional transfer, target shape, prescribed division of labour or learning rule.

- Use a 32 × 32 periodic square lattice with four neighbours. The apparatus supplies each location equally. Each live site has unconverted fuel F, usable reserve E and a slow converter state a. Start F=0.5, E=4, a uniform on [0.45,0.55] independently. Reserve capacity 6. Cells have identical parameters. No births.
- One discrete update is the model's unit of time. Add supply p to F at live sites. At dead sites discard that input. Diffuse F, convert some locally, diffuse E, spill reserve above 6, pay 0.08 from E, then discard 10% of remaining F. If a site cannot pay the full cost it fails permanently, dissipating its remaining stores. It cannot exchange, harvest or restart. Exactly 0.08 pays successfully. No survivors inherit failed sites' future inputs.
- For either diffusion, simultaneously add d times the sum of neighbour-minus-local differences over live links, once per site. This conserves the sum and keeps stores nonnegative. Use d=0 for absent links. Conversion transfers c=min(F, 0.22 × a × g(F)) from F to E one for one, with F measured after fuel exchange. After conversion update a towards its target by 0.1 times (target − a), using that same pre-conversion F. No other sources.
- **Two conversion laws.** Saturating g=F/(0.4+F). Intermediate optimum g=4 × 0.4 × F/(0.4+F)². **Three internal laws.** Fixed target 0.5, reinforcing target clip(0.5+6(c−0.08),0.05,0.95), or opposing target clip(0.5−6(c−0.08),0.05,0.95). Only the latter two carry feedback. All use the same cost.
- **Four link choices** (fuel d, reserve d) are isolated (0,0), fuel (0.18,0), reserve (0,0.18), both (0.18,0.18). **Five constant supplies** p=0.08, 0.10, 0.12, 0.14, 0.16. No ramps, lesions or extra stimulus during discovery. Run to step 1,000 including the initial transient. Supply is counted per original site, even after failure.

### Score before looking

Primary score V is the live count at 1,000 divided by the original count. Also report live fraction every step, total paid operating steps per original cell, final reserves, last 200 steps of storage drift, fluxes, spill, losses and paired gains and losses by original identity. If the population lasts longer only by consuming initial storage, label it a delay. A quiet live cell must still pay.

Use NumPy PCG64, row-major draws. Screen seeds 1–12. Within each paired trial reuse the identical initial arrays. Use the same seed across laws and link choices. Reserve seeds 101–130 for confirmation only. Report every row and all failures. Thresholds below are practical choices fixed in advance, not significance levels.

## Sequence and stop rules

### S0 · Can the assay be trusted?

Predict that a fully charged isolated site with F=0, p=0 and E=4 can pay 50 times and fails on attempt 51. Use a round-off allowance of 1e-12 at payment. A constant, exactly homogeneous start under constant input must follow the isolated trajectory for every link choice. Check this for all laws and supplies. Test conservation on irregular live masks and zero exchange across a dead link. Check initial stores plus cumulative offered input against stores plus payments, spill, fuel loss, failed stores and unused input at dead sites. Require absolute residual below 1e-8 per original site, per checkpoint, and no negative stores beyond round-off. Stop on failure, fix and rerun. Never promote a numerical discrepancy.

### S1 · How much can ordinary sharing explain?

Run the 40 fixed-target cases (2 conversion laws × 4 links × 5 supplies) in the order listed above, 12 seeds each. These include the passive controls for S2. Predict mostly uniform survival or collapse. Smoothing may help transiently. Run an additional null with a=0.5 exactly to check symmetry. Keep every baseline even if nothing survives. If every fixed-target case has the same V across all supplies, flag an uninformative baseline and review the budget before extending the search. No tuning to get a pass.

### S2 · Do feedback and local exchange help?

Run the remaining 80 cases in the same nested order, conversion then feedback then links then supply. Expect opposing feedback to equalise activity. Reinforcement may concentrate fuel conversion in a minority and starve other sites. Exchange of reserves could offset those losses. The intermediate optimum may permit differentiation. The working null is that none outperforms conventional sharing reliably.

For each linked case take paired differences against (i) its own isolated law and (ii) fixed-target cells with the same conversion, links and supply. Require **at least 15 percentage points mean gain against each**, with both differences positive in at least 10 of 12 seeds. Record the best fixed-target link choice too. A win over a weak control is provisional. No passing case means finish the negative report and stop this model family. Never narrow the population, change the cost or substitute an image score.

### S3 · Did organisation appear before selection by death?

Record steps 10, 20, 30 and 40 in S1 and S2. Even a cell with no income has 50 payments initially. For each of F, E and a compute the mean product of centred neighbouring values over undirected edges divided by the population variance. Skip fields with spatial SD below 0.01. Positive values indicate clustering and negative values indicate alternating neighbours. Take the largest absolute statistic over fields and times. Compare with 199 joint permutations of intact cell histories, using the same index permutation across all fields and times for each draw. Recompute the maximum on each draw. Use PCG64 seeded by 10000 + trial seed.

Require maximum ≥0.20 and greater than at least 198 of 199 shuffled maxima in at least 10 of 12 seeds. Check the same statistic in isolation. If isolation also meets the rule, reject attribution to links. Report sign, field, time and the passive baseline. This test misses some forms of temporal organisation. A missed pattern needs a fresh prospective test. It cannot rescue this round.

### S4 · Does the arrangement earn its keep?

For every configuration passing S2 and S3 clone the complete live state at step 40. Compare untouched continuation, translation by (7,11) with wraparound and 20 independent permutations of whole (F,E,a) tuples, PCG64 seed 20000 + trial seed. Keep subsequent inputs, costs and links identical. No intervention changes the distribution of local states or total stores. Translation must reproduce the translated trajectory within numerical tolerance. A failed sham invalidates the run. Require the S3 statistic at step 40 itself to reach 0.20 in magnitude in at least 10 of 12 seeds before attributing a loss to that pattern.

Predict that simple pooling recovers after disruption. Require a mean V loss of **at least 10 percentage points** versus the mean shuffled continuation and positive loss in 10 of 12 seeds. Inspect whether organisation was present at step 40 and whether it re-formed after scrambling. A quick recovery is inconclusive about necessity. Park it for a separately planned repair study. Also sever all links at 40 and report the loss separately. Severing alone cannot distinguish organisation from sharing.

### S5 · Is it robust and unexpected?

Retest every remaining configuration on all 30 fresh seeds, first at 32 × 32 then 64 × 64. Use both the qualifying supply and one neighbouring grid level (next lower, or next higher at the bottom). Reapply S2–S4 at each size and supply, requiring 25 of 30 in place of 10 of 12. Additionally beat the highest mean V of any fixed-target link choice at that supply and conversion by 15 points. Extend continuations to 5,000. Require the same survival margins at 5,000 and report whether reserves are still draining. Report partial replications as conditional effects. No claim beyond the time tested.

For a surviving case, state the simplest explanation, identify the flow that sustains the beneficiaries and predict a mechanism-specific intervention before implementing it. A predictable effect can qualify as beneficial organisation. Only call it unexpected if it also contradicts a recorded prediction and survives the relevant control. Repair, reproduction and learning need separate evidence.

### S6 · Can an established advantage withstand a noisy supply?

Only for S5 successes, replace constant power with the squared common zero-mean broadband waveform from [round 1](PROTOCOL.md), resampled for the discrete model. Use random phases in Fourier bins from 0.005 to 0.40 cycles per step over 5,000 steps. Compare a narrow band of 0.005–0.020 and DC. Scale each complete power trace to the tested mean p. Use PCG64 seeded by 30000 + trial seed and the same trace at every site and across all matched controls. This models absorbed power. No input carries spatial information. Predict that long troughs will hurt survival most. Repeat the S5 comparisons at the original qualifying supply on the 32 × 32 sheet, with the same 30 confirmation seeds and translated and scrambled controls. Score at 5,000. Report survival under each waveform and whether the same margins hold. A failure limits the claim to the environments that passed.

## What to publish

One ledger row per configuration, seed and intervention, plus paired summaries. Show a whole-sheet GIF with live status, fuel, reserve and converter state alongside isolation, passive sharing and the sham or scramble. Choose the first qualifying case in registered order and seed 1, or the first closest miss by the smaller S2 margin if none qualifies. Show a failure too. Publish the exact commands, code revision, controls, denominators, invalid runs and a verdict for each gate. No experimental outputs exist at registration.

At the end, write one sentence completing “These cells persisted longer because …” or state which test failed. Stop before adding another mechanism. A new search requires its own recorded hypothesis and an explanation of what the failed test taught us.
