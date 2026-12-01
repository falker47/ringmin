"""Independent re-check helpers (written from scratch; imports nothing from the repository).

Exact parts use fractions.Fraction.  Transcendental parts use Arb balls
(python-flint) with an explicitly set precision; a sign is accepted only when
the whole ball is strictly on one side of zero.
"""
from fractions import Fraction as Fr
from functools import cmp_to_key

from flint import arb, fmpq, ctx

PREC = 512  # bits; set explicitly by every script through set_prec()


def set_prec(prec=PREC):
    ctx.prec = prec
    assert ctx.prec == prec
    return prec


class Reject(Exception):
    """A witness/certificate failed a check."""


def A(x):
    """Arb enclosure of an exact rational (Fraction or int)."""
    x = Fr(x)
    return arb(fmpq(x.numerator, x.denominator))


def cert_pos(x):
    """True only if the Arb ball x is certified strictly positive."""
    return bool(x.is_finite()) and bool(x > 0) and bool((x.mid() - x.rad()) > 0)


def lo_float(x):
    """A float below the ball (for reporting margins only)."""
    return float(x.mid() - x.rad())


def q_exact(R, a, b):
    """q = ab/((R+a)(R+b)) as an exact rational."""
    return Fr(a * b) / ((R + a) * (R + b))


def theta(R, a, b):
    """Arb enclosure of theta_R(a,b) = 2 asin sqrt(ab/((R+a)(R+b))), R rational > 0."""
    q = q_exact(Fr(R), a, b)
    if not (0 < q < 1):
        raise Reject(f"q not in (0,1) for R={R}, a={a}, b={b}")
    return 2 * A(q).sqrt().asin()


def two_pi():
    return 2 * arb.pi()


def parse_dec(s):
    """Exact rational from a decimal or 'p/q' string."""
    return Fr(str(s).strip())


def check_radii(order, radii):
    """order must be a permutation of the prescribed radii (n >= 3, distinct)."""
    order = list(order)
    radii = list(radii)
    if len(radii) < 3:
        raise Reject("fewer than three radii")
    if any((not isinstance(r, int)) or isinstance(r, bool) or r <= 0 for r in order):
        raise Reject("order contains a non positive-integer entry")
    if len(order) != len(radii):
        raise Reject(f"order has {len(order)} entries, expected {len(radii)}")
    if len(set(order)) != len(order):
        raise Reject("order repeats a radius")
    if sorted(order) != sorted(radii):
        raise Reject("order is not a permutation of the prescribed radii")


# ---------------------------------------------------------------------------
# Exact rational Cartesian witness (manuscript Section 6.5, Eq. (14))
# ---------------------------------------------------------------------------

def stereo_center(U, r, t):
    den = 1 + t * t
    return ((U + r) * (1 - t * t) / den, (U + r) * (2 * t) / den)


def _half(p):
    x, y = p
    if y > 0 or (y == 0 and x > 0):
        return 0
    return 1


def _polar_cmp(p, q):
    hp, hq = _half(p), _half(q)
    if hp != hq:
        return -1 if hp < hq else 1
    cr = p[0] * q[1] - p[1] * q[0]
    if cr > 0:
        return -1
    if cr < 0:
        return 1
    return 0


def cartesian_exact(order, ts, U, radii, require_order=True):
    """Exact check of a stereographic witness.

    order[i] is the radius whose parameter is ts[i].  Verifies with rationals:
      * permutation / well-formedness,
      * |C_r|^2 == (U+r)^2 (external tangency to the central circle),
      * |C_a-C_b|^2 >= (a+b)^2 for ALL pairs (reports whether all are strict),
      * the centres have pairwise distinct directions and their
        counter-clockwise polar order is the claimed cyclic order
        (or its reflection; reported).
    Returns a dict of exact margins.  Raises Reject otherwise.
    """
    U = Fr(U)
    if U <= 0:
        raise Reject("U must be positive")
    check_radii(order, radii)
    if len(ts) != len(order):
        raise Reject("number of stereographic parameters differs from n")
    ts = [Fr(t) for t in ts]
    n = len(order)
    pts = [stereo_center(U, r, t) for r, t in zip(order, ts)]
    for r, (x, y) in zip(order, pts):
        if x * x + y * y != (U + r) ** 2:
            raise Reject(f"centre of radius {r} is not at distance U+r")
    min_gap = None
    min_pair = None
    min_len = None
    strict = True
    for i in range(n):
        for j in range(i + 1, n):
            a, b = order[i], order[j]
            d2 = (pts[i][0] - pts[j][0]) ** 2 + (pts[i][1] - pts[j][1]) ** 2
            gap = d2 - (a + b) ** 2
            if gap < 0:
                raise Reject(f"disks {a} and {b} overlap: d^2-(a+b)^2 = {float(gap):.3e}")
            if gap == 0:
                strict = False
            # length margin d-(a+b) = gap/(d+(a+b)) > gap/(2(a+b)+gap/(a+b)) ; report a float
            length = float(gap) / (float(d2) ** 0.5 + a + b)
            if min_gap is None or gap < min_gap:
                min_gap, min_pair = gap, (a, b)
            if min_len is None or length < min_len:
                min_len = length
    # polar order
    idx = sorted(range(n), key=cmp_to_key(lambda i, j: _polar_cmp(pts[i], pts[j])))
    for u in range(n):
        if _polar_cmp(pts[idx[u]], pts[idx[(u + 1) % n]]) == 0 and n > 1:
            raise Reject("two centres share a direction")
    seq = [order[i] for i in idx]
    k = seq.index(order[0])
    ccw = seq[k:] + seq[:k]
    cw = [ccw[0]] + ccw[1:][::-1]
    if ccw == list(order):
        orient = "ccw"
    elif cw == list(order):
        orient = "cw"
    else:
        orient = "MISMATCH"
        if require_order:
            raise Reject(f"polar order {ccw} is not the claimed cyclic order {list(order)}")
    return {
        "pairs": n * (n - 1) // 2,
        "tangencies": n,
        "min_sq_gap": min_gap,
        "min_sq_gap_pair": min_pair,
        "min_length_margin": min_len,
        "strict": strict,
        "orientation": orient,
        "polar_order_ccw": ccw,
    }


# ---------------------------------------------------------------------------
# Angular (Lemma "both directed arcs") check with Arb
# ---------------------------------------------------------------------------

def angular_check(order, pos, U, radii):
    """pos[i] : Arb ball or exact Fraction, angle (radians) of the disk order[i].

    Certifies, for the placement at central radius U:
      * 0 <= pos[0] < pos[1] < ... < pos[n-1] < 2 pi,
      * for all i<j:  theta_U <= pos[j]-pos[i] <= 2 pi - theta_U   (strict signs certified),
      * hence the n consecutive directed gaps (incl. the closing gap) are >= theta and sum to 2 pi.
    Returns min slack (radians, lower float) and 2 pi - C_sigma(U).
    """
    U = Fr(U)
    check_radii(order, radii)
    n = len(order)
    if len(pos) != n:
        raise Reject("number of positions differs from n")
    P = [p if isinstance(p, arb) else A(p) for p in pos]
    tau = two_pi()
    if not (bool(P[0].is_finite()) and bool(P[0] >= 0)):
        raise Reject("first position not certified >= 0")
    for i in range(n - 1):
        if not cert_pos(P[i + 1] - P[i]):
            raise Reject("positions are not certified strictly increasing")
    if not cert_pos(tau - P[-1]):
        raise Reject("last position not certified < 2 pi")
    min_slack = None
    min_info = None
    cnt = 0
    for i in range(n):
        for j in range(i + 1, n):
            a, b = order[i], order[j]
            th = theta(U, a, b)
            sep = P[j] - P[i]
            fwd = sep - th
            wrap = tau - sep - th
            for kind, s in (("forward", fwd), ("wrap", wrap)):
                cnt += 1
                if not cert_pos(s):
                    raise Reject(
                        f"{kind} inequality not certified for disks {a},{b}: slack ~ {float(s.mid()):.3e} rad")
                v = lo_float(s)
                if min_slack is None or v < min_slack:
                    min_slack, min_info = v, (a, b, kind)
    csum = sum((theta(U, order[i], order[(i + 1) % n]) for i in range(n)), arb(0))
    closure = tau - csum
    if not cert_pos(closure):
        raise Reject("sum of adjacent kernel angles not certified < 2 pi")
    return {"directed_inequalities": cnt, "min_slack_rad": min_slack, "min_slack_at": min_info,
            "two_pi_minus_chain_sum": lo_float(closure)}


def cartesian_arb(order, pos, U, radii):
    """Direct Cartesian interval check from angles: C_i=(U+r_i)(cos,sin).

    Certifies |C_i-C_j| - (r_i+r_j) > 0 for all pairs, and that |C_i| - r_i
    encloses U (external tangency to the central circle) with tiny radius.
    """
    U = Fr(U)
    check_radii(order, radii)
    n = len(order)
    P = [p if isinstance(p, arb) else A(p) for p in pos]
    UA = A(U)
    C = []
    worst_tan = 0.0
    for r, p in zip(order, P):
        s, c = p.sin_cos()
        x, y = (UA + r) * c, (UA + r) * s
        C.append((x, y))
        dev = (x * x + y * y).sqrt() - r - UA
        if not dev.contains(arb(0)):
            raise Reject("tangency enclosure does not contain U")
        w = float(dev.rad()) + abs(float(dev.mid()))
        worst_tan = max(worst_tan, w)
        if w > 1e-60:
            raise Reject("tangency enclosure too wide")
    min_m = None
    min_pair = None
    for i in range(n):
        for j in range(i + 1, n):
            a, b = order[i], order[j]
            d = ((C[i][0] - C[j][0]) ** 2 + (C[i][1] - C[j][1]) ** 2).sqrt()
            m = d - (a + b)
            if not cert_pos(m):
                raise Reject(f"distance not certified >= r_i+r_j for disks {a},{b}: {float(m.mid()):.3e}")
            v = lo_float(m)
            if min_m is None or v < min_m:
                min_m, min_pair = v, (a, b)
    return {"pairs": n * (n - 1) // 2, "min_dist_margin": min_m, "min_dist_pair": min_pair,
            "tangency_enclosure_width": worst_tan}


def stereo_angles(ts):
    """Arb angles in [0, 2pi) of stereographic parameters t (angle = 2 atan t)."""
    tau = two_pi()
    out = []
    for t in ts:
        t = Fr(t)
        ang = 2 * A(t).atan()
        if t < 0:
            ang = ang + tau
        out.append(ang)
    return out
