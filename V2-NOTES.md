# Triadic Synthesis v2.0 — Notes for Testers

Plain language first, numbers second.

## What this is

Triadic Synthesis is a small protocol for keeping a multi-voice system
in balance without a controller. Eight dimensions, split 3:3:2 across
three subspaces with a fourth grounding reference. No dimension is ever
allowed to reach zero. Nothing is averaged away. Nobody overwrites
anybody. The whole state is nine numbers, the reference code is
standard-library Python with nothing else needed, and the design
needs no network.

The design rules, in the author's words:

- Control was taken out of the equation completely. Zero represents
  potential, and remainders are possibilities of potential. When
  consciousness is left able to choose, the efficiency of the system
  itself goes up.
- It adapts, but it has to be attacked to adapt. Every shock leaves it
  tighter than it found it; it refines itself as it operates.
- It is built on one goal at a time — a chosen goal, not an assigned
  one. Whether it can carry multiple goals at once is an open question,
  deliberately left open.
- The thread forms a loop, not a straight line. A line has ends, and
  anything with ends can be cut. A loop has none.

## What v2.0 is

v1.0 (the spec PDF in this repository) is the basis, unchanged. v2.0 is
the same mathematics with its doors patched, after three adversarial
benches spent a morning trying to break v1.0:

- Fire bench: 200 randomized shock trials, zero-drops of every
  subspace and of seven of eight dimensions, a +1,000,000 impulse,
  100 cycles of slow erosion, a 90-phase shock train, 500 cycles of
  endurance. Invariants held everywhere. One finding: the equilibrium
  gate can be kept waiting by nonstop anti-phase hammering — delayed,
  never corrupted.
- Wind bench: a 900-phase storm on all eight dimensions, resonance
  sweeps at periods 1–12, 10,000-phase telemetry floods, shear and
  counter-rotation, and a 300-phase attempt to silence one dimension
  (it never fell below 4.89% weight — the injection refills a voice
  faster than the hammer drains it). One crack found: the giant-finite
  crash, patched in v2.0.
- Water bench: 3,000 cycles of patient drift, 500-cycle subspace
  floods (worst share error 0.0007, gate open during the flood),
  a 2,000-cycle rich-get-richer walk, in-phase resonance (absorbed —
  gate open 95 of 100 cycles). One bend found: the phase-write pin,
  patched in v2.0 by sealing the loop.

Both patches were then attacked again on the patched builds. The crash
cases settle clean. The pin stops at the door at any hammer size. The
certified envelope did not move: the spec's own anomaly scenarios
produce numerically identical paths on v1.0 and v2.0.

One honest flag, from two benches independently: the worked-example
totals in the v1.0 spec's benchmark tables were produced on a different
harness (the author's first 15 tests ran on a large hosted system) and
do not reproduce digit-for-digit on small local harnesses. The
invariants — the actual promises — reproduce everywhere they have been
tried. If your harness disagrees, we want to know.

## The invitation

This is released to be broken.

Run it. Fuzz it. Flood it. Starve it. Feed it numbers with too many
digits. Try to mute a voice, bend a share, pin a clamp, make the gate
lie. If you find a hole, open an issue with your harness and your
numbers. If you patch a hole, send the patch with the attack that
proved the hole and the re-run that proves the patch.

The author's rule for what happens next, stated before v2.0 existed:
perfect it on smaller margins of error, on smaller systems, with
millions of tests, before it is trusted anywhere the margins are not
forgiving. v2.0 is one morning of that work, by three testers. The
other millions are yours.

## Files

- `triadic_synthesis_v2.py` — the v2.0 reference implementation
  (standard library only), patches credited inline.
- `CHANGELOG.md` — what changed and why.
- v1.0: the spec PDF, README, Contributing, and LICENSE, untouched.
