"""Independent exact verifier for a second-neighbour lower certificate of C_*.

Standard library only; run as  python -I -S verify_m2_certificate.py FILE.
It shares no code with the generator and trusts nothing in the file except
the integers it reads.

What is proved when this program prints PASS (see NOTE.md, Theorem 5 and
Lemma 6):

    C_* >= (1/pi) * int_{s0}^{1} 2 s phi(s) ds  >=  claim,

for the continuous piecewise-linear phi stored in the file.  The premise is
the inequality

    (D)  max(s u, t u - s t) + h(s,u) - h(t,s) >= phi(u)
         for all t, s, u in [s0, 1],

with h continuous piecewise bilinear on the same grid of signs.

How (D) is checked.  On a box B (a grid cell, or a dyadic sub-box of one)
    P0 = s u       + h(s,u) - h(t,s) - phi(u),
    P1 = t u - s t + h(s,u) - h(t,s) - phi(u)
are affine in each of t, s, u separately, so each attains its minimum over B
at one of the 8 corners.  Since max(su, tu - st) dominates both su and
tu - st, (D) holds on B as soon as P0 >= 0 at the 8 corners, or P1 >= 0 at
the 8 corners.  If neither holds, B is cut into 8 halves, up to max_depth.
All tests are sign tests on integers.

Checks
  V1  schema, types, sizes
  V2  grid: 0 < N_0 < N_1 < ... < N_k = Q   (sign sigma_j = N_j / Q)
  V3  (D) on every one of the k^3 cells
  V4  exact integral J = int 2 s phi ds and  claim * pi_upper <= J
  V5  claim > 0.1405794689  (= C_term + eta_width rounded up, plus 1e-5)
"""
import json
import sys
from fractions import Fraction

SCHEMA = "ringmin-cstar-m2-v1"
MAX_DEPTH_ALLOWED = 6
# C_term + eta_width < 0.14056946887766098063392 (knowledge ledger), so
# 0.1405694689 + 1e-5 is above "C_term + eta_width + 1e-5".
THRESHOLD = Fraction(1405794689, 10**10)
OLD_LOWER = Fraction(1405694688, 10**10)


def require(cond, reason):
    if not cond:
        raise ValueError(reason)


def pi_upper():
    """Rational upper bound for pi from Machin's formula.

    atan(x) = x - x^3/3 + x^5/5 - ...: a partial sum ending with a positive
    term is an upper bound, one ending with a negative term a lower bound.
    """
    def partial(q, terms):
        return sum(Fraction((-1) ** j, (2 * j + 1) * q ** (2 * j + 1))
                   for j in range(terms))
    upper_atan5 = partial(5, 31)        # last term j = 30, positive
    lower_atan239 = partial(239, 12)    # last term j = 11, negative
    return 16 * upper_atan5 - 4 * lower_atan239


def is_int(x):
    return type(x) is int


def load(path):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            require(key not in obj, "duplicate key " + key)
            obj[key] = value
        return obj
    with open(path, encoding="utf-8") as handle:
        return json.load(handle, object_pairs_hook=unique)


def verify(data, paranoid=False):
    # V1
    require(type(data) is dict and data.get("schema") == SCHEMA, "unknown schema")
    k, Q, D, depth = (data.get(key) for key in ("k", "Q", "D", "max_depth"))
    require(is_int(k) and k >= 1, "invalid k")
    require(is_int(Q) and Q > 0, "invalid Q")
    require(is_int(D) and D > 0, "invalid D")
    require(is_int(depth) and 0 <= depth <= MAX_DEPTH_ALLOWED, "invalid max_depth")
    N = data.get("nodes")
    PHI = data.get("phi")
    H = data.get("h")
    m = k + 1
    require(type(N) is list and len(N) == m and all(is_int(v) for v in N),
            "nodes must be k+1 integers")
    require(type(PHI) is list and len(PHI) == m and all(is_int(v) for v in PHI),
            "phi must be k+1 integers")
    require(type(H) is list and len(H) == m, "h must have k+1 rows")
    for row in H:
        require(type(row) is list and len(row) == m and all(is_int(v) for v in row),
                "each row of h must be k+1 integers")
    claim = data.get("claim")
    require(type(claim) is list and len(claim) == 2 and all(is_int(v) for v in claim)
            and claim[0] > 0 and claim[1] > 0, "claim must be [numerator, denominator]")
    claim = Fraction(claim[0], claim[1])

    # V2
    require(N[0] > 0, "s0 must be positive")
    require(all(N[j] < N[j + 1] for j in range(k)), "nodes must increase strictly")
    require(N[k] == Q, "the last node must be 1")

    # V3
    n = 1 << depth
    Q2 = Q * Q
    stats = {"cells": 0, "fast": 0, "p0": 0, "p1": 0, "split": 0,
             "boxes": 0, "deepest": 0}

    def general_cell(I, J, L):
        """Recursive corner test on the cell [N_I,N_I+1]x[N_J,..]x[N_L,..]."""
        NI0, NI1 = N[I], N[I + 1]
        NJ0, NJ1 = N[J], N[J + 1]
        NL0, NL1 = N[L], N[L + 1]
        hts00, hts01, hts10, hts11 = H[I][J], H[I][J + 1], H[I + 1][J], H[I + 1][J + 1]
        hsu00, hsu01, hsu10, hsu11 = H[J][L], H[J][L + 1], H[J + 1][L], H[J + 1][L + 1]
        f0, f1 = PHI[L], PHI[L + 1]
        cache = {}

        def values(a, b, c):
            key = (a, b, c)
            got = cache.get(key)
            if got is None:
                na, nb, nc = n - a, n - b, n - c
                T = NI0 * na + NI1 * a
                S = NJ0 * nb + NJ1 * b
                U = NL0 * nc + NL1 * c
                hsu = hsu00 * nb * nc + hsu01 * nb * c + hsu10 * b * nc + hsu11 * b * c
                hts = hts00 * na * nb + hts01 * na * b + hts10 * a * nb + hts11 * a * b
                common = Q2 * (hsu - hts) - Q2 * n * (f0 * nc + f1 * c)
                got = (S * U * D + common, T * (U - S) * D + common)
                cache[key] = got
            return got

        def box(a0, a1, b0, b1, c0, c1, level):
            stats["boxes"] += 1
            if level > stats["deepest"]:
                stats["deepest"] = level
            ok0 = ok1 = True
            for a in (a0, a1):
                for b in (b0, b1):
                    for c in (c0, c1):
                        p0, p1 = values(a, b, c)
                        if p0 < 0:
                            ok0 = False
                        if p1 < 0:
                            ok1 = False
            if ok0:
                return 0
            if ok1:
                return 1
            if a1 - a0 == 1:
                return -1
            am, bm, cm = (a0 + a1) // 2, (b0 + b1) // 2, (c0 + c1) // 2
            for (x0, x1) in ((a0, am), (am, a1)):
                for (y0, y1) in ((b0, bm), (bm, b1)):
                    for (z0, z1) in ((c0, cm), (cm, c1)):
                        if box(x0, x1, y0, y1, z0, z1, level + 1) < 0:
                            return -1
            return 2

        return box(0, n, 0, n, 0, n, 0)

    # c[j][l] = N_j N_l D + Q^2 (h[j][l] - phi[l]);  P0 at node (i,j,l) is
    # c[j][l] - Q^2 h[i][j]  (scale D Q^2).
    pairmax = [[max(H[I][j], H[I + 1][j]) * Q2 for I in range(k)] for j in range(m)]
    colmax = [max(col) for col in pairmax]
    for J in range(k):
        NJ, NJ1 = N[J], N[J + 1]
        HJ, HJ1 = H[J], H[J + 1]
        pmJ, pmJ1 = pairmax[J], pairmax[J + 1]
        cmJ, cmJ1 = colmax[J], colmax[J + 1]
        for L in range(k):
            thr0 = min(NJ * N[L] * D + Q2 * (HJ[L] - PHI[L]),
                       NJ * N[L + 1] * D + Q2 * (HJ[L + 1] - PHI[L + 1]))
            thr1 = min(NJ1 * N[L] * D + Q2 * (HJ1[L] - PHI[L]),
                       NJ1 * N[L + 1] * D + Q2 * (HJ1[L + 1] - PHI[L + 1]))
            stats["cells"] += k
            if not paranoid and cmJ <= thr0 and cmJ1 <= thr1:
                stats["fast"] += k
                continue
            for I in range(k):
                if not paranoid and pmJ[I] <= thr0 and pmJ1[I] <= thr1:
                    stats["fast"] += 1
                    continue
                result = general_cell(I, J, L)
                require(result >= 0,
                        "inequality (D) not established on cell (%d,%d,%d)" % (I, J, L))
                if result == 0:
                    stats["p0"] += 1
                elif result == 1:
                    stats["p1"] += 1
                else:
                    stats["split"] += 1

    # V4
    total = Fraction(0)
    for e in range(k):
        a, b = Fraction(N[e], Q), Fraction(N[e + 1], Q)
        fa, fb = Fraction(PHI[e], D), Fraction(PHI[e + 1], D)
        total += (b - a) * (fa * (2 * a + b) + fb * (a + 2 * b)) / 3
    up = pi_upper()
    require(claim * up <= total, "claim exceeds the certified value")
    # V5
    require(claim > THRESHOLD, "claim does not exceed C_term + eta_width + 1e-5")
    return {"k": k, "s0": Fraction(N[0], Q), "depth": depth, "stats": stats,
            "J": total, "bound": total / up, "claim": claim}


def decimal_floor(x, digits):
    scaled = x.numerator * 10 ** digits // x.denominator
    text = str(scaled).rjust(digits + 1, "0")
    return text[:-digits] + "." + text[-digits:]


def main(argv):
    paranoid = "--paranoid" in argv
    files = [a for a in argv[1:] if not a.startswith("--")]
    if not files:
        print("usage: verify_m2_certificate.py [--paranoid] FILE...")
        return 2
    failed = False
    for path in files:
        try:
            out = verify(load(path), paranoid=paranoid)
        except (ValueError, OSError, KeyError, TypeError, IndexError) as error:
            print("FAIL %s: %s" % (path, error))
            failed = True
            continue
        st = out["stats"]
        print("PASS %s" % path)
        print("  s0 = %s, k = %d, max_depth = %d" % (out["s0"], out["k"], out["depth"]))
        print("  cells %d = fast-P0 %d + P0 %d + P1 %d + subdivided %d; "
              "boxes %d, deepest level %d"
              % (st["cells"], st["fast"], st["p0"], st["p1"], st["split"],
                 st["boxes"], st["deepest"]))
        print("  J = int 2 s phi ds          >= %s" % decimal_floor(out["J"], 15))
        print("  J / pi_upper                >= %s" % decimal_floor(out["bound"], 15))
        print("  claim (lower bound on C_*)   = %s" % decimal_floor(out["claim"], 15))
        print("  claim - 0.1405694688         = %s"
              % decimal_floor(out["claim"] - OLD_LOWER, 15))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
