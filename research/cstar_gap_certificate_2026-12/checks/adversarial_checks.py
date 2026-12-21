"""Adversarial exact tests of the lemmas behind the gap certificate.

Usage:  python -B checks/adversarial_checks.py [seed]      (default 20261222)

Tests, not premises: the proofs are in NOTE.md, Sections 2 and 3.  Every
comparison below is between exact rationals (fractions.Fraction); nothing
is rounded.  The code shares nothing with the scripts of
research/cstar_structure_2026-12 and nothing with the verifier.

A1  Lemma S.  s_p (s_i + s_k) >= s_i s_k for s_p >= 1/2, on a full lattice
    and on random placements with slack; the threshold 1/2 is sharp.
A2  Corollary.  For random words that begin and end with a backbone sign,
    the placement glued gap by gap satisfies ALL pair constraints, and its
    span equals the span of the recursion over all predecessors.
    Sharpness: with the threshold lowered to 2/5 the gluing fails.
A3  Gap spans for m = 0, 1, 2 hosted signs against the recursion.
A4  Proposition G, first step: span(1; w; 1) <= span(w) + 2.
A5  Proposition G, bookkeeping: the right sides of (G) summed over the gaps
    of (1; w; 1) count every backbone sign of w twice, every hosted sign
    once and the two added signs once each.
A6  Deleting a hosted sign does not increase the span of a gap.
A7  Lemma M (m >= 2): span >= x f_1 + sum f_i f_(i+1) + f_m y, and the
    algebraic splitting of that chain into two end terms and m - 1 inner
    terms, for arbitrary rational potentials.
A8  Lemma V (one hosted sign above the capacity).  The descent of the
    proof: from any (x, y, f) with f >= x y/(x + y), every step moves to
    points where the value is not larger, and ends either on the surface
    f = x y/(x + y), where the value is K, or at a triple of grid nodes.
A9  Lemma K (cell bound).  theta(x, y) <= (q^2 x + p^2 y)/(p + q)^2, and
    K >= the smallest corner value of the multi-affine minorants on a box.
A10 Corner property of the multi-affine functions behind D_end and S_int.

The potentials of A7-A10 are random piecewise-linear functions on random
rational grids: the lemmas do not depend on the certificate.
"""
import bisect
import random
import sys
from fractions import Fraction as Fr

HALF = Fr(1, 2)


# ------------------------------------------------------------------ basics
def positions(signs):
    """Left-justified placement: recursion (2) of the limit note, all predecessors."""
    x = [Fr(0)]
    for k in range(1, len(signs)):
        x.append(max(x[j] + signs[j] * signs[k] for j in range(k)))
    return x


def span(signs):
    return positions(signs)[-1]


def feasible(signs, x):
    return all(x[k] - x[i] >= signs[i] * signs[k]
               for k in range(len(signs)) for i in range(k))


def rand_fr(rng, lo, hi, den_max=720):
    """Random rational in the closed interval [lo, hi]."""
    while True:
        den = rng.randint(1, den_max)
        a = -((-lo.numerator * den) // lo.denominator)
        b = (hi.numerator * den) // hi.denominator
        if a <= b:
            return Fr(rng.randint(a, b), den)


def backbone_sign(rng):
    r = rng.random()
    if r < 0.12:
        return HALF
    if r < 0.20:
        return Fr(1)
    if r < 0.30:
        return HALF + Fr(1, rng.randint(50, 5000))
    return rand_fr(rng, HALF, Fr(1))


def hosted_sign(rng):
    r = rng.random()
    if r < 0.15:
        return HALF - Fr(1, rng.randint(50, 5000))
    if r < 0.25:
        return Fr(1, rng.randint(20, 2000))
    return rand_fr(rng, Fr(1, 100), Fr(499, 1000))


def random_word(rng, gaps, max_hosted):
    """A word that begins and ends with a backbone sign."""
    word = [backbone_sign(rng)]
    for _ in range(gaps):
        word.extend(hosted_sign(rng) for _ in range(rng.randint(0, max_hosted)))
        word.append(backbone_sign(rng))
    return word


def split_gaps(word):
    marks = [k for k, s in enumerate(word) if s >= HALF]
    return [word[p:q + 1] for p, q in zip(marks[:-1], marks[1:])]


# ------------------------------------------------------- piecewise linear
class PL:
    """Continuous piecewise-linear function through (nodes[i], values[i])."""

    def __init__(self, nodes, values):
        self.nodes, self.values = nodes, values

    def cell(self, t):
        j = bisect.bisect_right(self.nodes, t) - 1
        return min(max(j, 0), len(self.nodes) - 2)

    def __call__(self, t):
        j = self.cell(t)
        t0, t1 = self.nodes[j], self.nodes[j + 1]
        return self.values[j] + (self.values[j + 1] - self.values[j]) * (t - t0) / (t1 - t0)


def random_grid(rng, lo, hi, cells):
    inner = sorted({rand_fr(rng, lo, hi, 240) for _ in range(cells - 1)} - {lo, hi})
    return [lo] + inner + [hi]


def random_potentials(rng):
    """a on [1/2, 1] with arbitrary values; R on [0, 1/2], zero up to its
    first positive node, nondecreasing."""
    xa = random_grid(rng, HALF, Fr(1), rng.randint(3, 9))
    a = PL(xa, [rand_fr(rng, Fr(-1, 5), Fr(3, 5), 400) for _ in xa])
    fr = random_grid(rng, rand_fr(rng, Fr(1, 5), Fr(2, 5), 60), HALF, rng.randint(3, 9))
    vals = [Fr(0)]
    for _ in fr[1:]:
        vals.append(vals[-1] + (Fr(0) if rng.random() < 0.2 else rand_fr(rng, Fr(0), Fr(1, 20), 400)))
    return a, PL([Fr(0)] + fr, [Fr(0)] + vals)


def theta(x, y):
    return x * y / (x + y)


def K_of(a, R, x, y):
    return x * y - a(x) - a(y) - R(theta(x, y))


def W_of(a, R, x, y, f):
    return f * (x + y) - a(x) - a(y) - R(f)


# ------------------------------------------------------------------- tests
def a1_lemma_s(rng, trials):
    lattice = 0
    for p in range(30, 61):
        for i in range(1, 61):
            for k in range(i, 61):
                assert p * (i + k) >= i * k, "Lemma S fails on the lattice"
                lattice += 1
    for _ in range(trials):
        sp = backbone_sign(rng)
        si = rand_fr(rng, Fr(1, 1000), Fr(1))
        sk = rand_fr(rng, Fr(1, 1000), Fr(1))
        e1 = rand_fr(rng, Fr(0), Fr(1, 3)) if rng.random() < 0.5 else Fr(0)
        e2 = rand_fr(rng, Fr(0), Fr(1, 3)) if rng.random() < 0.5 else Fr(0)
        assert (si * sp + e1) + (sp * sk + e2) >= si * sk, "Lemma S fails"
    assert HALF * 2 == 1                                  # equality at (1, 1/2, 1)
    sharp = sum(1 for den in range(3, 400) if (HALF - Fr(1, den)) * 2 < 1)
    return lattice, trials, sharp


def a2_corollary(rng, words):
    gaps_seen = 0
    for _ in range(words):
        word = random_word(rng, rng.randint(1, 9), rng.randint(0, 7))
        full = positions(word)
        glued, pos = [Fr(0)], Fr(0)
        for gap in split_gaps(word):
            local = positions(gap)
            glued.extend(pos + v for v in local[1:])
            pos += local[-1]
            gaps_seen += 1
        assert len(glued) == len(word)
        assert feasible(word, glued), "the glued placement violates a pair constraint"
        assert glued == full, "the glued placement is not the left-justified one"
        assert full[-1] == pos, "the span is not the sum of the spans of the gaps"
    # sharpness: treat signs >= 2/5 as separators and the gluing fails
    bad = [Fr(1), Fr(2, 5), Fr(1)]
    glued_bad = [Fr(0), Fr(2, 5), Fr(4, 5)]
    assert not feasible(bad, glued_bad) and span(bad) == 1
    return gaps_seen


def a3_gap_spans(rng, trials):
    for _ in range(trials):
        x, y = backbone_sign(rng), backbone_sign(rng)
        f, g = hosted_sign(rng), hosted_sign(rng)
        assert span([x, y]) == x * y
        assert span([x, f, y]) == max(x * y, f * (x + y))
        assert span([x, f, g, y]) == max(x * y, f * (x + y), g * (x + y), x * f + f * g + g * y)
    return trials


def any_word(rng, length):
    return [backbone_sign(rng) if rng.random() < 0.5 else hosted_sign(rng) for _ in range(length)]


def a4_end_points(rng, trials):
    worst = None
    for _ in range(trials):
        word = any_word(rng, rng.randint(1, 30))
        grown = span([Fr(1)] + word + [Fr(1)]) - span(word)
        assert grown <= 2, "adding the two end points costs more than 2"
        worst = grown if worst is None else max(worst, grown)
    assert span([Fr(1), Fr(1), Fr(1)]) - span([Fr(1)]) == 2   # the bound 2 is attained
    return trials, worst


def a5_bookkeeping(rng, trials):
    for _ in range(trials):
        word = any_word(rng, rng.randint(1, 40))
        c0, c1, c2 = (rand_fr(rng, Fr(-1), Fr(1)) for _ in range(3))

        def a(s):
            return c0 + c1 * s * s

        def R(s):
            return c2 * s

        left = Fr(0)
        for gap in split_gaps([Fr(1)] + word + [Fr(1)]):
            left += a(gap[0]) + a(gap[-1]) + sum(R(s) for s in gap[1:-1])
        right = (sum(2 * a(s) for s in word if s >= HALF)
                 + sum(R(s) for s in word if s < HALF) + 2 * a(Fr(1)))
        assert left == right, "the gaps do not count the marks as claimed"
    return trials


def a6_deletion(rng, trials):
    for _ in range(trials):
        gap = [backbone_sign(rng)] + [hosted_sign(rng) for _ in range(rng.randint(1, 7))] + [backbone_sign(rng)]
        drop = rng.randint(1, len(gap) - 2)
        assert span(gap[:drop] + gap[drop + 1:]) <= span(gap), "deleting a point lengthened the gap"
    return trials


def a7_chain(rng, trials):
    for _ in range(trials):
        a, R = random_potentials(rng)
        m = rng.randint(2, 7)
        x, y = backbone_sign(rng), backbone_sign(rng)
        f = [hosted_sign(rng) for _ in range(m)]
        chain = x * f[0] + sum(f[i] * f[i + 1] for i in range(m - 1)) + f[-1] * y
        assert span([x] + f + [y]) >= chain
        ends = (x * f[0] - a(x) - R(f[0]) / 2) + (f[-1] * y - a(y) - R(f[-1]) / 2)
        inner = sum(f[i] * f[i + 1] - (R(f[i]) + R(f[i + 1])) / 2 for i in range(m - 1))
        assert chain - a(x) - a(y) - sum(R(v) for v in f) == ends + inner, "splitting of the chain"
    return trials


def a8_descent(rng, trials):
    """Lemma V: follow the proof from a random admissible point."""
    ended_on_surface = ended_at_nodes = 0
    for _ in range(trials):
        a, R = random_potentials(rng)
        x, y = backbone_sign(rng), backbone_sign(rng)
        th = theta(x, y)
        f = th + (HALF - th) * rand_fr(rng, Fr(0), Fr(1), 97)
        terminals = []

        def from_y(xn, yy, node):
            """x is a grid node; move y inside its cell, theta(xn, yy) <= node."""
            nonlocal ended_on_surface, ended_at_nodes
            assert theta(xn, yy) <= node
            j = a.cell(yy)
            y0, y1 = a.nodes[j], a.nodes[j + 1]
            cross = node * xn / (xn - node) if xn > node else None
            right = y1 if cross is None or cross >= y1 else cross
            here = W_of(a, R, xn, yy, node)
            v0, v1 = W_of(a, R, xn, y0, node), W_of(a, R, xn, right, node)
            assert here >= min(v0, v1), "W is not affine in y on the cell"
            assert theta(xn, y0) <= node
            terminals.append(v0)                         # node triple (xn, y0, node)
            ended_at_nodes += 1
            if right == y1:
                assert theta(xn, y1) <= node
                terminals.append(v1)                     # node triple (xn, y1, node)
                ended_at_nodes += 1
            else:
                assert theta(xn, right) == node and v1 == K_of(a, R, xn, right)
                terminals.append(v1)                     # a value of K
                ended_on_surface += 1
            return min(v0, v1)

        def from_x(xx, yy, node):
            """node is a breakpoint of R with theta(xx, yy) <= node; move x."""
            nonlocal ended_on_surface
            assert theta(xx, yy) <= node
            i = a.cell(xx)
            x0, x1 = a.nodes[i], a.nodes[i + 1]
            cross = node * yy / (yy - node) if yy > node else None
            right = x1 if cross is None or cross >= x1 else cross
            here = W_of(a, R, xx, yy, node)
            v0, v1 = W_of(a, R, x0, yy, node), W_of(a, R, right, yy, node)
            assert here >= min(v0, v1), "W is not affine in x on the cell"
            low = from_y(x0, yy, node)
            assert v0 >= low
            if right == x1:
                high = from_y(x1, yy, node)
                assert v1 >= high
            else:
                assert theta(right, yy) == node and v1 == K_of(a, R, right, yy)
                terminals.append(v1)
                ended_on_surface += 1

        j = R.cell(f)
        t0, t1 = R.nodes[j], R.nodes[j + 1]
        left = max(t0, th)
        here = W_of(a, R, x, y, f)
        v0, v1 = W_of(a, R, x, y, left), W_of(a, R, x, y, t1)
        assert here >= min(v0, v1), "W is not affine in f on the cell of R"
        if left == th:
            assert v0 == K_of(a, R, x, y)
            terminals.append(v0)
            ended_on_surface += 1
        else:
            from_x(x, y, t0)
        from_x(x, y, t1)
        assert here >= min(terminals), "Lemma V fails"
    return trials, ended_on_surface, ended_at_nodes


def a9_cell_bound(rng, trials):
    points = 0
    for _ in range(trials):
        x, y = rand_fr(rng, Fr(1, 100), Fr(3)), rand_fr(rng, Fr(1, 100), Fr(3))
        p, q = rand_fr(rng, Fr(1, 100), Fr(3)), rand_fr(rng, Fr(1, 100), Fr(3))
        assert theta(x, y) <= (q * q * x + p * p * y) / (p + q) ** 2, "tangent bound of theta"
        assert theta(p, q) == (q * q * p + p * p * q) / (p + q) ** 2
    for _ in range(trials):
        a, R = random_potentials(rng)
        i, k = rng.randrange(len(a.nodes) - 1), rng.randrange(len(a.nodes) - 1)
        xs = sorted(rand_fr(rng, a.nodes[i], a.nodes[i + 1], 3000) for _ in range(2))
        ys = sorted(rand_fr(rng, a.nodes[k], a.nodes[k + 1], 3000) for _ in range(2))
        if xs[0] == xs[1] or ys[0] == ys[1]:
            continue
        p, q = xs[0] + xs[1], ys[0] + ys[1]
        lo, hi = theta(xs[0], ys[0]), theta(xs[1], ys[1])
        j_lo = bisect.bisect_right(R.nodes, lo) - 1
        j_hi = bisect.bisect_left(R.nodes, hi)
        assert R.nodes[j_lo] <= lo and hi <= R.nodes[j_hi] and j_lo < j_hi

        def minorant(j, u, v):
            slope = (R.values[j + 1] - R.values[j]) / (R.nodes[j + 1] - R.nodes[j])
            assert slope >= 0
            tangent = (q * q * u + p * p * v) / (p + q) ** 2
            return u * v - a(u) - a(v) - R.values[j] - slope * (tangent - R.nodes[j])

        bound = min(minorant(j, u, v) for j in range(j_lo, j_hi) for u in xs for v in ys)
        for _ in range(6):
            u = xs[0] + (xs[1] - xs[0]) * rand_fr(rng, Fr(0), Fr(1), 53)
            v = ys[0] + (ys[1] - ys[0]) * rand_fr(rng, Fr(0), Fr(1), 53)
            th, value = theta(u, v), K_of(a, R, u, v)
            j = min(max(bisect.bisect_right(R.nodes, th) - 1, j_lo), j_hi - 1)
            assert R.nodes[j] <= th <= R.nodes[j + 1]
            assert value >= minorant(j, u, v), "minorant above K"
            assert value >= bound, "Lemma K fails"
            points += 1
    return trials, points


def a10_corners(rng, trials):
    for _ in range(trials):
        a, R = random_potentials(rng)
        i = rng.randrange(len(a.nodes) - 1)
        j, l = rng.randrange(len(R.nodes) - 1), rng.randrange(len(R.nodes) - 1)
        xs = (a.nodes[i], a.nodes[i + 1])
        fs = (R.nodes[j], R.nodes[j + 1])
        gs = (R.nodes[l], R.nodes[l + 1])
        x = xs[0] + (xs[1] - xs[0]) * rand_fr(rng, Fr(0), Fr(1), 53)
        f = fs[0] + (fs[1] - fs[0]) * rand_fr(rng, Fr(0), Fr(1), 53)
        g = gs[0] + (gs[1] - gs[0]) * rand_fr(rng, Fr(0), Fr(1), 53)
        assert a(x) + R(f) / 2 - x * f <= max(a(u) + R(v) / 2 - u * v for u in xs for v in fs)
        assert f * g - (R(f) + R(g)) / 2 >= min(u * v - (R(u) + R(v)) / 2 for u in fs for v in gs)
    return trials


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261222
    rng = random.Random(seed)
    print("seed = %d" % seed)
    out = a1_lemma_s(rng, 20000)
    print("A1  Lemma S: %d lattice triples, %d random placements; "
          "threshold sharp at %d signs below 1/2" % out)
    print("A2  Corollary: %d gaps of 600 random words; glued placement feasible on all pairs "
          "and equal to the recursion; fails with the threshold 2/5" % a2_corollary(rng, 600))
    print("A3  gap spans m = 0, 1, 2: %d random gaps, all equal" % a3_gap_spans(rng, 6000))
    out = a4_end_points(rng, 3000)
    print("A4  span(1; w; 1) - span(w) <= 2: %d random words, largest %s; 2 attained by (1; 1; 1)"
          % (out[0], out[1]))
    print("A5  counting of the marks over the gaps: %d random words, exact" % a5_bookkeeping(rng, 2000))
    print("A6  deleting a hosted sign: %d random gaps, span never larger" % a6_deletion(rng, 6000))
    print("A7  chain bound and its splitting, m = 2..7: %d random gaps" % a7_chain(rng, 4000))
    out = a8_descent(rng, 4000)
    print("A8  Lemma V, descent of the proof: %d starts; %d ends on the surface f = theta "
          "(value K), %d at node triples" % out)
    out = a9_cell_bound(rng, 4000)
    print("A9  Lemma K: tangent bound on %d random points; cell bound on %d points of random boxes"
          % out)
    print("A10 corner property for D_end and S_int: %d random cells" % a10_corners(rng, 4000))
    print("ALL PASSED")


if __name__ == "__main__":
    main()
