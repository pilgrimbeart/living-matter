# Reproduce round 1

Use a clean checkout on Linux with Python 3, NumPy, Pillow, DejaVu Sans and g++ with C++17. Start at the repository root. Verification compares rounded results with the stored rows. Nonlinear dynamics may diverge on other builds. Inspect discrepancies before regenerating files.

```sh
cd search
g++ -O3 -std=c++17 -ffp-contract=off -fPIC -shared model.cpp -o model.so
g++ -O3 -std=c++17 -ffp-contract=off -fPIC -shared voltage.cpp -o circuit.so
python3 verify.py
```

To regenerate the data and GIFs, continue in the same directory. This overwrites generated outputs. Run in order on one machine because the movies use intermediate frames in /tmp/living-screen and /tmp/volts_*.npz.

```sh
python3 screen.py
python3 challenges.py
python3 diagnostics.py
python3 outline.py
python3 rk.py
python3 voltage.py
python3 noise_controls.py
python3 gallery.py
python3 highlights.py
python3 verify.py
```

The [protocol](PROTOCOL.md) defines W, R, S, L and the noise test. Join [predictions](predictions.csv) and [noise predictions](noise.csv) to [results](results.csv) by three-digit ID. The sub column counts subdivisions of the 0.1 step. Patch and core are cycling fractions averaged over the two interruptions. AC is the extra broadband flag. Empty power controls are inapplicable. The [critic](critic.py) computes scores. The [challenge plan](CHALLENGES.md) separates follow-ups from the original screen. The registration scripts are historical generators and are unnecessary for reproduction.
