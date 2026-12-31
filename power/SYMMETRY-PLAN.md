# D · Can microscopic differences grow into useful timing diversity?

Registered before simulation. Keep the [binary admission model](GATE-PLAN.md). Every site gets the same packet at each step. No masks, preset phases, ongoing independent noise or assigned roles. Change only the local admission test. All rules must either accept the entire offer or refuse it. The continuous limiter's 100% at steady surplus remains an engineering reference outside this comparison.

## Trials

32 × 32 torus, PCG64 seeds 1–12, independent uniform initial stores 0.5 ± 0.000001. All other states zero. Each fresh trial runs 720 steps of one [U challenge](UNIFORM-PLAN.md) (steady, alternating, broadband) followed by 960 steps of constant 1.35. Include the steady case to distinguish spontaneous onset from a response to changing power. The score window is the last 480 steps split into two halves. Also report the full challenge and first 480 steps after it. Phase names are observer labels. Cells get only current input and local state.

Standard exchange after admission transfers 0.18 of each nearest-neighbour difference. Keep the existing operating window 1–2.1, leak, overload loss and capacity. Admission threshold is 2.1 + b applied to stored energy e plus the packet. Let m be mean stored energy among four neighbours. The cost of sensing and changing the threshold is unmodelled.

| Rule | Local decision | Prediction |
|---|---|---|
| Original | b=0 | Identical decisions once diffusion removes small differences |
| Contrast | b=clip(2(m−e), ±0.15) | Same outcome unless a common packet lands near threshold |
| Memory | b=clip(1.6 b_previous + m−e, ±0.15) | Positive feedback can amplify microscopic differences. Persistent bias may hurt |
| Competition | b=clip(1.3 b_previous − 0.5 mean(neighbour b_previous) + m−e, ±0.15) | Local inhibition favours opposing decisions. Risk of an inefficient checkerboard |
| Cautious | b=−0.35 if strictly higher than each neighbour by more than 1e-12, otherwise 0 | A local maximum may defer a packet and let sharing catch up |
| Risk | b=+0.35 if strictly lower than each neighbour by more than 1e-12, otherwise 0 | May escape the interval where sites are too full to accept and too empty to switch. Risk of overload |

Test in listed order for each challenge. Each linked rule gets the same exactly flat start control. With neighbour observations removed (m=e, no strict extrema, zero b) and exchange removed all rules reduce to the isolated original. Also test isolated with the original tiny spread. Do not select phases or seeds retrospectively.

## Tests

- Measure whole-sheet switches per site per step, participation, Jain fairness, mean instantaneous spatial SD of energy and fraction of adjacent pairs making **different admission decisions** (count right and down bonds once). For each half of the score window require mean output ≥0.95 and disagreement ≥0.10. Require ≥0.15 output gain across the score window versus each of isolation, the original linked gate and the same rule from an exactly flat start. All conditions must hold together in at least 10 of 12 seeds for a candidate. The disagreement test concerns intake timing, not persistent roles.
- Verify energy balance every step. An exactly flat start must remain flat. Record every failure. In separate copies after step 1,200 turn off the extra gate rule (keep ordinary exchange), remove exchange while retaining sensing, or equalise reserves to the current mean and reset b to its mean. Check whether diversity, once generated, persists, whether it helps without energy exchange, and whether an identical population can match it. Include a rigid translation sham. Test all candidates and the best non-original rule per challenge by mean final rate, breaking ties in table order.
- Repeat the selected comparisons on 64 × 64 with fresh seeds 101–112, initial spread ±1e-9 and the same thresholds. Require the same 10/12 pass for replication. Test continued operation over 4,800 further steps from the replicated live state. Disclose all dependence on initial precision, symmetry conventions and simultaneous updates. A uniform high score without different decisions is regulation only. Do not claim learning, survival or optimality beyond this switching ceiling.
- Show whole sheets from seed 1 for the steady winner, original linked comparator and flat control. View the challenge dependence of the steady winner. Report a negative result if none passes. Stop before changing any thresholds.
