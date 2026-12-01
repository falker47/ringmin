"""Referee script B (independent, from scratch): Lemma 3 (dyadic rounding) and
the assembly inequality (3.4) of NOTE_QUANTILE_RATE.md, executed as an
algorithm in exact rational arithmetic on random and structured instances.

For each instance:
  * k = 2^kappa types with rational square-root marks s_1<=...<=s_k (ties and
    zeros allowed), marks v_j = s_j^2, M >= v_k;
  * a feasible placement P of U_q (q copies of each type), (r/k) | q, built
    from a random / sorted / clustered word by the recurrence plus optional
    random slack (so P is feasible but in general not minimal);
  * a target d and weights g on the windows F_0 with sum g_B c(B) = d:
      mode 'thm'  : d = (T r/k) 1, g = T r/(k q)          (as in Section 3.4)
      mode 'gen'  : the same plus random nonnegative integers plus random
                    multiples of kernel vectors (general Lemma 3 input).
The script follows the proof literally (support reduction, floor, split) and
ASSERTS every intermediate claim of the proof:
  H_l integer, Phi_l integer, Phi_l <= k-1, d^(l+1) integer >= 0,
  H_{l+1} = 2 Phi_l, cost inequality (3.3), last level integral,
then checks (a), (b), (c) and, in mode 'thm', builds the placement of V_T
and checks all pairs and the span bound (3.4).
Standard library only; everything is Fraction/int.
"""
import random
import sys
from fractions import Fraction as F
from math import floor

rng = random.Random(20261201)


def placement(word, s, slack_prob):
    x = []
    for i, t in enumerate(word):
        xi = F(0) if i == 0 else max(x[j] + s[t] * s[word[j]] for j in range(i))
        if i and rng.random() < slack_prob:
            xi += F(rng.randint(0, 5), rng.choice([1, 2, 3, 7]))
        x.append(xi)
    return x


def feasible(word, x, s):
    n = len(word)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(x[i] - x[j]) < s[word[i]] * s[word[j]]:
                return False
    return True


def nullvector(cols, k):
    """cols: list of integer k-vectors. Return a nonzero rational z with
    sum z_i cols[i] = 0, or None if the columns are linearly independent."""
    m = len(cols)
    rows = [[F(cols[j][i]) for j in range(m)] for i in range(k)]
    piv_col_of_row = []
    rrow = 0
    pivcols = []
    for c in range(m):
        p = None
        for i in range(rrow, k):
            if rows[i][c] != 0:
                p = i
                break
        if p is None:
            # column c is free: build null vector with z_c = 1
            z = [F(0)] * m
            z[c] = F(1)
            for i, pc in enumerate(pivcols):
                z[pc] = -rows[i][c]
            return z
        rows[rrow], rows[p] = rows[p], rows[rrow]
        pv = rows[rrow][c]
        rows[rrow] = [a / pv for a in rows[rrow]]
        for i in range(k):
            if i != rrow and rows[i][c] != 0:
                fct = rows[i][c]
                rows[i] = [a - fct * b for a, b in zip(rows[i], rows[rrow])]
        pivcols.append(c)
        rrow += 1
    return None


class Inst:
    def __init__(self, k, rho, q, s, word, x):
        self.k, self.rho, self.r, self.q = k, rho, 1 << rho, q
        self.s, self.word, self.x = s, word, x

    def cvec(self, start, size):
        c = [0] * self.k
        for t in self.word[start:start + size]:
            c[t] += 1
        return tuple(c)

    def ext(self, start, size):
        return self.x[start + size - 1] - self.x[start]


def reduce_support(I, h, size, stats):
    h = {b: w for b, w in h.items() if w > 0}
    while True:
        blocks = sorted(h)
        z = nullvector([I.cvec(b, size) for b in blocks], I.k)
        if z is None:
            assert len(blocks) <= I.k
            return h
        assert sum(z) == 0, "sum z_B must vanish (all blocks have the same size)"
        assert any(v > 0 for v in z) and any(v < 0 for v in z)
        cost = sum(zv * I.ext(b, size) for zv, b in zip(z, blocks))
        if cost > 0:
            z = [-v for v in z]
        t = min(h[b] / (-zv) for zv, b in zip(z, blocks) if zv < 0)
        assert t > 0
        before = len(h)
        h = {b: h[b] + t * zv for zv, b in zip(z, blocks)}
        assert all(w >= 0 for w in h.values())
        h = {b: w for b, w in h.items() if w > 0}
        assert len(h) < before
        stats["reductions"] += 1


def rounding(I, g, d, stats):
    """Returns list of (level, start, size, multiplicity)."""
    k, r, rho = I.k, I.r, I.rho
    assert sum(d) % r == 0 and all(isinstance(v, int) and v >= 0 for v in d)
    cur, dl = dict(g), list(d)
    pieces, per_level, Phi = [], [], []
    cost0 = sum(w * I.ext(b, r) for b, w in g.items())
    budget = cost0
    for l in range(rho + 1):
        size = r >> l
        # g^(l) represents d^(l)
        rep = [sum(w * I.cvec(b, size)[j] for b, w in cur.items()) for j in range(k)]
        assert rep == dl, "representation of d^(l)"
        assert sum(dl) % size == 0
        cost_g = sum(w * I.ext(b, size) for b, w in cur.items())
        h = reduce_support(I, cur, size, stats)
        cost_h = sum(w * I.ext(b, size) for b, w in h.items())
        assert cost_h <= cost_g
        H = sum(h.values())
        assert H == F(sum(dl), size) and H.denominator == 1
        m = {b: floor(w) for b, w in h.items()}
        f = {b: w - m[b] for b, w in h.items()}
        ph = sum(f.values())
        assert ph.denominator == 1 and 0 <= ph <= k - 1, ("Phi_l", ph, k)
        if l >= 1:
            assert H == 2 * Phi[-1] and H <= 2 * (k - 1)
        Phi.append(int(ph))
        cnt = 0
        for b, mb in m.items():
            if mb:
                pieces.append((l, b, size, mb))
                cnt += mb
        assert cnt == H - ph
        per_level.append(cnt)
        dn = [dl[j] - sum(mb * I.cvec(b, size)[j] for b, mb in m.items()) for j in range(k)]
        assert all(v >= 0 for v in dn)
        assert dn == [sum(fb * I.cvec(b, size)[j] for b, fb in f.items()) for j in range(k)]
        assert sum(dn) == size * ph
        cost_m = sum(mb * I.ext(b, size) for b, mb in m.items())
        if l < rho:
            half = size // 2
            nxt = {}
            for b, fb in f.items():
                if fb:
                    nxt[b] = fb
                    nxt[b + half] = fb
            cost_next = sum(w * I.ext(b, half) for b, w in nxt.items())
            assert cost_m + cost_next <= cost_h <= cost_g           # (3.3)
            assert sum(nxt.values()) == 2 * ph
            cur, dl = nxt, dn
        else:
            assert ph == 0 and all(v == 0 for v in dn), "last level must be integral"
            assert all(fb == 0 for fb in f.values())
    # (a)
    tot = [0] * k
    for (l, b, size, mb) in pieces:
        c = I.cvec(b, size)
        for j in range(k):
            tot[j] += mb * c[j]
    assert tot == list(d), "(a)"
    # (b)
    assert sum(mb * I.ext(b, size) for (l, b, size, mb) in pieces) <= cost0, "(b)"
    # (c)
    assert per_level[0] <= sum(d) // r
    assert all(c <= 2 * (k - 1) for c in per_level[1:])
    total = sum(per_level)
    assert total == sum(d) // r + sum(Phi[:-1]) - Phi[-1]
    assert total <= sum(d) // r + (k - 1) * rho, "(c)"
    stats["max_excess"] = max(stats["max_excess"], F(total - sum(d) // r, max(1, (k - 1) * rho)))
    return pieces, total


def run_instance(kappa, rho, qmul, mode, style):
    k, r = 1 << kappa, 1 << rho
    q = (r // k) * qmul
    # square-root marks
    den = rng.choice([1, 2, 3, 5, 12])
    raw = sorted(rng.randint(0, 3 * den) for _ in range(k))
    if style == "ties":
        raw = sorted(rng.choice(raw[:2] + raw[-1:]) for _ in range(k))
    if style == "zeros":
        raw[: max(1, k // 2)] = [0] * max(1, k // 2)
    s = [F(v, den) for v in raw]
    M = s[-1] ** 2 + rng.choice([0, 0, F(1, 3), 2])
    word = [j for j in range(k) for _ in range(q)]
    if style == "sorted":
        pass
    elif style == "clustered":
        rng.shuffle(word)
        word.sort(key=lambda t: (t % 2, rng.random()))
    else:
        rng.shuffle(word)
    x = placement(word, s, rng.choice([0.0, 0.0, 0.3]))
    assert feasible(word, x, s)
    I = Inst(k, rho, q, s, word, x)
    nwin = k * q // r
    T = rng.randint(1, 5)
    g = {w * r: F(T * r, k * q) for w in range(nwin)}
    d = [T * r // k] * k
    if mode == "gen":
        # add nonnegative integers
        for w in range(nwin):
            if rng.random() < 0.3:
                g[w * r] += rng.randint(1, 3)
        # add multiples of kernel vectors while staying nonnegative
        for _ in range(3):
            blocks = sorted(g)
            sub = rng.sample(blocks, min(len(blocks), k + rng.randint(1, 3)))
            z = nullvector([I.cvec(b, r) for b in sub], k)
            if z is None:
                continue
            neg = [g[b] / (-zv) for zv, b in zip(z, sub) if zv < 0]
            tmax = min(neg) if neg else F(1)
            t = tmax * F(rng.randint(0, 7), 7)
            for zv, b in zip(z, sub):
                g[b] += t * zv
        d = [sum(w * I.cvec(b, r)[j] for b, w in g.items()) for j in range(k)]
        assert all(v.denominator == 1 for v in d)
        d = [int(v) for v in d]
        assert sum(d) % r == 0
    stats = STATS
    pieces, total = rounding(I, g, d, stats)
    if mode == "thm":
        # assemble V_T
        coords, types = [], []
        pos = None
        ncopies = 0
        for (l, b, size, mb) in pieces:
            for _ in range(mb):
                base = x[b]
                start = F(0) if pos is None else pos + M
                for i in range(b, b + size):
                    coords.append(start + x[i] - base)
                    types.append(word[i])
                pos = coords[-1]
                ncopies += 1
        assert ncopies == total and ncopies <= T + (k - 1) * rho
        assert sorted(types) == sorted(j for j in range(k) for _ in range(T * r // k))
        assert feasible(types, coords, s), "assembled placement infeasible"
        spanP = max(x) - min(x)
        span = max(coords) - min(coords)
        assert span <= F(T * r, k * q) * spanP + (T + (k - 1) * rho - 1) * M, "(3.4)"
        stats["thm"] += 1
    else:
        stats["gen"] += 1


STATS = {"reductions": 0, "max_excess": F(0), "thm": 0, "gen": 0}
count = 0
for kappa in range(0, 4):
    for rho in range(kappa, 6):
        for qmul in (1, 2, 3, 5):
            k, r = 1 << kappa, 1 << rho
            if k * (r // k) * qmul > 192:
                continue
            for mode in ("thm", "gen"):
                for style in ("random", "sorted", "clustered", "ties", "zeros"):
                    reps = 6 if k * (r // k) * qmul <= 96 else 2
                    for _ in range(reps):
                        run_instance(kappa, rho, qmul, mode, style)
                        count += 1
print(f"instances: {count}  (mode thm: {STATS['thm']}, mode gen: {STATS['gen']}), "
      f"support reductions performed: {STATS['reductions']}")
print(f"largest observed (pieces - |d|/r) / ((k-1) rho): {STATS['max_excess']} = {float(STATS['max_excess']):.4f}")
print("ALL PASS: every asserted step of Lemma 3 and inequality (3.4) held exactly on all instances")
sys.exit(0)
