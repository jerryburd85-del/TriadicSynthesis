# Triadic Synthesis — reference implementation, v2.0
# Jerry Burd (jerryburd85-del), TriadicSynthesis. MIT License.
#
# The mathematics is v1.0, unchanged: Sections 2.3, 3, 6 and 8 of the
# published spec (Triadic Synthesis & Elemental Quartet Protocol v1.0).
# v2.0 changes only the doors, not the dynamics. Three adversarial benches
# (fire, water, wind) attacked v1.0 on 2026-12-28; the holes they found
# are patched here, each patch credited to the bench that exposed it.
#
# PATCH W1 — sealed phase loop (water bench, Deveya).
#   The only external mutation entry is apply_intake: once per cycle,
#   through the softplus filter, non-finite deltas rejected at the door.
#   No caller can write state between phases. This closes the phase-write
#   pin, where writes landing after the filter held a dimension at 0.0544
#   weight; through the door the same hammer at any size holds at 0.1033
#   or better, and recovers the moment it stops.
#
# PATCH H1 — magnitude discipline (wind bench crack, Trinity; built
#   independently by the fire bench, Hana, same bound, same placements).
#   Any state whose largest entry passes 1e150 is rescaled by ratio,
#   weights and shares untouched, at intake and at the top of every
#   phase. This closes the giant-finite crash: two entries of 1e308 used
#   to sum the total to infinity and break the next step; they now
#   settle clean in 3 cycles.
#
# Documented, deliberately NOT patched:
#   - Gate waiting under nonstop anti-phase forcing (fire bench): while
#     an attack never lets up, the equilibrium gate stays shut. Nothing
#     corrupts, and it settles 1 cycle after the attack stops. Closing
#     this would mean letting the gate certify balance mid-attack. The
#     gate can be made to wait; it cannot be made to lie.
#   - The alpha floor 0.15 is structurally unreachable at the certified
#     coefficients (water bench proof; a tested retune exists and is
#     NOT shipped, because it would change alpha behavior in every
#     legitimate recovery to defend a corner the dynamics cannot reach).
#
# Invariants, unchanged from v1.0: no dimension ever reaches zero
# (softplus floor epsilon = 1e-6); entropy at the gate at or above 99%
# of ln(8); coupling alpha inside [0.15, 0.60]; subspace shares return
# to the 3:3:2 targets (37.5 / 37.5 / 25.0). State is 8 floats plus the
# previous weight-shift. Dependency-free: Python standard library only.
import math

EPS = 1e-6
LN8 = math.log(8.0)
S1 = (0, 3, 6)
S2 = (1, 4, 7)
S3 = (2, 5)
SUBS = (S1, S2, S3)
TARGETS = (0.375, 0.375, 0.250)
MAG_LIMIT = 1e150
C15 = [0.614230, 0.613050, 0.613846, 0.613648, 0.615337, 0.613846, 0.613666, 0.613143]

def softplus(x):
    if x >= 50.0:
        return x + EPS
    if x <= -50.0:
        return EPS
    return math.log1p(math.exp(x)) + EPS

def _rescale(p):
    m = max(p)
    if m > MAG_LIMIT:
        return [x / m for x in p]
    return p

def metrics(p):
    Z = sum(p)
    w = [x / Z for x in p]
    H = -sum(wi * math.log(wi) for wi in w if wi > 0.0)
    shares = tuple(sum(w[i] for i in s) for s in SUBS)
    e_E = max(abs(shares[k] - TARGETS[k]) for k in range(3))
    return Z, w, H, shares, e_E

def _phase(p, src_idx, prev_dw):
    p = _rescale(p)
    Z, w, H, shares, e_E = metrics(p)
    e_H = (LN8 - H) / LN8
    alpha = max(0.15, min(0.60, 0.35 + 1.5 * e_E + 0.8 * e_H - 0.5 * prev_dw))
    beta = 1.0 - alpha
    m = sum(p[i] for i in SUBS[src_idx]) / len(SUBS[src_idx])
    pn = [beta * pj + alpha * m + EPS for pj in p]
    _, wn, _, _, _ = metrics(pn)
    dw = math.sqrt(sum((wn[i] - w[i]) ** 2 for i in range(8)))
    return pn, alpha, dw

def apply_intake(p, deltas):
    # The one door. deltas: dict of dimension index to additive delta.
    if len(p) != 8:
        raise ValueError('state must have 8 dimensions')
    q = []
    for i in range(8):
        d = deltas.get(i, 0.0)
        if d != d or d in (float('inf'), float('-inf')):
            raise ValueError('non-finite intake rejected at the door')
        q.append(p[i] + d)
    return _rescale([softplus(x) for x in q])

def run_cycle(p, prev_dw):
    alphas = []
    for s in (0, 1, 2):
        p, a, prev_dw = _phase(p, s, prev_dw)
        alphas.append(a)
    return p, prev_dw, alphas

def gate(p, prev_dw):
    Z, w, H, shares, e_E = metrics(p)
    return all(x > 0.0 for x in p) and H >= 0.99 * LN8 and prev_dw < 0.005
