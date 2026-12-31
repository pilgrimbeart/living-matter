# W · Can selfish random adjustment help a whole sheet?

Register before running. Every site asks only whether it switched on at least 15 of its last 16 steps. If yes, do nothing. Otherwise perturb **one** local parameter one notch up or down with equal probability, reflecting at the ends. No evaluation of the previous change, gradient, reward, copying or choice between parameters. Evaluate after each nonoverlapping block of 16 steps. All cells use the same rule and start on the same setting. This implementation uses simultaneous updates. The shared block boundary is a timing limitation.

## Apparatus

Retain the binary gate from [G](GATE-PLAN.md) without the D bias unless testing feedback. Four nearest neighbours, periodic 32 × 32, initial stored energy 0.5 ± 0.000001, uniform independent PCG64 draws, seeds 1–12. Each step admit the offered packet if it fits, then exchange, then switch, spend one, dissipate 3% of the remainder or 70% above 2.1, spill above 4. Verify the energy ledger every step. No assigned roles, spatially varied supplies, externally placed failures or free energy. The search cost itself is unpriced.

Each run starts fresh and continues across four 512-step phases. Every site sees the same sequence. Steady 1.35, harder 1.55, broadband mean power 1.35 (squared zero-mean random-phase signal, bins 1–204 of 512, PCG64 seed 1000 + trial seed), then return to 1.35. No reset. The target is deliberately fixed even if impossible. Record whether fruitless searching hurts performance.

| Order | Only parameter allowed to change | Prediction |
|---|---|---|
| 1 | Coupling resistance, represented by conductance d = 0.02, 0.06, 0.10, 0.14, 0.18, 0.195, 0.21, 0.225, 0.24. Edge coefficient is the harmonic mean of endpoints. | Could isolate poorly performing patches once differences exist. Cannot amplify exact equality of stored charge. |
| 2 | Admission threshold 1.70 to 2.50 by 0.10 | Breaks synchrony. Likely strongest benefit, but static diversity may do just as well. |
| 3 | Minimum energy to switch 1.00 to 1.40 by 0.05 | Waiting might stagger neighbours. Cannot lower energy cost. |
| 4 | Refractory duration 0 to 4 whole steps after firing | Temporary pauses might help others. Persistent pauses are expensive. |
| 5 | Positive feedback gain 0 to 0.40 by 0.05. Add gain to the admission limit if the previous step admitted a packet, subtract otherwise. No adjustment at the very first step. | May produce persistent importers and exporters or trap a cell. |
| 6 | Export tendency b = −1 to +1 by 0.25. For the fuller site i and emptier j use d = 0.18 + 0.03(b_i − b_j). | Bias may separate roles. Needs a charge difference. |
| 7 | Directional sensitivity b on the same grid. Horizontal d = 0.18 + 0.03(b_i + b_j), vertical d = 0.18 − 0.03(b_i + b_j). | Could form channels, unlikely to help under common forcing. |

Default settings are d=0.18, admission 2.1, switching at 1, no refractory delay or feedback, zero bias. Edge flow is always symmetric and conservative in the ledger. Net flow goes downhill. A changed delay applies to future firings only.

## Matched comparisons and decisions

Run each family in order. Seed pairs share starting stores and inputs. Controls are separate simulations. Use full-sheet mean switches per site per step, all steps and sites, no best-region selection. Rank equally over the four phases. Also record first and last 128 steps per phase, fraction happy per block, adjustment rate, fairness, final distribution of settings, and physical losses. Include earlier fixed D Memory as a reference outside this test.

1. Compare with every spatially uniform fixed setting and one static heterogeneous sheet drawn independently and uniformly from the same grid. Use the best single fixed setting by mean across all phases and seeds, and show the per-phase best too.
2. Compare with blind random walking. At each block take exactly the signed proposals attempted by the adaptive run, including zeros, and randomly permute them across the control sheet before applying its own bounds. This matches search volume and directions but removes the link to personal failure. Also run the same adaptive rule in isolation.
3. Require at least 5 percentage points above **each** of the best uniform setting, static diversity, matched blind walk and isolation on the overall mean, and a positive paired gap in at least 10 of 12 seeds against each. Record every failure. A rise over the default alone is insufficient. Report phase reversals and winners separately.
4. For qualifying families, the highest adaptive mean and the largest advantage over blind walking, freeze the end-of-run settings. Compare the intact map, a translation, a permutation of settings alone, and a permutation of complete cell states in separate copies over another 512 steady steps at 1.35. Include continued adaptation and a fresh-start replay of the intact and permuted setting maps. Predict that heterogeneous settings matter more than arrangement. Require a 5-point mean advantage over shuffled settings on both continuations and fresh starts with 10 positive paired seeds to credit spatial organisation. Repeat selected families and their fixed and random controls at 64 × 64 with seeds 101–112. Reapply the same tests. If no family qualifies, close this grid and report what actually helped.

Show seed 1 whole sheets for resistance and the strongest rules, including failures. Compare with the blind walk. A good controller is not evidence of learning, survival or collective optimisation without the corresponding controls.
