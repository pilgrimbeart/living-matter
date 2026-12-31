# 5 · Where does the activity move?

**The firing band moves, and sometimes it disappears.** On the left are all 7,812 cells and the central source. The right enlarges the boxed area. Yellow dots mark two or more closures in the last 20 ms. Pink means one closure. Otherwise teal means on at the end of the frame and blue means off, with brighter blue showing higher voltage. The lower plot counts yellow cells.

## Sweep from 1.5 to 9 V and back

![Sweep with whole sheet, central detail and population history](sweep.gif)

The active cells track the edge of the conducting region. Across this sweep 330 different sites fired repeatedly, at radii 4.1 to 11.1 cell spacings. At most 17 did so in any frame. No one site sustained the activity throughout. Of 130 frames, 128 contained repeat firing. At 880–900 ms no switch closed anywhere. At 1760–1780 ms just one closed once.

## Step up, step down, cut power, restore it

![Steps and outage](steps.gif)

Watch the pink ring at 320 ms. In the first 20 ms after the 3 to 9 V jump, 172 cells closed once and just three fired repeatedly. In the next frame those counts became four and 24. A simple flash display would make the first frame look far more active.

## Random jumps

![Uniform independent supplies every 80 ms](jumps.gif)

With new voltages every 80 ms, 247 sites took turns firing repeatedly. At the busiest moment 45 qualified. Two of 120 frames had no repeaters. A new supply sequence gave eight such gaps. A frame can contain two closures in a transient burst, so this score cannot establish continuous oscillation or cooperation.

## Pause at 6.45 V from both directions

![Slower sweep and two holds](hold.gif)

On the slower sweep, the sheet goes silent on the first pause. On the second, a few sites keep firing briefly. To check whether that difference persists, we independently approached 6.45 V from 5.7 and 7.2 V over 500 ms and waited three seconds.

From below we counted zero closures during the hold. From above we counted 92, the last by 520 ms. Both approaches ended with **the same 293 switches conducting** and voltages within 20 nanovolts of each other. A separate DC solution with those switch positions put every cell on the stable side of its next threshold. The nearest was just 0.114 mV away. This is a transient dependence on history. The sheet can draw steady power with no firing anywhere.

## Controls and limits

The movies use seed 17 and a 100 µs step. Halving the step preserved the two sweep gaps in repeat firing, 330 participating sites and the final 6.45 V switch map. The number of closures from above changed from 92 to 100. With seed 23 and with perfectly matched cells, both independent approaches to 6.45 V were quiet throughout the hold. The sweep gave 329 and 328 participating sites respectively. The exact timing and continuity depend on tolerances.

We imposed the supply history, contact and grounded rim. No cell knew the time or its position. A moving threshold contour could account for the changing population. The independent-site comparison is still open.

[Predictions 19–21](predictions.md) · [Per-frame measurements](population.csv) · [Circuit and energy accounting](01-disc.md)

## Reproduce

Use Python 3, NumPy, SciPy, Pillow, DejaVu Sans and GCC. The 1 ms source schedule is in the stimuli function. Each movie starts after two seconds at the first source value, with the same 0.99 reopening ratio as study 3. Each frame covers 20 ms and displays for 80 ms with a pause at the end. Jump voltages are independent uniform draws from 1.5–9 V, seed 501 for the film and 502 for the control. Seed 0 means no component variation. The noise column applies only to jumps.

```sh
gcc -O3 -march=native -ffp-contract=off -fPIC -shared step.c -o step.so
python3 check_step.py
python3 population.py
python3 population_movie.py
python3 settle.py
```
