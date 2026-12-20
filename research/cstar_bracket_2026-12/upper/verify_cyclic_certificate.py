"""Independent exact verifier for a cyclic upper certificate of C_* or C_2.

Standard library only; run as  python -I -S verify_cyclic_certificate.py FILE.
It shares no code with the search and trusts nothing in the file except the
integers it reads.

What is proved when this program prints PASS (NOTE.md, Theorem U):

    C_p <= L / (pi * n * D) <= claim,      p = power in {1, 2},  C_1 = C_*.

The file holds a cyclic word: a cyclic order of the labels 1..n.  The label
i stands for the mark a_i = (i/n)^p.  The premise of Theorem U is a
placement of the n marks on a circle of circumference B = L/D, label i at
x_i = P_i/D, with

    (C)  min(|x_i - x_j|, B - |x_i - x_j|) >= sqrt(a_i a_j)
         for all labels i != j,   and   B >= 1,

where sqrt(a_i a_j) = sqrt(i j)/n for p = 1 and i j / n^2 for p = 2.

The program first BUILDS integers (P, L), then PROVES (C) for them.

Building (build_placement).  With D = n * scale and the integer weights
W(i,j) = ceil(scale * sqrt(i j)) for p = 1, ceil(scale * i j / n) for p = 2,
it runs X_k = max_{p<k} (X_p + W) along three periods of the word, takes the
coordinates of the second period and L = the largest growth from the second
period to the third.  Nothing about this step is assumed below: any integers
would do.

Proving (check_placement).
  V3  0 <= P_0 < P_1 < ... < P_{n-1} < L (coordinates in the stored cyclic
      order) and L >= D
  V4  (C) for every unordered pair, as the integer test on both arcs
          p = 1:   n^2 * arc^2 >= i * j * D^2
          p = 2:   n^2 * arc   >= i * j * D
V4 in the default mode.  Because the coordinates increase along the stored
order and i*j <= n^2, an arc of length >= D (that is, >= 1) passes the test
without being examined.  For a fixed point k the forward arcs to the
following points increase, so the points whose forward arc is < D form a
block starting right after k; the backward arcs L - (P_l - P_k) increase in
k and grow as l decreases, so they are < D only for l in a block at the end
and k in a block at the start.  The default mode examines exactly these
arcs.  --all-pairs examines both arcs of all n(n-1)/2 pairs and must give
the same verdict.

Other checks
  V1  schema, integer types, sizes, power in {1, 2}
  V2  `order` is a permutation of 1..n
  V5  L * claim_den * pi_den <= claim_num * D * n * pi_num for a rational
      lower bound pi_num/pi_den of pi  (so L/(pi n D) <= claim)
"""
import json
import sys
from fractions import Fraction
from math import isqrt

SCHEMA = "ringmin-cstar-cyclic-v1"
MAX_SCALE = 10 ** 18
NAME = {1: "C_*", 2: "C_2"}
OLD_UPPER = {1: Fraction(140958576058, 10**12), 2: Fraction(88581212993, 10**12)}


def require(cond, reason):
    if not cond:
        raise ValueError(reason)


def pi_lower():
    """Rational lower bound for pi from Machin's formula.

    pi = 16 atan(1/5) - 4 atan(1/239), atan(x) = x - x^3/3 + x^5/5 - ...
    A partial sum ending with a negative term is a lower bound of atan, one
    ending with a positive term an upper bound.
    """
    def partial(q, terms):
        return sum(Fraction((-1) ** j, (2 * j + 1) * q ** (2 * j + 1))
                   for j in range(terms))
    lower_atan5 = partial(5, 32)        # last term j = 31, negative
    upper_atan239 = partial(239, 11)    # last term j = 10, positive
    return 16 * lower_atan5 - 4 * upper_atan239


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


def build_placement(n, scale, order, power=1):
    """Candidate integers (D, L, P) for the cyclic word; not trusted."""
    D = n * scale
    scale2 = scale * scale
    if power == 1:
        def reach_from(xp, i, j):
            return xp + 1 + isqrt(i * j * scale2 - 1)
    else:
        def reach_from(xp, i, j):
            return xp - (-i * j * scale // n)
    total = 3 * n
    X = [0] * total
    for k in range(1, total):
        label = order[k % n]
        best = 0
        p = k - 1
        while p >= 0:
            xp = X[p]
            if xp + D <= best:
                break
            reach = reach_from(xp, label, order[p % n])
            if reach > best:
                best = reach
            p -= 1
        X[k] = best
    base = X[n]
    P = [X[n + k] - base for k in range(n)]
    L = max(X[2 * n + k] - X[n + k] for k in range(n))
    return D, L, P


def check_placement(n, D, L, order, P, all_pairs=False, power=1):
    """V3 and V4: proves (C) for the integers given, or raises ValueError."""
    require(power in (1, 2), "invalid power")
    require(len(order) == n and len(P) == n, "wrong number of points")
    # V3
    require(P[0] >= 0, "negative coordinate")
    require(all(P[k] < P[k + 1] for k in range(n - 1)), "coordinates must increase strictly")
    require(P[n - 1] < L, "coordinate outside the circle")
    require(L >= D, "circumference below 1")
    # V4
    n2 = n * n
    if power == 1:
        unit = D * D

        def lhs(arc):
            return n2 * arc * arc
    else:
        unit = D

        def lhs(arc):
            return n2 * arc
    examined = 0
    if all_pairs:
        for k in range(n):
            ik, pk = order[k], P[k]
            for l in range(k + 1, n):
                arc = P[l] - pk
                need = ik * order[l] * unit
                examined += 2
                require(lhs(arc) >= need,
                        "short forward arc between labels %d and %d" % (ik, order[l]))
                back = L - arc
                require(lhs(back) >= need,
                        "short backward arc between labels %d and %d" % (ik, order[l]))
    else:
        for k in range(n):
            ik, pk = order[k], P[k]
            l = k + 1
            while l < n:
                arc = P[l] - pk
                if arc >= D:
                    break
                examined += 1
                require(lhs(arc) >= ik * order[l] * unit,
                        "short forward arc between labels %d and %d" % (ik, order[l]))
                l += 1
        for k in range(n):
            if L - P[n - 1] + P[k] >= D:
                break
            ik, pk = order[k], P[k]
            l = n - 1
            while l > k:
                back = L - P[l] + pk
                if back >= D:
                    break
                examined += 1
                require(lhs(back) >= ik * order[l] * unit,
                        "short backward arc between labels %d and %d" % (ik, order[l]))
                l -= 1
    return examined


def verify(data, all_pairs=False):
    # V1
    require(type(data) is dict and data.get("schema") == SCHEMA, "unknown schema")
    n, scale = data.get("n"), data.get("scale")
    require(is_int(n) and n >= 2, "invalid n")
    require(is_int(scale) and 1 <= scale <= MAX_SCALE, "invalid scale")
    power = data.get("power")
    require(is_int(power) and power in (1, 2), "invalid power")
    order = data.get("order")
    require(type(order) is list and len(order) == n and all(is_int(v) for v in order),
            "order must be n integers")
    claim = data.get("claim")
    require(type(claim) is list and len(claim) == 2 and all(is_int(v) for v in claim)
            and claim[0] > 0 and claim[1] > 0, "claim must be [numerator, denominator]")
    # V2
    seen = [False] * (n + 1)
    for label in order:
        require(1 <= label <= n and not seen[label], "order is not a permutation of 1..n")
        seen[label] = True
    # build, then V3 and V4
    D, L, P = build_placement(n, scale, order, power)
    examined = check_placement(n, D, L, order, P, all_pairs=all_pairs, power=power)
    # V5
    low = pi_lower()
    require(L * claim[1] * low.denominator <= claim[0] * D * n * low.numerator,
            "claim is below the certified value")
    return {"n": n, "power": power, "D": D, "L": L, "examined": examined,
            "bound": Fraction(L, D * n) / low, "claim": Fraction(claim[0], claim[1])}


def decimal_ceil(x, digits):
    scaled = -((-x.numerator * 10 ** digits) // x.denominator)
    text = str(scaled).rjust(digits + 1, "0")
    return text[:-digits] + "." + text[-digits:]


def main(argv):
    all_pairs = "--all-pairs" in argv
    files = [a for a in argv[1:] if not a.startswith("--")]
    if not files:
        print("usage: verify_cyclic_certificate.py [--all-pairs] FILE...")
        return 2
    failed = False
    for path in files:
        try:
            out = verify(load(path), all_pairs=all_pairs)
        except (ValueError, OSError, KeyError, TypeError, IndexError) as error:
            print("FAIL %s: %s" % (path, error))
            failed = True
            continue
        print("PASS %s" % path)
        old = OLD_UPPER[out["power"]]
        print("  n = %d, power = %d, circumference L/D <= %s, arcs examined %d (%s)"
              % (out["n"], out["power"], decimal_ceil(Fraction(out["L"], out["D"]), 9),
                 out["examined"], "all pairs" if all_pairs else "arcs below 1 only"))
        print("  L / (pi_lower n D)           <= %s" % decimal_ceil(out["bound"], 15))
        print("  claim (upper bound on %s)    = %s"
              % (NAME[out["power"]], decimal_ceil(out["claim"], 15)))
        print("  %s - claim        = %s"
              % (decimal_ceil(old, 12), decimal_ceil(old - out["claim"], 15)))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
