# What if broadband noise is the only supply?

[Registered tests](PROTOCOL.md) · [Predictions 513–576](noise.csv) · [All noise sheets](grid-9.gif) · [Results](RESULTS.md)

The [earlier noise experiment](../studies/04-noise.md) varied positive supply levels. Here we removed the DC offset. We tested the actual sign of the voltage in a simulated electrical sheet and the absorbed power separately in the wider search.

## Direct voltage on the plate

![Full population driven by four matched RMS voltages](electric.gif)

One second from discharge on 7,812 sites. Each panel counts closures over 10 ms. The top strip shows the applied waveform. All four signals are 3 V RMS. This matches power into a fixed reference resistor. The changing sheet draws different energies. These are the seed 17 results at 50 µs. A late site closes at least twice in the last 200 ms.

| Voltage | Total closures | Late sites | Energy drawn |
|---|---:|---:|---:|
| DC | 1,075,216 | 1,635 | 0.500 J |
| Zero-mean 5–4,000 Hz | 0 | 0 | 0.703 J |
| Zero-mean 5–20 Hz | 11,354 | 0 | 0.676 J |
| Absolute value of broadband | 1,826,298 | 4,698 | 0.546 J |

**The highest energy draw produced no switching.** Nearly all the broadband input dissipated in the feeds. The largest positive cell voltage was only 0.122 V against a closing threshold near 1 V. The feed and local storage smooth fast changes, as predicted. The narrow band occasionally crossed threshold. Two waveform seeds and two integration steps gave the same qualitative ordering. The spatial threshold map was held fixed. The DC rows repeat the same reference.

Rectification supplies a positive mean of 2.390 V. Holding that mean constant produced 952,262 closures on the connected sheet. Reversing the rectified samples gave 1,831,288. Isolated cells showed the opposite ranking between the fluctuating and constant supplies, 5,772,819 versus 6,866,802. Modulation interacts with electrical loading. The counts measure switching, with no demonstrated advantage for the population. The ideal rectifier has no modelled cost.

[Voltage and energy ledger](voltage.csv) · [Mean-matched, reversed and isolated controls](noise_controls.csv) · [Circuit](voltage.cpp)

## Power absorbed from noise

In cases 513–576 an ideal absorber squares the shared zero-mean voltage. We supplied no DC voltage. The resulting power has positive mean 0.52. Each uninterrupted interval and each cut interval had matched integrated available energy across broadband, narrowband and constant controls. These model frequencies have no calibration in hertz.

All 64 broadband cases scored zero on both registered axes. No interrupted site qualified as cycling under broadband. None beat both power controls by the specified margin. This rules out a large rescue by this shared waveform in these tests. It says little about independent noise at each site, other frequency bands or a steady spatial memory.

[Power comparison columns in the last 64 rows](results.csv) · [Signal generator](experiment.py)
