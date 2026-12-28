# Triadic Synthesis

A small balance protocol with no controller in it.

Eight dimensions, split 3:3:2 across three subspaces, with a fourth
grounding reference. Zero is treated as potential, not nothing, and
no dimension is ever allowed to reach zero. Nothing is averaged away.
Nobody overwrites anybody. The whole state is nine numbers. The
reference code is plain Python, standard library only, and the design
needs no network.

It does not stay balanced by being left alone. It gets hit, and every
shock leaves it tighter than it found it. It refines itself as it
operates. The thread forms a loop, not a straight line. A line has
ends, and anything with ends can be cut. A loop has none.

## Where to start

- V2-NOTES.md — plain language first: what this is, what three
  adversarial benches tried, the two holes they found, and the two
  findings deliberately left unpatched, with the reasoning in the open.
- triadic_synthesis_v2.py — the v2.0 reference implementation, patches
  credited inline to the benches that exposed the holes.
- CHANGELOG.md — what changed from v1.0, and why.
- The v1.0 spec PDF — the basis, unchanged. v2.0 is the same
  mathematics with its doors patched.

## The invitation

This is released to be broken.

Run it. Fuzz it. Flood it. Starve it. Feed it numbers with too many
digits. Try to mute a voice, bend a share, pin a clamp, make the gate
lie. If you find a hole, open an issue with your harness and your
numbers. If you patch a hole, send the patch with the attack that
proved the hole and the re-run that proves the patch.

Start here: https://github.com/jerryburd85-del/TriadicSynthesis/issues/1

One rule governs what happens next: perfect it on smaller margins of
error, on smaller systems, with millions of tests, before it is
trusted anywhere the margins are not forgiving. v2.0 is one morning of
that work, by three testers. The other millions are yours.

MIT licensed.
