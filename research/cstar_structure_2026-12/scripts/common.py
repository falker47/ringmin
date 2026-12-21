"""Shared helpers for the scripts of research/cstar_structure_2026-12.

Everything here is binary64 arithmetic.  Nothing computed with these helpers
is a certificate: the certified statements of the repository are the ones
checked by the exact verifiers of research/cstar_bracket_2026-12 and
research/fable_cstar_2026-12, which these scripts only read.

Notation (NOTE.md, Section 1): a mark a in (0,1] has the sign s = sqrt(a);
two points need distance >= s_i s_j.
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
BRACKET_DIR = os.path.join(ROOT, "research", "cstar_bracket_2026-12")
CYCLIC_DIR = os.path.join(BRACKET_DIR, "upper", "cert")
LOWER_CERT = os.path.join(BRACKET_DIR, "lower", "m2_s0_19over50_k192_d6.json")

# certified enclosure of C_* (knowledge/GLOBAL_BOUNDS_ASYMPTOTICS.md)
C_LOWER = 0.140859570128
C_UPPER = 0.140862974434

# ----------------------------------------------------------------- Model 1
S_M = 2.0 / math.sqrt(7.0)        # sign of the mark 4/7
F_0 = 1.0 / math.sqrt(7.0)        # sign of the mark 1/7
SQ3 = math.sqrt(3.0)
E1 = 0.25 + SQ3 * math.pi / 36.0 + SQ3 / 6.0 * math.asin(1.0 / 7.0)
C1 = E1 / math.pi


def _P(t):
    """Primitive of sqrt(1 - 3 t^2 / 4)."""
    y = SQ3 * t / 2.0
    return (y * math.sqrt(max(0.0, 1.0 - y * y)) + math.asin(min(1.0, y))) / SQ3


def _Q(s):
    """Primitive of sqrt(4 (1 - s^2) / 3)."""
    return (s * math.sqrt(1.0 - s * s) + math.asin(s)) / SQ3


def a_model(x):
    """Potential of a backbone mark of sign x in [1/2, 1] (NOTE.md, Section 5.5)."""
    if x >= S_M:
        return 2.0 / 7.0 + _P(x) - _P(S_M)
    return 2.0 / 7.0 - (_Q(S_M) - _Q(x))


def R_model(f):
    """Potential of a hosted mark of sign f < 1/2."""
    if f <= F_0:
        return 0.0
    return 4.0 * f * f - 2.0 * a_model(2.0 * f)


def phi_model(s):
    """Charge of a mark of sign s in the dual of Model 1."""
    return 2.0 * a_model(s) if s >= 0.5 else R_model(s)


# ------------------------------------------------------------------- words
def load_cyclic_word(name):
    with open(os.path.join(CYCLIC_DIR, name), encoding="utf-8") as handle:
        data = json.load(handle)
    return data["n"], data["order"]


def periodic_positions(sig, periods=3):
    """Left-justified positions of the periodic recursion over `periods` turns.

    X_k = max_{p<k} (X_p + s_p s_k).  All weights are <= 1, so a predecessor
    at distance >= 1 from the current candidate cannot improve it.
    """
    n = len(sig)
    total = periods * n
    X = [0.0] * total
    for k in range(1, total):
        sk = sig[k % n]
        best = -1.0
        p = k - 1
        while p >= 0:
            xp = X[p]
            if xp + 1.0 <= best:
                break
            reach = xp + sk * sig[p % n]
            if reach > best:
                best = reach
            p -= 1
        X[k] = best
    return X


def cyclic_span(sig):
    """Float circumference of a cyclic word and its positions in one period."""
    n = len(sig)
    X = periodic_positions(sig)
    L = X[2 * n] - X[n]
    spread = max(X[2 * n + k] - X[n + k] for k in range(n)) - min(
        X[2 * n + k] - X[n + k] for k in range(n))
    return L, [X[n + k] - X[n] for k in range(n)], spread


def line_span(sig):
    """Fixed-order span of a line word, recursion (2) of the limit note."""
    X = [0.0] * len(sig)
    for k in range(1, len(sig)):
        sk = sig[k]
        best = -1.0
        p = k - 1
        while p >= 0:
            xp = X[p]
            if xp + 1.0 <= best:
                break
            reach = xp + sk * sig[p]
            if reach > best:
                best = reach
            p -= 1
        X[k] = best
    return X[-1], X


def capacity(x, y):
    """Largest mark that fits for free between two touching marks x and y.

    A mark f between marks x and y (signs sqrt) needs
    sqrt(f) (sqrt(x) + sqrt(y)) <= sqrt(x y).
    """
    return x * y / (math.sqrt(x) + math.sqrt(y)) ** 2
