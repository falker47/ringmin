"""Referee's own library for the seam-onset review (written from scratch).

Definitions follow the manuscript main.tex (Section 3 rank rule, Section 5 /
Appendix A.1-A.2):

  sigma_{k,n}: rank cycle sigma*_N (N = n-k+1), rank i -> radius k+i-1.
  theta_R(a,b) = 2 asin sqrt(ab/((R+a)(R+b))).
  C_{k,n}(R)   = sum of theta_R over the N cyclically adjacent pairs.
  R_{k,n}      = unique root of C_{k,n}(R) = 2 pi.
  Delta_{k,n}  = theta(n,k)+theta(k,n-1)-theta(n,n-1) at R = R_{k,n}.
  s_k          = least n with Delta_{k,n} < 0  (manuscript App. A.5:
                 "first integer where D_{k,n} > 0").

All verdict-supporting computation uses Arb balls (python-flint) at an
explicit precision; float64 is used only to *propose* a root bracket that is
then certified by Arb.
"""
import math
import numpy as np
from flint import arb, ctx

PREC = 128


def rank_cycle(N):
    """Rank cycle sigma*_N exactly as in the manuscript (Section 3)."""
    H = (N + 1) // 2
    A, B = [], []
    j = 0
    while True:
        added = False
        x = 1 + 2 * j
        if 1 <= x <= H:
            A.append(x); added = True
        y = N - 1 - 2 * j
        if y > H:
            A.append(y); added = True
        if not added:
            break
        j += 1
    j = 0
    while True:
        added = False
        x = 2 + 2 * j
        if 1 <= x <= H:
            B.append(x); added = True
        y = N - 2 - 2 * j
        if y > H:
            B.append(y); added = True
        if not added:
            break
        j += 1
    return A + B[::-1] + [N]


def cycle(k, n):
    N = n - k + 1
    return [k + i - 1 for i in rank_cycle(N)]


def edges_from_cycle(cyc):
    N = len(cyc)
    return [(min(cyc[i], cyc[(i + 1) % N]), max(cyc[i], cyc[(i + 1) % N])) for i in range(N)]


def edges_A5(k, n):
    """Edge list (A.5) of the manuscript = (3)-(4) of SUPNICK_SEAM_SEQUENCES.md."""
    N = n - k + 1
    L = k + n
    E = [(k, n)]
    if N % 2 == 0:
        h = N // 2
        E.append((k + h - 1, k + h))
        E += [(i, L - 1 - i) for i in range(k, k + h - 1)]
        E += [(i, L + 1 - i) for i in range(k + 1, k + h)]
    else:
        h = (N - 1) // 2
        E += [(i, L - 1 - i) for i in range(k, k + h)]
        E += [(i, L + 1 - i) for i in range(k + 1, k + h + 1)]
    return E


def checked_edges(k, n):
    """Build the cycle from the rank rule, check it is a cyclic arrangement of
    k..n, that the neighbours of k are n-1 and n, and that its edge set equals
    (A.5).  Returns the edge list (pairs a<=b)."""
    cyc = cycle(k, n)
    N = n - k + 1
    if len(cyc) != N or sorted(cyc) != list(range(k, n + 1)):
        raise AssertionError(("not a permutation", k, n))
    i = cyc.index(k)
    nb = {cyc[(i - 1) % N], cyc[(i + 1) % N]}
    if nb != {n - 1, n}:
        raise AssertionError(("neighbours of k", k, n, nb))
    E = edges_from_cycle(cyc)
    E5 = [(min(a, b), max(a, b)) for a, b in edges_A5(k, n)]
    if len(set(E)) != N or sorted(E) != sorted(E5):
        raise AssertionError(("edge set != (A.5)", k, n))
    return E


# ---------------------------------------------------------------- float (exploration only)
def float_root(E):
    a = np.array([e[0] for e in E], dtype=np.float64)
    b = np.array([e[1] for e in E], dtype=np.float64)
    ab = a * b
    s = a + b
    sq = np.sqrt(ab)

    def C(R):
        return 2.0 * np.sum(np.arctan(sq / np.sqrt(R * (R + s))))

    def dC(R):
        g = R * (R + s)
        return -2.0 * np.sum(sq * (2 * R + s) / (np.sqrt(g) * (g + ab)))

    twopi = 2 * math.pi
    R = max(float(np.sum(sq)) / math.pi - float(np.max(s)) / 2, 0.05)
    # safeguarded Newton, then bisection fallback
    for _ in range(100):
        f = C(R) - twopi
        step = f / dC(R)
        Rn = R - step
        if Rn <= 0:
            Rn = R / 2
        if abs(Rn - R) <= 4e-16 * R:
            R = Rn
            break
        R = Rn
    return float(R)


# ---------------------------------------------------------------- rigorous (Arb)
def theta_arb(R, a, b):
    """theta_R(a,b) by the defining formula (A.1), R an arb ball."""
    return 2 * (arb(a * b) / ((R + a) * (R + b))).sqrt().asin()


def C_arb(E, R):
    s = arb(0)
    for a, b in E:
        s += (arb(a * b) / ((R + a) * (R + b))).sqrt().asin()
    return 2 * s


def certified_bracket(E, R0=None, eps0=2.0 ** -36):
    """Return floats lo<hi with Arb-certified C(lo) > 2pi > C(hi)."""
    if R0 is None:
        R0 = float_root(E)
    twopi = 2 * arb.pi()
    eps = eps0
    for _ in range(12):
        lo = R0 * (1 - eps)
        hi = R0 * (1 + eps)
        clo = C_arb(E, arb(lo))
        chi = C_arb(E, arb(hi))
        if (clo > twopi) and (chi < twopi):
            return lo, hi, clo - twopi, twopi - chi
        eps *= 4
    raise AssertionError("bracket not certified")


def out_lo(x):
    """float lower bound of arb x (outward by one ulp beyond nearest rounding)."""
    return math.nextafter(float(x.lower()), -math.inf)


def out_hi(x):
    return math.nextafter(float(x.upper()), math.inf)


def kappa_arb(k, n):
    k_, n_ = arb(k), arb(n)
    return 1 / k_ + 1 / n_ + 1 / (n_ - 1) - 2 * ((2 * n_ + k_ - 1) / (k_ * n_ * (n_ - 1))).sqrt()
