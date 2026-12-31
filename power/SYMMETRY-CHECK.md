# D follow-up · how narrow is the effect?

The strongest steady 32 × 32 result was Memory, with sustained output near 1. The exactly uniform twin did substantially worse. The changing-input phases themselves were weak. Do not treat subsequent steady performance as tracking.

Before additional simulations, predict useful steady regulation over a limited range. Compare Memory with the linked original, each from new 32 × 32 sheets with seeds 201–212 and ±1e-6 charge variation. Hold supply constant at each of 1.05, 1.15, 1.25, 1.35, 1.45, 1.55, 1.65. Same 1,680 steps, same final 480 measurements. Report every level. Count levels with output ≥95% and ≥15 points above original on average. No retuning.

On the same new seeds, test a sequence of 480 steps each at 1.35, 0.60, 1.35, 1.55, 1.35. Keep the state throughout. Predict the low interval can be survived and near-full activity returns by the last 240 steps of each 1.35 block. Record rates over entire blocks and both halves. At constant 1.35 separately reset only bias to zero or only energy to the spatial mean at 1,200. Predict either remaining field can restore diversity. Compare an independent NumPy implementation for short trajectories and separately measure the long-term rate to catch floating point sensitivity. These are exploratory checks for a selected rule.
