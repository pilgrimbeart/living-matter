# Round 1 · registered screen

**Question.** Does coupling produce behaviour we failed to predict and help maintain local dynamics during a disturbance? [Matrix](MATRIX.md) · [CSV](predictions.csv)

Each combination is a minimal, driven, dimensionless analogue. The eight coupling laws are alternatives. So are the eight cell laws and eight initial drive histories. This is a fixed first pass at one parameter point per combination. The names identify the physical intuition. No equivalence to a particular circuit, material or biological mechanism is assumed.

## Apparatus

20 × 20 sites, periodic boundaries, four nearest neighbours. No permanent component disorder. Initial activity x uniform in [0.05,0.95], local slow state q in [0,0.1], independent draws from seed 17 shared across cases, other states initially empty unless specified. Check candidates with seeds 23 and 71 and half the step. The experimenter uses simultaneous forward Euler steps of 0.1 model time units. Hard bounds represent saturation. Report invalid runs. Only the apparatus knows coordinates, the drive schedule or the observation windows.

For time 0–80 use the registered drive. Then supply 0.52 everywhere until 200, except for two identical interruptions at 120–140 and 160–180. Set external input to zero there on the central 6 × 6 patch, leaving links intact. Compare each case with an otherwise identical twin with all neighbour influence disabled. We test continued oscillation as one operational proxy for function. Steady states, including useful memory, can score poorly. A rescue does not imply free energy, an organism or cooperation.

| Drive | Input in the first 80 units | Primary discrepancy statistic W before subtraction |
|---|---|---|
| Uniform | 0.52 | Spatial SD of each site's mean x over 60–80 |
| Gradient | 0.12–0.92 left to right | RMS within-column SD of mean x over 60–80 |
| Periodic | 0.52 + 0.36 sin(2πt/10) | Mean absolute difference between corresponding samples in cycles 7 and 8 |
| Random | Shared uniform [0.12,0.92], redrawn every 2 units | Same as uniform |
| Moving strip | Three columns at 0.92 moving right one column per unit over a 0.18 background | Spatial SD of mean x over 105–120 |
| Two disturbances | Two radius-2 spots centred at (5,10) and (15,10) pulsing at periods 8 and 13, high 0.95 for two units, otherwise 0.18 | Spatial SD of mean x over 105–120 |
| Omission | 0.92 for first two units of each period of ten, otherwise 0.18. Omit pulse at 70 | Mean absolute change from 68–70 to 70–72, per site. Compare with early omission controls before inferring prediction |
| Deterioration | Linear fall from 0.92 to 0.12 | Late (60–80) minus early (0–20) fraction cycling |

Subtract the isolated twin's statistic to obtain signed W. The null in each row is that excess is at most 0.12. This is a coarse screen for the qualitative prediction in the matrix, not a significance test. Also record activity, spatial spread, history after release, cycle change and all trial movies so unanticipated effects outside W remain inspectable.

## Model families

The cell variable x relaxes towards a local production target with unit time constant. A stimulus u plus the specified local feedback drives the target. Neighbour exchange may also enter the x derivative. All sites obey the same law. Slow states represent recovery, occupancy, transport, availability or storage. The executable equations and constants are versioned with the simulator.

| Interaction | Physical intuition and isolated control |
|---|---|
| Resistive | Flow proportional to neighbour level difference. Remove flow. |
| Capacitive | Exchange differences in x minus its local low-pass trace, so static differences stop driving current. Remove exchange. |
| Inductive | Integrate neighbour differences into a decaying flow. Remove flow. |
| Thermal | Activity heats a diffusing local store that inhibits production. Keep self-heating when isolated. |
| Finite resource | Activity depletes a replenishing shared resource. Keep local depletion and replenishment. |
| Nonlinear | Passive exchange increases with squared contrast. Remove exchange. |
| Use-dependent | Coactivity increases conductance on individual undirected links, which decay towards baseline. Remove exchange. |
| Mechanical | Activity drives damped displacement coupled by springs. Keep the local damped response without springs. |

| Cell | Local behaviour supplied |
|---|---|
| Hysteresis | Relay with distinct closing and reopening thresholds and negative feedback from x |
| Excitation and exhaustion | Fast recurrent excitation opposed by delayed recovery |
| Slow positive feedback | Past activity favours the high state |
| Slow negative feedback | Past activity inhibits further production |
| Non-monotonic | Production peaks at intermediate drive |
| Competing processes | x and a second population inhibit each other |
| Activity-dependent sensitivity | Accumulated use reduces gain |
| Leaky storage | A local store charges from input, leaks and powers discharge through a relay |

The external drive and implicit active production supply the energy. The stimulus interruption removes one input, not every internal power source. Couplings are local. Only some are conservative fluxes. No physical energy accounting or device claim is appropriate for these reduced equations.

## Scoring and criticism

A site counts as cycling in a 20-unit window when its range exceeds 0.24 in at least three of the four consecutive five-unit quarters. A single monotone excursion can still fool this proxy. Inspect traces before calling a result sustained. R is the mean cycling fraction in the dark patch over both interruptions minus the same isolated fraction. Also record the protected central 2 × 2 and changes from first to second interruption. Compare neighbouring sites to establish whether activity was simply imported from a driven edge.

- Surprise S = 0 below both screens, 1 for W > 0.12 or R > 0.25, 2 for W > 0.24 or both screens, 3 only after a replicated discrepancy survives a mechanism-specific challenge and remains unexplained. A large raw score can be a predictable consequence of the law. Downgrade explicitly in review.
- Relevance L = 0 for R ≤ 0.05, 1 for R > 0.05, 2 for R > 0.25, 3 only with R > 0.5 and a core gain > 0.25. Verify stability under changed initial conditions. A repeatable activity gain is evidence for a proxy only.
- Rerun every positive screen (S ≥ 1) with seeds 23 and 71 at 0.1 and seed 17 at 0.05. Prioritise cases meeting both thresholds on all runs. Review unusual negative outcomes, near misses, repeated families and outliers in the movies too. Use one specific ablation per distinct promising mechanism. Check for direct transport, shared drive, common start, phase shifts, metric artefacts and finite-size effects. Do not equate history dependence with learning.

The thresholds are judgement calls made before simulation. Each row makes a composite prediction from its three ingredients. The contrast with isolation is the testable bet. The 512 results are related comparisons. Report counts and counterexamples rather than inferential p-values. Continue through familiar failures, then reassess the search design at the end of the grid.

## Addendum before execution · noise as the only energy input

IDs 513–576 add a ninth environment across every coupling and cell. There are now 576 primary cases. The original random drive has positive bias and holds a level for two time units. It is a different experiment.

Apply a common **zero-mean alternating signal** for the full 200 units, with no fixed voltage added, to an ideal unit resistive absorber. Sites see instantaneous absorbed power as the nonnegative drive u = voltage². This transducer is supplied explicitly. It is a physical assumption, not spontaneous rectification by the material. The same 6 × 6 interruptions disconnect that input. Generate random phases with equal spectral amplitude over nonzero Fourier bins 0.05–4 cycles per unit on a 0.1 grid, repeated sampling of the same waveform at half steps. Use a matched narrow band 0.05–0.20 and a constant voltage at equal power. Normalise each of the five intervals [0,120), [120,140), [140,160), [160,180), [180,200) separately to zero mean and mean square 0.52. Thus each absorber receives the same integrated input energy under all three drives even after cuts. Segment joins and sample holding colour the continuous spectrum. These are finite band experiments.

Predict that fast variations mostly average out and the narrow band modulates activity more strongly. Per row score W as for common random input, R and L as above. Also flag a broadband-only effect if the patch cycles under broadband more than 0.25 above **both** matched drives. Apply the same seed and step checks to this extra flag. Compare patch function against isolation for each waveform. Explicitly check the effect of removing the square-law transducer on an electrical sheet separately. No zero-voltage-mean claim applies to the absorbed power.

### Direct electrical comparison

Apply the same common bipolar voltage directly to the shared plate of study 6, without a rectifier. Compare 3 V DC with a 3 V RMS zero-mean drive in 5–4000 Hz and 5–20 Hz bands for 1 s from discharge. Predict that the feed RC attenuates fast zero-mean input, leaving little activity. Compare a full-wave rectifier using the same trace. Match available power in a fixed reference resistor. Measure actual energy from the source separately because the sheet presents a changing load. Test at 50 and 25 µs with identical input samples held for 100 µs. A strong response without rectification over the final 200 ms would warrant follow-up.
