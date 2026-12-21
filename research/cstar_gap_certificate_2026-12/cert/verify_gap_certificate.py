"""Independent exact verifier for a gap-duality lower certificate of C_*.

Standard library only; run as  python -I -S verify_gap_certificate.py FILE.
It shares no code with the generator and trusts nothing in the file except
the integers it reads.  Every test is a sign test on integers.

What is proved when this program prints PASS (NOTE.md, Sections 2 to 4):

    C_* >= D(a, R) / pi >= claim,
    D(a, R) = int_{1/2}^{1} 2 a(x) 2x dx + int_0^{1/2} R(f) 2f df,

for the two continuous piecewise-linear functions stored in the file:

    a on [1/2, 1],   a(X_i / QX) = A_i / D,
    R on (0, 1/2],   R(F_j / QF) = R_j / D,  R = 0 on (0, F_0 / QF].

The premise of Proposition G is inequality (G): for all signs x, y in
[1/2, 1], every m >= 0 and all signs f_1, ..., f_m in (0, 1/2),

    span(x; f_1, ..., f_m; y) >= a(x) + a(y) + R(f_1) + ... + R(f_m).

How (G) is checked (the lemmas are in NOTE.md, Section 3)

  V3  K(x, y) = x y - a(x) - a(y) - R(x y/(x + y)) >= 0 on [1/2, 1]^2.
      On a box inside one cell of the grid of a, and for each cell j of R
      that the capacity theta = x y/(x + y) can reach on the box,

          L_j = x y - a(x) - a(y) - R_j - r_j (T(x, y) - f_j),
          T(x, y) = (q^2 x + p^2 y)/(p + q)^2 >= theta(x, y)   (p, q > 0),

      is below K where theta lies in cell j (r_j >= 0 is the slope of R
      there) and is affine in x and in y, so its minimum over the box is at
      a corner.  The box passes if L_j >= 0 at its 4 corners for every such
      j; otherwise it is cut into 4, up to max_depth.  (p, q) is the centre
      of the box.  Lemma K.
  V4  f_j (x_i + x_k) - a_i - a_k - R_j >= 0 at every node f_j of R and all
      nodes x_i, x_k of a with x_i x_k/(x_i + x_k) <= f_j.  With V3 this
      gives  f (x + y) >= a(x) + a(y) + R(f)  for every hosted sign f above
      the capacity of (x, y).  Lemma V.
  V5  S_int >= 0 and S_int >= 2 D_end, where, over the nodes f, g of R from
      the last one with R = 0 on, and over the nodes x of a,
          D_end = max [ a(x) + R(f)/2 - x f ],
          S_int = min [ f g - (R(f) + R(g))/2 ].
      This gives (G) for two or more hosted signs with R > 0.  Lemma M.
  V2  R_0 = 0 and R nondecreasing: used by V3 (r_j >= 0), by the passage
      from K to one hosted sign below the capacity, and to drop hosted signs
      with R = 0.

Checks
  V1  schema, types, sizes
  V2  grids:  X_0/QX = 1/2 < ... < X_N/QX = 1;  0 < F_0 < ... < F_M = QF/2;
      R_0 = 0 <= R_1 <= ... <= R_M
  V3  K >= 0 on every cell pair i <= k (K is symmetric)
  V4  one hosted sign above the capacity, at the nodes
  V5  two or more hosted signs
  V6  the exact value D(a, R) and  claim * pi_upper <= D(a, R)
  V7  claim > 0.140859570128, the certified lower endpoint of the ledger
"""
import json
import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import accumulate

SCHEMA = "ringmin-cstar-gap-v1"
MAX_DEPTH_ALLOWED = 12
OLD_LOWER = Fraction(140859570128, 10 ** 12)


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


def int_list(value, length=None):
    return (type(value) is list and all(is_int(v) for v in value)
            and (length is None or len(value) == length))


def load(path):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            require(key not in obj, "duplicate key " + key)
            obj[key] = value
        return obj
    with open(path, encoding="utf-8") as handle:
        return json.load(handle, object_pairs_hook=unique)


def verify(data, progress=None):
    # V1
    require(type(data) is dict and data.get("schema") == SCHEMA, "unknown schema")
    QX, QF, D, depth = (data.get(key) for key in ("QX", "QF", "D", "max_depth"))
    require(is_int(QX) and QX > 0, "invalid QX")
    require(is_int(QF) and QF > 0, "invalid QF")
    require(is_int(D) and D > 0, "invalid D")
    require(is_int(depth) and 0 <= depth <= MAX_DEPTH_ALLOWED, "invalid max_depth")
    X, A, F, R = (data.get(key) for key in ("x_nodes", "a", "f_nodes", "R"))
    require(int_list(X) and len(X) >= 2, "x_nodes must be at least 2 integers")
    require(int_list(A, len(X)), "a must be one integer per node of x_nodes")
    require(int_list(F) and len(F) >= 2, "f_nodes must be at least 2 integers")
    require(int_list(R, len(F)), "R must be one integer per node of f_nodes")
    claim = data.get("claim")
    require(int_list(claim, 2) and claim[0] > 0 and claim[1] > 0,
            "claim must be [numerator, denominator]")
    claim = Fraction(claim[0], claim[1])
    N, M = len(X) - 1, len(F) - 1

    # V2
    require(2 * X[0] == QX, "the first node of a must be 1/2")
    require(X[N] == QX, "the last node of a must be 1")
    require(all(X[i] < X[i + 1] for i in range(N)), "x_nodes must increase strictly")
    require(F[0] > 0, "the first node of R must be positive")
    require(2 * F[M] == QF, "the last node of R must be 1/2")
    require(all(F[j] < F[j + 1] for j in range(M)), "f_nodes must increase strictly")
    require(R[0] == 0, "R must vanish at its first node")
    require(all(R[j] <= R[j + 1] for j in range(M)), "R must be nondecreasing")

    # V3.  R extended by zero, to locate a capacity in a cell of R:
    # nodes 0 = FE_0 < FE_1 = F_0 < ..., values RE_0 = RE_1 = 0.
    FE = [0] + F
    RE = [0] + R
    n = 1 << depth
    QXn = QX * n
    QX2 = QX * QX
    stats = {"cells": 0, "split": 0, "boxes": 0, "deepest": 0}

    def cell_pair(i, k):
        X0, X1, A0, A1 = X[i], X[i + 1], A[i], A[i + 1]
        Y0, Y1, B0, B1 = X[k], X[k + 1], A[k], A[k + 1]

        def box(al0, al1, be0, be1, level):
            """x = xn/(QX n), a(x) = an/(D n) at the two ends al0, al1; same for y."""
            stats["boxes"] += 1
            if level > stats["deepest"]:
                stats["deepest"] = level
            xn = (X0 * (n - al0) + X1 * al0, X0 * (n - al1) + X1 * al1)
            an = (A0 * (n - al0) + A1 * al0, A0 * (n - al1) + A1 * al1)
            yn = (Y0 * (n - be0) + Y1 * be0, Y0 * (n - be1) + Y1 * be1)
            bn = (B0 * (n - be0) + B1 * be0, B0 * (n - be1) + B1 * be1)
            # theta QF lies between lo_num/lo_den and hi_num/hi_den on the box
            lo_num, lo_den = QF * xn[0] * yn[0], (xn[0] + yn[0]) * QXn
            hi_num, hi_den = QF * xn[1] * yn[1], (xn[1] + yn[1]) * QXn
            j_lo = bisect_right(FE, lo_num // lo_den) - 1
            j_hi = bisect_left(FE, -(-hi_num // hi_den))
            p, q = xn[0] + xn[1], yn[0] + yn[1]
            pp, qq, pq2 = p * p, q * q, (p + q) ** 2
            for j in range(j_lo, j_hi):
                dF, dR = FE[j + 1] - FE[j], RE[j + 1] - RE[j]
                c1 = D * dF * pq2
                c2 = QX2 * n * dF * pq2
                c3 = (RE[j] * dF - dR * FE[j]) * QX2 * n * n * pq2
                c4 = dR * QF * QXn
                # L_j times the positive number D dF QX^2 n^2 (p + q)^2
                if (xn[0] * yn[0] * c1 - (an[0] + bn[0]) * c2 - c3 - c4 * (qq * xn[0] + pp * yn[0]) < 0
                        or xn[0] * yn[1] * c1 - (an[0] + bn[1]) * c2 - c3 - c4 * (qq * xn[0] + pp * yn[1]) < 0
                        or xn[1] * yn[0] * c1 - (an[1] + bn[0]) * c2 - c3 - c4 * (qq * xn[1] + pp * yn[0]) < 0
                        or xn[1] * yn[1] * c1 - (an[1] + bn[1]) * c2 - c3 - c4 * (qq * xn[1] + pp * yn[1]) < 0):
                    break
            else:
                return True
            if al1 - al0 == 1:
                return False
            am, bm = (al0 + al1) // 2, (be0 + be1) // 2
            return (box(al0, am, be0, bm, level + 1) and box(al0, am, bm, be1, level + 1)
                    and box(am, al1, be0, bm, level + 1) and box(am, al1, bm, be1, level + 1))

        before = stats["boxes"]
        passed = box(0, n, 0, n, 0)
        stats["cells"] += 1
        if stats["boxes"] - before > 1:
            stats["split"] += 1
        return passed

    for i in range(N):
        for k in range(i, N):
            if not cell_pair(i, k):
                raise ValueError("K >= 0 not established on cell (%d,%d)" % (i, k))
        if progress is not None:
            progress(i + 1, N)

    # V4: for the node j of R and the nodes i, k of a, in units 1/(D QF QX),
    #     W = F_j (X_i + X_k) D - (A_i + A_k) QF QX - R_j QF QX = w_i + w_k - rhs.
    # For fixed i the admissible k (capacity <= f_j) are an initial segment,
    # which shrinks as i grows.
    QFX = QF * QX
    triples = 0
    for j in range(M + 1):
        Fj, rhs = F[j], R[j] * QFX
        w = [Fj * X[i] * D - A[i] * QFX for i in range(N + 1)]
        prefix = list(accumulate(w, min))
        k = N
        for i in range(N + 1):
            Xi = X[i]
            while k >= 0 and Xi * X[k] * QF > Fj * (Xi + X[k]) * QX:
                k -= 1
            if k < 0:
                break
            triples += k + 1
            if w[i] + prefix[k] < rhs:
                raise ValueError("a hosted sign above the capacity violates (G): "
                                 "node %d of R, node %d of a" % (j, i))

    # V5: over the nodes j >= j0 of R, j0 the last node with R = 0
    j0 = max(j for j in range(M + 1) if R[j] == 0)
    # D_end in units 1/(2 D QX QF), S_int in units 1/(2 D QF^2)
    d_end = max(2 * A[i] * QFX + Rj * QFX - 2 * X[i] * Fj * D
                for Fj, Rj in zip(F[j0:], R[j0:]) for i in range(N + 1))
    QF2 = QF * QF
    s_int = min(2 * F[j] * F[l] * D - (R[j] + R[l]) * QF2
                for j in range(j0, M + 1) for l in range(j, M + 1))
    require(s_int >= 0, "S_int is negative")
    require(s_int * QX >= 2 * d_end * QF, "S_int < 2 D_end")

    # V6
    total = Fraction(0)
    for nodes, values, scale, weight in ((X, A, QX, 2), (F, R, QF, 1)):
        for e in range(len(nodes) - 1):
            lo, hi = Fraction(nodes[e], scale), Fraction(nodes[e + 1], scale)
            v0, v1 = Fraction(values[e], D), Fraction(values[e + 1], D)
            total += weight * (hi - lo) * (v0 * (2 * lo + hi) + v1 * (lo + 2 * hi)) / 3
    up = pi_upper()
    require(claim * up <= total, "claim exceeds the certified value")
    # V7
    require(claim > OLD_LOWER,
            "claim does not exceed the certified lower endpoint " + decimal_floor(OLD_LOWER, 12))
    return {"N": N, "M": M, "depth": depth, "stats": stats, "triples": triples,
            "first_positive": Fraction(F[j0], QF),
            "D_end": Fraction(d_end, 2 * D * QX * QF), "S_int": Fraction(s_int, 2 * D * QF2),
            "D": total, "bound": total / up, "claim": claim}


def decimal_floor(x, digits):
    scaled = x.numerator * 10 ** digits // x.denominator
    sign = "-" if scaled < 0 else ""
    text = str(abs(scaled)).rjust(digits + 1, "0")
    return sign + text[:-digits] + "." + text[-digits:]


def main(argv):
    quiet = "--quiet" in argv
    files = [a for a in argv[1:] if not a.startswith("--")]
    if not files:
        print("usage: verify_gap_certificate.py [--quiet] FILE...")
        return 2

    def progress(done, total):
        if done % 100 == 0 and done < total:
            print("  ... rows %d of %d" % (done, total), file=sys.stderr, flush=True)

    failed = False
    for path in files:
        try:
            out = verify(load(path), progress=None if quiet else progress)
        except (ValueError, OSError, KeyError, TypeError, IndexError) as error:
            print("FAIL %s: %s" % (path, error))
            failed = True
            continue
        st = out["stats"]
        print("PASS %s" % path)
        print("  a: %d cells on [1/2, 1];  R: %d cells, R > 0 above the sign %s;  max_depth = %d"
              % (out["N"], out["M"], decimal_floor(out["first_positive"], 6), out["depth"]))
        print("  V3  K >= 0: cell pairs %d, of which subdivided %d; boxes %d, deepest level %d"
              % (st["cells"], st["split"], st["boxes"], st["deepest"]))
        print("  V4  one hosted sign above the capacity: %d node triples" % out["triples"])
        print("  V5  two or more hosted signs: D_end = %s, S_int = %s (rounded down), "
              "S_int >= max(0, 2 D_end)"
              % (decimal_floor(out["D_end"], 9), decimal_floor(out["S_int"], 9)))
        print("  D(a, R)                      >= %s" % decimal_floor(out["D"], 15))
        print("  D(a, R) / pi_upper           >= %s" % decimal_floor(out["bound"], 15))
        print("  claim (lower bound on C_*)    = %s" % decimal_floor(out["claim"], 15))
        print("  claim - %s        = %s"
              % (decimal_floor(OLD_LOWER, 12), decimal_floor(out["claim"] - OLD_LOWER, 15)))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
