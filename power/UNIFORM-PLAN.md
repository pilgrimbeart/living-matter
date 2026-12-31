# U · Same challenge everywhere

Question from P3. Will some sites consistently dissipate more while others switch more, and does that improve output? No masks, stripes, dead cells, predetermined roles, learned parameters or spatial prompts. No site sees its coordinates, population totals or the schedule. The simulator uses discrete simultaneous updates. The observer never steers a trial.

## Fixed before discovery

Keep the [P energy ledger](PLAN.md), 32 × 32 periodic sheet and common initial conditions per seed. Start each trial afresh. Initial energy is the sole spatial difference, independent uniform [0,1) from NumPy PCG64 seeds 1–12. Inject the same power at every site for 720 steps. Each challenge has mean supply 1.35.

1. Constant 1.35. Expect synchrony or local cycles. This is the cleanest test of specialisation.
2. Alternate 30 steps at 0.60 and 30 at 2.10. Expect forced rhythms and resets.
3. Broadband alone. Square a common real signal with random phases in Fourier bins 1–288 of 720 and no DC, PCG64 seed 1000 + trial seed. Scale to mean power 1.35. Expect the strongest bursts to erase differentiation.

For each challenge cross three local rules with four exchange laws in listed order. Keep the switching window [1,2.1], cost 1, capacity 4, ordinary leak 3% and four neighbours. On overload lose 50%, 70% (previous rule) or 90% of energy instead of ordinary leakage. No state except stored energy. Expect stronger discharge to clear overload more readily. Links exchange a fraction d of each pairwise energy difference simultaneously before switching. Test isolation, weak d=0.06, original d=0.18 and contrast-dependent d=0.18 × min(1, absolute difference). Expect weak exchange to preserve phase differences and strong exchange to reduce them. Nonlinear exchange may allow sharper differences. All transfers must conserve energy. Include isolated plain threshold without upper cutoff as an unrestricted reference outside the eligible rules.

## Decisions

Rank by whole-sheet switches per original cell per step, averaged equally over three challenges and 12 seeds. Score steps 241–720. The capacity ceiling here is one switch per site per step, also report energy use and fairness. Show every challenge separately. A win on a single challenge need not generalise.

Split scoring into two halves. Call roles persistent only when switching-rate SD across sites ≥0.08 in both halves, correlation between the two site-rate maps ≥0.7, and correlation of cumulative dissipation (including spill) with switching ≤−0.7. Report mean net imports of the bottom switching quartile versus the top, including ties. These are observer statistics. Do not equate shedding one's own surplus with absorbing a neighbour's. Require persistence in 10 of 12 seeds. Predict no useful specialisation.

Test the strongest persistent linked case per challenge (highest output, break ties by listed order), and the strongest linked case regardless of roles. Compare to the same rule isolated and the best eligible isolated rule for that challenge. From step 240 also compare the intact future with a rigid translation, a single permutation of stored energies, and fresh permutations every step (PCG64 seed 2000 + trial seed). These are diagnostic counterfactuals only. They preserve total energy. Repeated permutation removes stable neighbours and changes effective transport. It cannot alone prove a need for a particular arrangement.

Require a mean gain ≥0.05 switches per cell per step over both isolated references and over repeated permutations, with each difference positive in ≥10 seeds. Require persistence too for a division-of-labour candidate. Repeat any such candidate on 64 × 64 with seeds 101–112, initial energy 0.5 ± 0.001 and the same gates, rechecking all isolated references. Check the translation matches. Report transient and long-term effects of one permutation separately. No proof of causation by roles without a further specific intervention. If none pass, close this grid without changing the rules to rescue it.

Render the full population for seed 1 at the original 70%/0.18 setting and the selected comparisons. Keep imposed patterns out of discovery. This tests switching under constrained rules, not survival or learning.
