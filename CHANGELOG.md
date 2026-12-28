# Changelog

## v2.0 — 2026-12-28

The v1.0 mathematics is untouched. v2.0 patches the doors.

Three adversarial benches attacked v1.0 on the morning of 2026-12-28 —
hundreds of trials: shock fuzzing, zero-drops, subspace floods, erosion,
resonance sweeps, storms, telemetry floods, and endurance runs. The
dynamics never broke. Two holes were found, both at the edges, and both
are patched in `triadic_synthesis_v2.py`:

- **Giant-finite crash (fixed).** Two finite entries of 1e308 passed the
  v1.0 intake checks (they are not NaN and not infinite), summed the
  total to infinity, and crashed the next step. One alone crushed the
  other seven weights to subnormal dust. Patch: magnitude discipline —
  any state whose largest entry passes 1e150 is rescaled by ratio before
  use, at intake and at the top of every phase. Ratios, weights and
  shares are untouched; only the altitude changes. Both crash cases now
  settle clean in 3 cycles.
- **Phase-write pin (fixed).** Writing directly into a dimension between
  phases, past the filter, could hold that dimension near the floor
  while the writes kept coming. Patch: the loop is sealed. There is
  exactly one way in — `apply_intake`, once per cycle, through the
  softplus filter, non-finite deltas rejected. Through the door, the
  same attack at any size stops at the same floor and recovers the
  moment it stops.

Documented and deliberately not patched:

- **Gate waiting.** Under nonstop anti-phase forcing, the equilibrium
  gate stays shut while the attack lasts. Nothing corrupts; it settles
  1 cycle after the attack stops. Closing this would mean letting the
  gate certify balance in the middle of an attack. The gate can be made
  to wait. It cannot be made to lie.
- **The alpha floor (0.15)** is structurally unreachable at the
  certified coefficients. A tested retune exists; it is not shipped,
  because it would change coupling behavior in every legitimate
  recovery to defend a corner the dynamics cannot reach.

Also in this release: `V2-NOTES.md` — the full bench record in plain
language, the design notes, and an open invitation to testers.

v1.0 stays in this repository exactly as published. Work off either
basis; if you find a hole in v2.0, that is the work working.

## v1.0 — 2026-12-28

Initial public release: README, Contributing, MIT License, and the
spec — *Triadic Synthesis & Elemental Quartet Protocol — Open-Source
Spec (v1.0)* (PDF).
