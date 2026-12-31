# Electrical studies · 1–7

**Can a sea of identical cells spontaneously organise into something that keeps itself alive?**

In [nca-learn](https://github.com/pilgrimbeart/nca-learn) we gave a creature a body and asked whether it could grow a brain and learn. Here we take a step back. Can the creature itself emerge?

## Results so far

1. [Where does the firing go?](studies/01-disc.md) The lone cell cycles, but the disc settles into steady conduction near the source. Narrowing the hysteresis gap produces a handful of repeaters near radius seven.
2. [Can two cells keep each other firing?](studies/02-pair.md) Holding either switch open silenced its partner in one pair. Holding either closed did so in another. A fixed resistor matched to the usual load supported firing in both pairs.
3. [Can a live neighbour beat a resistor?](studies/03-supply.md) Yes, across changing DC supplies in all three pairs. A resistor retuned for each voltage also worked at every tested endpoint. The live neighbour supplies the right average load without external adjustment.
4. [Does the neighbour need to respond?](studies/04-noise.md) Under supply noise, 10 ms averages worked almost as well as exact switching. When one cell drew an extra local load, its live neighbour rarely improved on a replay recorded without the disturbance.
5. [Where does the activity move?](studies/05-population.md) Four whole-sheet movies show a shifting band of repeat firing, a burst of one-off closures and a silent equilibrium at 6.45 V.
6. [Can a shadow trigger firing?](studies/06-plate.md) A shared supply plate brings the whole disc into play. Disconnecting a patch at high supply makes it fire using energy from its neighbours. The firing follows a moving shadow.
7. [Can a resistive plate make a moving shadow?](studies/07-resistive.md) Clamping the supply gradient reproduced almost all the immediate response. No sustained travelling shadow appeared.

**Conclusion.** The sheets redistributed load and recruited different cells as supply changed. None of the tested interventions showed a group improving its ability to sustain itself through experience. A large fraction of the striking imagery followed from the imposed gradients, local thresholds and ordinary recovery. These are useful controls for the [new search](README.md).

## A little electrical universe

Start with a circular sheet of identical cells, powered at the centre and grounded at the rim. Each cell has a capacitor and a switch that closes at one voltage and reopens at a lower one. Neighbouring cells share power through resistive links. The same connections carry information.

With too little current, a cell never fires. With too much, it stays on. Somewhere in between, it can repeatedly charge and discharge. Will a **Goldilocks zone** of activity form around the centre? What happens when the source of energy is also a source of noise?

## What would surprise us?

Imagine a patch of cells falling quiet, freeing up power for its neighbours. Could those neighbours, in turn, maintain the conditions that allow the patch to stay quiet? Could the group keep going as the power supply changes, even when its members couldn't do so alone?

The longer-term question is whether **useful accidents can make themselves more likely to recur**. Where might that memory live — in the cells, their connections, or the environment they change?

## Where we start

First check that a single cell has all three regimes. Then connect the sheet and look around the ring. Cells at the same distance from the source have much the same opportunity. Do they end up doing different jobs?

[First experiment and working practices](AGENTS.md)

## Ground rules

- Keep the rules simple and local. Give no cell a job and supply no external reward.
- Account for every joule. We want to be able to build this one day.
- Show what happens in motion. Follow up surprises by removing what we think made them possible.

[Earlier experiments with waves and memory](https://github.com/pilgrimbeart/learning-matter) · [Ashby's ultrastability, §7/26](https://ashby.info/Ashby%20-%20Design%20for%20a%20Brain%20-%20The%20Origin%20of%20Adaptive%20Behavior.pdf#page=106) · [Self-learning mechanical circuits](https://arxiv.org/abs/2304.08711)
