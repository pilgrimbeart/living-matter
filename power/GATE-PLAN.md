# G · Can a cell decline power?

The U model forces all offered energy into storage. Here the source can retain unused energy. A separate routing control passes some rejected input to immediate neighbours before returning the balance. This is abstract flow control. No wave propagation, impedance model or physical reflection is implied. No site is marked out to do a job.

Hold the U schedule, 12 seeds, 70% emergency discharge and 3% ordinary leak fixed. Compare isolation with standard diffusion. Before injection let e be stored energy and p the offered packet. The following laws apply at every site.

1. Forced intake, the original control.
2. Binary gate. Refuse the whole packet if e+p exceeds 2.1. Expect long interruptions because stored charge has to leak away before another full packet fits.
3. Limited intake. Accept min(p, max(0, 2.1−e)). Expect near full output under steady surplus, even without neighbours. This rule knows its own limit. It is an engineered benchmark, not an emergent achievement.
4. Same limit, but split refusals equally over four neighbours once. Each accepts only up to remaining headroom. Return any leftover. No routing in isolation. Expect little gain in a spatially common drive unless headroom varies.

After admission use the same local exchanges and switching. Clamp numerical overshoots of the 2.1 boundary within 1e-12, with a matching tolerance at 1. Track offered, locally refused, taken up by neighbours, unadmitted, internally dissipated, switched and stored energy separately. The source retains unadmitted energy without reoffering it during the run. Gate and routing costs are unknown and set to zero. This changes the source boundary condition. No savings claim for a source that must dump all rejected power.

Predict limited intake reduces internal dissipation by at least 50% versus forced intake and achieves at least 0.95 switches per step at steady 1.35. Flag a collective gain only for ≥0.05 above the best gated isolated rate in the same challenge, positive in 10 of 12 pairs. Report all challenges, including how bursty power affects the ability to reach the switching ceiling. Verify conservation for every step and reconcile against the U reference. A one-site decision that solves the task is a baseline.
