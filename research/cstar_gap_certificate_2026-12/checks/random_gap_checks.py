"""Seeded exact tests of inequality (G) for the potentials of a certificate.

Usage:  python -B checks/random_gap_checks.py CERTIFICATE.json [seed] [raise_nano]
        (defaults: seed 20261223, raise_nano 50)

Tests, not premises.  (G) says that for backbone signs x, y in [1/2, 1] and
hosted signs f_1, ..., f_m in (0, 1/2)

    span(x; f_1, ..., f_m; y) - a(x) - a(y) - R(f_1) - ... - R(f_m) >= 0.

Here the left side (the slack) is evaluated at rational signs with exact
rationals: the span by the recursion over all predecessors, a and R by
linear interpolation of the integers of the file.  The verifier is not
imported.  A negative slack would be a counterexample to what the verifier
accepted (criterion F7 of NOTE.md).

Families
  G1  random gaps with 0 to 6 hosted signs;
  G2  the capacity: equal flanks, the pairing l = 1 - 3h/4 of Model 1, the
      window, each with a hosted sign at the capacity and around it;
  G3  K on every pair of points of the half lattice of the grid of a (its
      nodes and its cell centres; float scan, then the 4000 smallest in
      exact rationals);
  G4  one hosted sign above the capacity, near (1, 1, 1/2) and at random;
  G5  two and three hosted signs with R > 0, at the corners of the domain
      and at random;
  G6  every gap of the certified cyclic word of 204800 labels
      (research/cstar_bracket_2026-12/upper/cert/cyclic_n204800.json, read
      only), with each sign sqrt(i/n) rounded down to a multiple of 2^-60.

Teeth: the same families are run again with a raised everywhere by
raise_nano * 1e-9.  The default 50 is half the margin of
cert/gap_n1600.json; for another file pass half its margin.  The raised
function violates (G), and the families must find it.
"""
import bisect
import heapq
import json
import math
import os
import random
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
WORD = os.path.normpath(os.path.join(HERE, "..", "..", "cstar_bracket_2026-12", "upper", "cert",
                                     "cyclic_n204800.json"))
HALF = Fr(1, 2)


class Potentials:
    def __init__(self, data, raise_a=Fr(0)):
        self.x = [Fr(v, data["QX"]) for v in data["x_nodes"]]
        self.av = [Fr(v, data["D"]) + raise_a for v in data["a"]]
        self.f = [Fr(0)] + [Fr(v, data["QF"]) for v in data["f_nodes"]]
        self.Rv = [Fr(0)] + [Fr(v, data["D"]) for v in data["R"]]
        self.first_positive = self.f[max(j for j, v in enumerate(self.Rv) if v == 0)]

    @staticmethod
    def _value(nodes, values, t):
        j = min(max(bisect.bisect_right(nodes, t) - 1, 0), len(nodes) - 2)
        return values[j] + (values[j + 1] - values[j]) * (t - nodes[j]) / (nodes[j + 1] - nodes[j])

    def a(self, s):
        assert HALF <= s <= 1
        return self._value(self.x, self.av, s)

    def R(self, s):
        assert 0 < s < HALF
        return self._value(self.f, self.Rv, s)


def span(signs):
    x = [Fr(0)]
    for k in range(1, len(signs)):
        x.append(max(x[j] + signs[j] * signs[k] for j in range(k)))
    return x[-1]


def slack(pot, x, hosted, y):
    return span([x] + list(hosted) + [y]) - pot.a(x) - pot.a(y) - sum(pot.R(f) for f in hosted)


def rand_fr(rng, lo, hi, den=10 ** 6):
    return lo + (hi - lo) * Fr(rng.randint(0, den), den)


def sqrt_down(value, bits=60):
    """Largest multiple of 2^-bits not above sqrt(value)."""
    value = Fr(value)
    return Fr(math.isqrt((value.numerator << (2 * bits)) // value.denominator), 1 << bits)


def below_half(f):
    return min(f, HALF - Fr(1, 10 ** 12))


class Family:
    def __init__(self, name):
        self.name, self.count, self.worst, self.negative = name, 0, None, 0

    def add(self, value):
        self.count += 1
        self.negative += value < 0
        if self.worst is None or value < self.worst:
            self.worst = value

    def line(self):
        return "%-66s %7d gaps, smallest slack %+.3e, negative %d" % (
            self.name, self.count, float(self.worst), self.negative)


def g1_random(pot, rng):
    fam = Family("G1  random gaps, 0 to 6 hosted signs")
    for _ in range(20000):
        m = rng.randint(0, 6)
        low = pot.f[1] if rng.random() < 0.7 else Fr(1, 100)     # f[1]: the first node of R
        hosted = [below_half(rand_fr(rng, low, HALF)) for _ in range(m)]
        fam.add(slack(pot, rand_fr(rng, HALF, Fr(1)), hosted, rand_fr(rng, HALF, Fr(1))))
    return fam


def around_capacity(pot, fam, x, y):
    cap = x * y / (x + y)
    fam.add(slack(pot, x, [], y))
    for num, den in ((1, 1), (999999, 10 ** 6), (1000001, 10 ** 6), (999, 1000), (1001, 1000),
                     (99, 100), (101, 100)):
        fam.add(slack(pot, x, [below_half(cap * Fr(num, den))], y))


def g2_capacity(pot, rng):
    fam = Family("G2  hosted sign at and around the capacity of tight pairs")
    for _ in range(1500):                                   # equal flanks
        t = sqrt_down(rand_fr(rng, Fr(4, 7), Fr(1)))
        around_capacity(pot, fam, t, t)
        d = rand_fr(rng, Fr(0), Fr(1, 200))
        if t - d >= HALF and t + d <= 1:
            around_capacity(pot, fam, t - d, t + d)
    for _ in range(1500):                                   # l = 1 - 3h/4
        h = rand_fr(rng, Fr(4, 7), Fr(1))
        around_capacity(pot, fam, sqrt_down(1 - Fr(3, 4) * h), sqrt_down(h))
    for _ in range(1500):                                   # the window
        around_capacity(pot, fam, sqrt_down(rand_fr(rng, Fr(1, 2), Fr(19, 25))),
                        sqrt_down(rand_fr(rng, Fr(1, 2), Fr(19, 25))))
    around_capacity(pot, fam, Fr(1), Fr(1))
    around_capacity(pot, fam, HALF, Fr(1))
    around_capacity(pot, fam, HALF, HALF)
    return fam


def g3_half_lattice(pot, keep=4000):
    fam = Family("G3  K on all pairs of nodes and cell centres (%d smallest, exact)" % keep)
    xs = sorted(pot.x + [(pot.x[i] + pot.x[i + 1]) / 2 for i in range(len(pot.x) - 1)])
    xf = [float(v) for v in xs]
    af = [float(pot.a(v)) for v in xs]
    ff, Rf = [float(v) for v in pot.f], [float(v) for v in pot.Rv]

    def scored():
        for i in range(len(xf)):
            xi, ai, j = xf[i], af[i], 0
            for k in range(i, len(xf)):
                th = xi * xf[k] / (xi + xf[k])
                while j + 2 < len(ff) and ff[j + 1] < th:
                    j += 1
                yield (xi * xf[k] - ai - af[k]
                       - (Rf[j] + (Rf[j + 1] - Rf[j]) * (th - ff[j]) / (ff[j + 1] - ff[j])), i, k)

    for _, i, k in heapq.nsmallest(keep, scored()):
        cap = xs[i] * xs[k] / (xs[i] + xs[k])
        fam.add(slack(pot, xs[i], [below_half(cap)], xs[k]))
    return fam, len(xs) * (len(xs) + 1) // 2


def g4_above_capacity(pot, rng):
    fam = Family("G4  one hosted sign above the capacity")
    for _ in range(4000):
        x, y = rand_fr(rng, HALF, Fr(1)), rand_fr(rng, HALF, Fr(1))
        cap = x * y / (x + y)
        fam.add(slack(pot, x, [below_half(rand_fr(rng, cap, HALF))], y))
    for _ in range(4000):                                   # near (1, 1, 1/2)
        e = Fr(rng.randint(0, 2000), 10 ** 5)
        x, y = 1 - e * Fr(rng.randint(0, 100), 100), 1 - e * Fr(rng.randint(0, 100), 100)
        cap = x * y / (x + y)
        fam.add(slack(pot, x, [below_half(rand_fr(rng, cap, HALF))], y))
        fam.add(slack(pot, x, [below_half(HALF)], y))
    for f in pot.f[1:-1:7]:                                 # at nodes of R
        for _ in range(3):
            x, y = rand_fr(rng, HALF, Fr(1)), rand_fr(rng, HALF, Fr(1))
            if x * y <= f * (x + y):
                fam.add(slack(pot, x, [f], y))
    return fam


def g5_several(pot, rng):
    fam = Family("G5  two and three hosted signs with R > 0")
    low = pot.first_positive
    edge = (low + Fr(1, 10 ** 9), (low + HALF) / 2, HALF - Fr(1, 10 ** 9))
    ends = (HALF, Fr(3, 4), Fr(1))
    for x in ends:
        for y in ends:
            for f in edge:
                for g in edge:
                    fam.add(slack(pot, x, [f, g], y))
                    for h in edge:
                        fam.add(slack(pot, x, [f, g, h], y))
    for _ in range(6000):
        hosted = [below_half(rand_fr(rng, low, HALF)) for _ in range(rng.randint(2, 3))]
        fam.add(slack(pot, rand_fr(rng, HALF, Fr(1)), hosted, rand_fr(rng, HALF, Fr(1))))
    return fam


def g6_certified_word(pot):
    fam = Family("G6  gaps of the certified cyclic word of 204800 labels")
    with open(WORD, encoding="utf-8") as handle:
        word = json.load(handle)
    n, order = word["n"], word["order"]
    signs = [sqrt_down(Fr(label, n)) for label in order]
    start = next(k for k, s in enumerate(signs) if s >= HALF)
    signs = signs[start:] + signs[:start + 1]               # cyclic: close on the first backbone sign
    gap = [signs[0]]
    longest = 0
    for s in signs[1:]:
        gap.append(s)
        if s >= HALF:
            longest = max(longest, len(gap) - 2)
            fam.add(slack(pot, gap[0], gap[1:-1], gap[-1]))
            gap = [s]
    return fam, longest


def run(pot, seed, with_word):
    rng = random.Random(seed)
    families = [g1_random(pot, rng), g2_capacity(pot, rng)]
    fam, pairs = g3_half_lattice(pot)
    families.append(fam)
    families += [g4_above_capacity(pot, rng), g5_several(pot, rng)]
    extra = "      (G3 scanned %d pairs in floats)" % pairs
    if with_word:
        fam, longest = g6_certified_word(pot)
        families.append(fam)
        extra += "\n      (G6: at most %d hosted signs in a gap)" % longest
    return families, extra


def main(argv):
    if len(argv) < 2:
        print("usage: random_gap_checks.py CERTIFICATE.json [seed] [raise_nano]")
        return 2
    seed = int(argv[2]) if len(argv) > 2 else 20261223
    raise_nano = int(argv[3]) if len(argv) > 3 else 50
    with open(argv[1], encoding="utf-8") as handle:
        data = json.load(handle)
    print("certificate %s, seed = %d" % (os.path.basename(argv[1]), seed))
    families, extra = run(Potentials(data), seed, True)
    for fam in families:
        print(fam.line())
    print(extra)
    failures = sum(fam.negative for fam in families)
    print("teeth: a raised everywhere by %de-9 (this violates (G))" % raise_nano)
    tampered, _ = run(Potentials(data, Fr(raise_nano, 10 ** 9)), seed, True)
    found = 0
    for fam in tampered:
        print("  " + fam.line())
        found += fam.negative
    if failures:
        print("FAILED: %d gaps with negative slack on the certificate" % failures)
        return 1
    if not found:
        print("FAILED: the families do not detect the raised potential")
        return 1
    print("ALL PASSED: no negative slack on the certificate; %d negative on the raised copy" % found)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
