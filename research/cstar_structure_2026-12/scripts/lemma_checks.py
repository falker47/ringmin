"""Randomised tests of the lemmas of NOTE.md Sections 2 and 5.4 (tests, not premises).

Usage:  python -B lemma_checks.py [seed]        (default seed 20261221)

T1  Lemma S (separators), exact rationals.  For random words whose signs are
    rationals in (0, 1], the positions given by recursion (2) of the limit
    note over ALL predecessors equal the positions obtained gap by gap: the
    position of a backbone point (sign >= 1/2) is the position of the
    previous backbone point plus the span of the word
    (previous backbone sign, hosted signs in between, this sign) alone.
T2  Gap spans, exact rationals.  One hosted sign f between x and y:
    max(x y, f (x + y)).  Two hosted signs f, g in this order:
    max(x y, f (x + y), g (x + y), x f + f g + g y).
T3  Capacity, floats.  c(x, y) = x y / (sqrt x + sqrt y)^2 is increasing in
    both arguments and c(x, y) >= min(x, y)/4.
T4  The inequality of Proposition S, step (b):
    c(16 + 4u/3, 16 - u) >= 4 for 0 <= u <= 2, on a grid of 20001 points,
    together with the polynomial form  p(u) = 32/3 - 15u/4 - u^2/6 + u^3/36 > 0
    and, in exact rationals, the identity
    (128 + 4u - 4u^2/3)^2 - 64 (256 + 16u/3 - 4u^2/3) = 64 u p(u).
T5  The word of Proposition S for m = 1..60 (n = 28 m): it is a permutation
    of 1..n and every hosted mark fits in its gap (exact integer test).

The seed is printed.  A failure raises AssertionError.
"""
import random
import sys
from fractions import Fraction

from common import capacity
from model_words import fits, proof_word


def spans_full(signs):
    """Recursion (2) over all predecessors, exact."""
    x = [Fraction(0)]
    for k in range(1, len(signs)):
        x.append(max(x[j] + signs[j] * signs[k] for j in range(k)))
    return x


def test_separators(rng, words):
    half = Fraction(1, 2)
    gaps_seen = 0
    for _ in range(words):
        length = rng.randint(12, 48)
        signs = []
        for _ in range(length):
            den = rng.randint(2, 60)
            num = rng.randint(1, den)
            s = Fraction(num, den)
            if rng.random() < 0.45 and s < half:
                s = 1 - s                     # more backbone points
            signs.append(s)
        full = spans_full(signs)
        backbone = [k for k in range(length) if signs[k] >= half]
        for p, q in zip(backbone[:-1], backbone[1:]):
            local = spans_full(signs[p:q + 1])
            assert full[q] - full[p] == local[-1], "Lemma S fails"
            for j in range(p, q + 1):
                assert full[j] - full[p] == local[j - p], "Lemma S fails inside a gap"
            gaps_seen += 1
    return gaps_seen


def test_gap_spans(rng, trials):
    half = Fraction(1, 2)
    for _ in range(trials):
        x = Fraction(rng.randint(30, 60), 60)
        y = Fraction(rng.randint(30, 60), 60)
        f = Fraction(rng.randint(1, 59), 120)
        g = Fraction(rng.randint(1, 59), 120)
        assert f < half and g < half
        assert spans_full([x, f, y])[-1] == max(x * y, f * (x + y))
        assert spans_full([x, f, g, y])[-1] == max(x * y, f * (x + y), g * (x + y),
                                                    x * f + f * g + g * y)
    return trials


def test_capacity(rng, trials):
    for _ in range(trials):
        x = rng.uniform(0.25, 1.0)
        y = rng.uniform(0.25, 1.0)
        c = capacity(x, y)
        assert c >= min(x, y) / 4 - 1e-15
        assert capacity(x + 1e-3, y) > c and capacity(x, y + 1e-3) > c
    return trials


def test_inequality():
    worst = None
    for i in range(20001):
        u = 2.0 * i / 20000
        value = capacity(16 + 4 * u / 3, 16 - u) - 4
        poly = 32 / 3 - 15 * u / 4 - u * u / 6 + u ** 3 / 36
        assert value >= -1e-13 and poly > 0
        worst = value if worst is None else min(worst, value)
    exact = Fraction(32, 3) - Fraction(15, 4) * 2 - Fraction(4, 6) + Fraction(8, 36)
    assert exact == Fraction(49, 18)
    # the identity (128 + 4u - 4u^2/3)^2 - 64 (256 + 16u/3 - 4u^2/3) = 64 u p(u):
    # two polynomials of degree 4 that agree at 9 rational points are equal
    for k in range(-2, 7):
        u = Fraction(k, 3)
        left = (128 + 4 * u - Fraction(4, 3) * u * u) ** 2 - 64 * (256 + Fraction(16, 3) * u - Fraction(4, 3) * u * u)
        p = Fraction(32, 3) - Fraction(15, 4) * u - u * u / 6 + u ** 3 / 36
        assert left == 64 * u * p, "polynomial identity fails"
    return worst, exact


def test_proof_word(max_m):
    checked = 0
    for m in range(1, max_m + 1):
        word, pairs, hosted = proof_word(m)       # asserts the permutation
        for f, x, y in hosted:
            assert fits(f, x, y), "hosted mark does not fit"
            checked += 1
        assert len(pairs) == 21 * m, "wrong number of backbone pairs"
    return checked


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261221
    rng = random.Random(seed)
    print("seed = %d" % seed)
    print("T1 Lemma S on 400 random rational words: %d gaps, all equal" % test_separators(rng, 400))
    print("T2 gap spans on %d random rational gaps: all equal" % test_gap_spans(rng, 4000))
    print("T3 capacity on %d random pairs: monotone, >= min/4" % test_capacity(rng, 20000))
    worst, exact = test_inequality()
    print("T4 c(16 + 4u/3, 16 - u) - 4 >= 0 on [0, 2]: smallest value %.3e (at u = 0);"
          " polynomial factor at u = 2 equals %s; identity exact at 9 rational points" % (worst, exact))
    print("T5 word of Proposition S for m = 1..60: %d hosted marks, all fit" % test_proof_word(60))
    print("ALL PASSED")


if __name__ == "__main__":
    main()
