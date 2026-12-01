"""Referee script C (independent, from scratch): exact brute force of the line
functional b(.) and tests of every step of the proof of Theorem 1 on small
instances, plus the examples of Section 7.

b(a) = min over all left-to-right orders of the span given by the recurrence
x_i = max_{j<i} (x_j + sqrt(a_i a_j)).  All templates used here have RATIONAL
square roots, so after scaling every weight sqrt(a_i a_j) is an integer and the
branch-and-bound below returns the exact minimum over ALL orders (it prunes
only branches whose partial span plus a valid lower bound is >= the incumbent).
For the uniform template (irrational weights) directed integer square roots
give a rigorous enclosure [b_lo, b_up].
Standard library only.
"""
import json
import sys
from fractions import Fraction as F
from math import isqrt, lcm, comb, factorial

sys.setrecursionlimit(10000)
ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


def bmin(counts, W):
    """Exact min span. counts[t] = multiplicity of type t; W[t][u] = integer
    separation between a point of type t and one of type u (t may equal u)."""
    m = len(counts)
    n = sum(counts)
    if n <= 1:
        return 0, []
    present = [t for t in range(m) if counts[t]]
    minw = [0] * m
    for t in present:
        cand = [W[t][u] for u in present if (u != t or counts[t] > 1)]
        minw[t] = min(cand)
    rem = list(counts)
    seq, xs = [], []
    best = [None, None]
    remlb = [sum(minw[t] * rem[t] for t in range(m))]

    def rec(depth):
        if depth == n:
            if best[0] is None or xs[-1] < best[0]:
                best[0] = xs[-1]
                best[1] = seq[:]
            return
        for t in range(m):
            if rem[t] == 0:
                continue
            if depth:
                x = 0
                Wt = W[t]
                for j in range(depth):
                    v = xs[j] + Wt[seq[j]]
                    if v > x:
                        x = v
            else:
                x = 0
            lb = x + remlb[0] - minw[t]
            if best[0] is not None and lb >= best[0]:
                continue
            rem[t] -= 1
            remlb[0] -= minw[t]
            seq.append(t)
            xs.append(x)
            rec(depth + 1)
            xs.pop()
            seq.pop()
            remlb[0] += minw[t]
            rem[t] += 1

    rec(0)
    return best[0], best[1]


def b_of_roots(roots):
    """roots: list of Fractions (square roots of marks). Exact b as Fraction."""
    vals = sorted(set(roots))
    D = 1
    for v in vals:
        D = lcm(D, v.denominator)
    iv = [int(v * D) for v in vals]
    counts = [roots.count(v) for v in vals]
    W = [[a * b for b in iv] for a in iv]
    return F(bmin(counts, W)[0], D * D)


def nperm(counts):
    n = sum(counts)
    r = factorial(n)
    for c in counts:
        r //= factorial(c)
    return r


def multiset_size(roots):
    vals = set(roots)
    return nperm([roots.count(v) for v in vals])


# ------------------------------------------------------------ templates (sqrt of Q), all with M = 1
def S_sq(t):      # Q(t) = t^2
    return F(t)


def S_quart(t):   # Q(t) = t^4
    return F(t) ** 2


def S_step3(t):   # Q = (ceil(3t)/3)^2
    return F(-((-3 * F(t).numerator) // F(t).denominator), 3) if t > 0 else F(0)


def S_ex1(t):     # Section 7: Q = 0 on (0,1/2), 1/4 on [1/2,1), Q(1) = 1
    t = F(t)
    return F(0) if t < F(1, 2) else (F(1, 2) if t < 1 else F(1))


def S_ex2(t):     # Section 7: Q = 1/16 on (0,1), Q(1) = 1
    return F(1, 4) if F(t) < 1 else F(1)


def S_halfzero(t):  # Q = 0 on (0,1/2], t^2 after
    t = F(t)
    return F(0) if t <= F(1, 2) else t


def S_atom(t):
    return F(1) if t > 0 else F(0)


def S_jump(t):    # two-atom quantile: 1/9 on (0,2/3], 1 on (2/3,1]
    t = F(t)
    return F(1, 3) if t <= F(2, 3) else F(1)


TEMPL = {"t^2": S_sq, "t^4": S_quart, "step3": S_step3, "ex1": S_ex1, "ex2": S_ex2,
         "halfzero": S_halfzero, "atom": S_atom, "jump": S_jump}
M = F(1)
_cache = {}


def b_grid(name, n):
    key = (name, n)
    if key not in _cache:
        S = TEMPL[name]
        _cache[key] = b_of_roots([S(F(i, n)) for i in range(1, n + 1)])
    return _cache[key]


def typelist(name, k, mult, lower=False):
    S = TEMPL[name]
    return [(S(F(j - 1, k)) if (lower and j > 1) else (F(0) if lower else S(F(j, k))))
            for j in range(1, k + 1) for _ in range(mult)]


LIMIT = 3_000_000

# ------------------------------------------------------------ C1 Section 7 examples, closed forms
good = True
for n in range(2, 17):
    b1 = b_grid("ex1", n)
    # claim: b_n = floor(n/2)/4 + 1/4 ; E = 1/8
    good &= (b1 == F(n // 2, 4) + F(1, 4))
    good &= (b1 - n * F(1, 8) == (F(1, 4) if n % 2 == 0 else F(1, 8)))
    b2 = b_grid("ex2", n)
    good &= (b2 == F(n - 2, 16) + F(1, 4)) and (b2 - n * F(1, 16) == F(1, 8))
    good &= (b_grid("atom", n) == n - 1)
check("C1 Section 7 examples for 2<=n<=16 (exact brute force): ex1 b_n - n/8 = 1/4 (n even), 1/8 (n odd); "
      "ex2 b_n - n/16 = 1/8; atom b_n = n-1", good)

# ------------------------------------------------------------ C2 (F3) finite inequality and (F1)
good = True
cnt = 0
for name in TEMPL:
    for n in range(2, 10):
        for m in range(n, 10):
            q = -(-m // n)
            cnt += 1
            good &= (b_grid(name, m) <= q * (b_grid(name, n) + M) - M)
check(f"C2 lem:profile-copy finite inequality b_m <= ceil(m/n)(b_n+M)-M, {cnt} cases, exact", good)

# ------------------------------------------------------------ C3 (3.1)
good = True
cnt = 0
worst = None
for name in TEMPL:
    for kappa in range(0, 4):
        k = 1 << kappa
        for q in range(1, 11):
            if k * q > 10:
                continue
            U = typelist(name, k, q)
            Lam = typelist(name, k, q, lower=True)
            if multiset_size(U) > LIMIT:
                continue
            bU = b_of_roots(U)
            bL = b_of_roots(Lam)
            bg = b_grid(name, k * q)
            cnt += 1
            good &= (bL <= bg) and (bU <= bL + q * M) and (bU <= bg + q * M)
            sl = bg + q * M - bU
            worst = sl if worst is None else min(worst, sl)
check(f"C3 step 3.1: b(Lambda_q) <= b_kq^Q and b(U_q) <= b_kq^Q + qM, {cnt} cases, exact; least slack {worst}", good)

# ------------------------------------------------------------ C4 (3.4) at a minimal P, and (3.6)
good34 = True
good36 = True
c34 = c36 = 0
least34 = None
bV_cache = {}
for name in TEMPL:
    for n in range(2, 13):
        for rho in range(0, 5):
            for kappa in range(0, rho + 1):
                k, r = 1 << kappa, 1 << rho
                T = -(-(-(-n // k)) // (r // k))
                V = typelist(name, k, T * r // k)
                if multiset_size(V) > LIMIT:
                    continue
                key = (name, k, T * r // k)
                if key not in bV_cache:
                    bV_cache[key] = b_of_roots(V)
                bV = bV_cache[key]
                if n <= 10:
                    c36 += 1
                    good36 &= (b_grid(name, n) <= bV)
                for qm in range(1, 5):
                    q = (r // k) * qm
                    U = typelist(name, k, q)
                    if multiset_size(U) > LIMIT:
                        continue
                    key = (name, k, q)
                    if key not in bV_cache:
                        bV_cache[key] = b_of_roots(U)
                    bU = bV_cache[key]
                    rhs = F(T * r, k * q) * bU + (T + (k - 1) * rho - 1) * M
                    c34 += 1
                    good34 &= (bV <= rhs)
                    sl = rhs - bV
                    least34 = sl if least34 is None else min(least34, sl)
check(f"C4a inequality (3.4) with P minimal: b(V_T) <= (Tr/(kq)) b(U_q) + (T+(k-1)rho-1)M, {c34} cases, exact; "
      f"least slack {least34}", good34)
check(f"C4b step 3.6: b_n^Q <= b(V_T), {c36} cases, exact", good36)

# ------------------------------------------------------------ C5 Theorem 1 on exactly solvable templates
# closed forms (proved by hand in the report, confirmed by C1): b_n and E exact
def closed(name, n):
    if name == "ex1":
        return F(n // 2, 4) + F(1, 4), F(1, 8)
    if name == "ex2":
        return F(n - 2, 16) + F(1, 4), F(1, 16)
    if name == "atom":
        return F(n - 1), F(1)
    raise KeyError


good = True
cnt = 0
minslack_up = None
minslack_lo = None
for name in ("ex1", "ex2", "atom"):
    for n in range(2, 3001):
        bn, E = closed(name, n)
        lo = bn - (n * E - M)
        good &= lo >= 0
        minslack_lo = lo if minslack_lo is None else min(minslack_lo, lo)
        for rho in range(0, 14):
            for kappa in range(0, rho + 1):
                k, r = 1 << kappa, 1 << rho
                T = -(-(-(-n // k)) // (r // k))
                rhs = T * r * (E + M / k) + (T + (k - 1) * rho - 1) * M
                cnt += 1
                sl = rhs - bn
                good &= sl >= 0
                minslack_up = sl if minslack_up is None else min(minslack_up, sl)
check(f"C5 (1.1) both sides on ex1, ex2, atom for 2<=n<=3000 and all kappa<=rho<=13 ({cnt} cases, exact); "
      f"least slack upper side {minslack_up}, lower side {minslack_lo}", good)

# ------------------------------------------------------------ C6 (F5) Lipschitz bound and (F1) monotonicity
import random
rng = random.Random(7)
good = True
for _ in range(400):
    n = rng.randint(2, 7)
    den = rng.choice([2, 3, 5, 6])
    a = [F(rng.randint(0, den), den) for _ in range(n)]       # square roots in [0,1]
    c = [F(rng.randint(0, den), den) for _ in range(n)]
    ba, bc = b_of_roots(a), b_of_roots(c)
    good &= abs(ba - bc) <= 2 * 1 * sum(abs(x - y) for x, y in zip(a, c))      # sqrt(M)=1
    dec = [min(x, y) for x, y in zip(a, c)]
    good &= b_of_roots(dec) <= min(ba, bc)
    if n > 2:
        good &= b_of_roots(a[:-1]) <= ba
check("C6 (F5) |b(a)-b(c)| <= 2 sqrt(M) sum|sqrt a_i - sqrt c_i| and (F1) monotonicity, 400 random exact cases", good)

# ------------------------------------------------------------ C7 uniform template, rigorous enclosure of b_n
SC = 10 ** 12
enc = {}
for n in range(2, 11):
    Wlo = [[isqrt(i * j * SC * SC) for j in range(1, n + 1)] for i in range(1, n + 1)]
    Wup = [[w if w * w == i * j * SC * SC else w + 1 for j, w in zip(range(1, n + 1), row)]
           for i, row in zip(range(1, n + 1), Wlo)]
    lo, _ = bmin([1] * n, Wlo)     # exact min over all orders of the lower spans  <= b_n * n * SC
    up, order = bmin([1] * n, Wup)  # an upper bound (any order's upper span)     >= b_n * n * SC
    enc[n] = (F(lo, n * SC), F(up, n * SC), [t + 1 for t in order])
    print(f"    uniform n={n}: b_n in [{float(enc[n][0]):.12f}, {float(enc[n][1]):.12f}] width {float(enc[n][1]-enc[n][0]):.1e}"
          f" order {enc[n][2]}")
with open("uniform_b_enclosures.json", "w") as fh:
    json.dump({str(n): [str(v[0]), str(v[1]), v[2]] for n, v in enc.items()}, fh, indent=1)
PI_LO, PI_UP = F(314159265358, 10 ** 11), F(314159265359, 10 ** 11)   # 3.14159265358 < pi < 3.14159265359
CL, CU = F(1405694688, 10 ** 10), F(140958576058, 10 ** 12)
obs = all(enc[n][1] - n * PI_LO * CL < F(-17, 100) for n in range(2, 11))
check("C7a note Section 7 observation b_n - nE < -0.17 for the uniform law, 2<=n<=10 "
      "(rigorous given the imported bound E > pi*0.1405694688)", obs)
lowc = all(enc[n][0] - n * PI_UP * CU >= -1 for n in range(2, 11))
print("    uniform: upper bounds for b_n - nE:", [round(float(enc[n][1] - n * PI_LO * CL), 4) for n in range(2, 11)])
print("    uniform: lower bounds for b_n - nE:", [round(float(enc[n][0] - n * PI_UP * CU), 4) for n in range(2, 11)])
check("C7b lower side b_n - nE >= -1 for the uniform law, 2<=n<=10 (given the imported bound E < pi*0.140958576058)", lowc)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
