# 7 · Can the sheet make its own moving shadow?

A resistive plate lets the cells collectively depress their supply voltage. We saw a local response to a pulse and changes in firing times across the sheet. We found no travelling depression that kept recruiting new cells after the pulse ended.

![Upper supply voltage and lower cell activity on three sheets](resistive.gif)

The upper row shows plate voltage at the last integration step of each frame. Brightness falls with the square root of the voltage drop from 6.2 V, on the same scale up to 3 V of drop in all panels. The lower row counts closures over 5 ms. The white circle marks a temporary load, the only intervention. Watch for the difference between startup and the pulse at 200 ms.

## What changed?

The [previous plate](06-plate.md) held all upper nodes at 6.2 V. Here only the upper rim is held at 6.2 V. Each upper node connects to its four nearest neighbours via equal resistors and to the cell below through its existing 100 kΩ feed. The lower rim remains grounded. Both layers have an insulated centre hole. Only the lower layer stores energy. The upper resistor network settles instantaneously in this idealisation.

At each step we solve the upper current balance. For upper voltages U and cell voltages V, each interior node obeys

    sum_j (U_j - U_i) / Rp = (U_i - V_i) / 100 kΩ

We then advance the original cell equations with the local feed voltage. Cells begin discharged and open. At 200 ms we add a 20 kΩ shunt across each of the 81 lower cells within five pitches of (22, 0). At 220 ms we remove it. Unlike an imposed shadow, these resistors draw extra current and leave every feed connected.

## Subtract an undisturbed twin

![10 ohm sheet, changes relative to the same experiment without a pulse](pulse.gif)

Left shows how much the upper voltage changed relative to the unperturbed copy. Right shows which cells closed more or fewer times in that 5 ms window. A difference in spike timing can colour two successive frames without adding a single spike overall. The movie starts at 160 ms, 40 ms before the pulse.

At 10 Ω the central plate drop before the pulse was about 310 mV. The largest **extra** drop sampled at the ends of the pulse frames was just 31.6 µV. That changes the feed current at a fixed lower voltage by 0.32 nA. By comparison a switch closing near 1 V changes its own current by about 50 µA. The capacitor and lower links can supply most of the immediate change. This explains why a large steady voltage gradient can coexist with very weak dynamic feedback through the upper layer.

## Is the dynamic feedback doing useful work?

In the 10 Ω trial we also clamped the upper voltages in both copies to their map at 200 ms. That preserves the spatial gradient while removing further upper-layer feedback. The original lower links remain intact.

| Extra closures relative to each run's twin | Live plate | Clamped map |
|---|---:|---:|
| Inside the patch during the 20 ms pulse | 28 | 27 |
| Next five pitches during the pulse | 101 | 101 |
| Inside the patch in the first 10 ms after release | 68 | 69 |

There is a real effect outside the patch. Almost all of this immediate response can be reproduced without allowing the upper voltages to change. In the last 200 ms, the live perturbed sheet produced 29,672 closures against 29,636 in its twin. Only one extra site repeated in both final 100 ms windows. Oscillators drifted apart in timing, including far from the patch. This observation alone does not establish a moving wave or useful memory.

## Why we stopped here

![100 ohm control](pulse100.gif)

At 100 Ω the same pulse suppressed firing in the patch. During the pulse it recorded 379 fewer closures than its twin. At 10 Ω a second seed and a half step retained a short response, with a peak extra drop of 24 and 32 µV respectively. Even the one extra late site in the main run was marginal. It closed four times against two in the control. Our arbitrary counting threshold makes that look more important than it is.

The plate redistributes power. Familiar loading, timing shifts and recovery explain the observations we tested. We did not find evidence of self-propelled recruitment. That negative result closes this line of investigation.

[Predictions 26–27](predictions.md) · [Measurements](resistive.csv)

Run the following in order from the repository root with Python 3, NumPy, SciPy, Pillow and DejaVu Sans. Intermediate arrays go to /tmp. All movies use seed 17 at 50 µs. Tests check the full energy balance including link losses and Euler correction. At 10 Ω the main pulse run drew 1.241 J with a relative residual of 0.00083%, falling to 0.00041% at 25 µs. The clamped comparison accounts for the ideal voltage sources replacing the upper sheet after clamping.

```sh
python3 resistive.py
python3 controls.py
python3 resistive_movie.py
```
