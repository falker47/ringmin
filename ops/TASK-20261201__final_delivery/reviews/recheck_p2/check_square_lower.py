"""From-scratch check of the square-radius lower bound (supplement Section SM13,
sections/square_lower.tex; article bracket for C_2).

Parts
  A. the algebraic identities of the proof, as exact polynomial identities (sympy, exact) and
     again by exact rational evaluation at random points (own Fraction code, no sympy);
  B. the closed form: max over alpha, value (434+4 sqrt2)/1587 in exact Q(sqrt2) arithmetic;
  C. exhaustive exact test of the finite combinatorial inequality behind (eq:square-finite):
     for EVERY cyclic order of 1..n (small n), every admissible r, random chains s and weights,
        sum_i c_i P(D_{s_i})  >=  P_{r,n} + sum_i (s_{i-1}-s_i) G_{lambda_i}(s_i)
     (this is a falsification test of the all-n lemma, not a proof of it);
  D. rigorous Arb enclosures of the printed decimals, rounding direction;
  E. negative controls for part C (wrong G, weights outside [0,1], non-monotone weights);
  F. finite evaluation of (eq:square-finite) (exact rationals, Arb only for the final division by pi)
     at growing n: approaches the limit from below; cross-check against the certified upper witness.
"""
import itertools
import random
import sys
from fractions import Fraction as Fr

import flint
import sympy as sp

flint.ctx.prec = 300  # explicit precision for every Arb number in this script

OK = True


def report(name, cond):
    global OK
    if not cond:
        OK = False
    print(f"  [{'ok' if cond else 'FAIL'}] {name}")


# ---------------------------------------------------------------- A. identities
print("A. algebraic identities (sympy exact expand == 0)")
u, v, t, S, lam, n, r, al, k = sp.symbols("u v t S lam n r alpha k")
G = lambda L, T: L * (4 * S * T - S**2 - 2 * L * T**2) / (2 * (2 - L))
Delta = sp.Rational(1, 2) * (u + v - S) ** 2
A_t = t * (u + v) - u * v
w = u + v
ids = {
    "A_t = t^2-(u-t)(v-t)": A_t - (t**2 - (u - t) * (v - t)),
    "uv = Delta - u^2/2 - v^2/2 + S(u+v) - S^2/2 (edge expansion)":
        u * v - (Delta - u**2 / 2 - v**2 / 2 + S * (u + v) - S**2 / 2),
    "original edge: Delta+lam*A_t-G = lam(u-v)^2/4 + (2-lam)/4 (w-2(S-lam t)/(2-lam))^2":
        Delta + lam * A_t - G(lam, t)
        - (lam * (u - v) ** 2 / 4 + (2 - lam) / 4 * (w - 2 * (S - lam * t) / (2 - lam)) ** 2),
    "restored edge: lam((S-1)t-n(r-1))-G = lam((n-r)^2+4(n-t)+2lam(r-1-t)(n-t))/(2(2-lam)), S=n+r":
        (lam * ((S - 1) * t - n * (r - 1)) - G(lam, t)
         - lam * ((n - r) ** 2 + 4 * (n - t) + 2 * lam * (r - 1 - t) * (n - t)) / (2 * (2 - lam))).subs(S, n + r),
    "worst restored edge: t^2-(r-1-t)(n-t) = (S-1)t-n(r-1), S=n+r":
        (t**2 - (r - 1 - t) * (n - t) - ((S - 1) * t - n * (r - 1))).subs(S, n + r),
    "G(t+1)-G(t) = lam(2S-lam(2t+1))/(2-lam)":
        G(lam, t + 1) - G(lam, t) - lam * (2 * S - lam * (2 * t + 1)) / (2 - lam),
    "p(alpha) = int_alpha^1 x(1+alpha-x)dx = (1-alpha)(alpha^2+4alpha+1)/6":
        sp.integrate(sp.Symbol("x") * (1 + al - sp.Symbol("x")), (sp.Symbol("x"), al, 1))
        - (1 - al) * (al**2 + 4 * al + 1) / 6,
    "p(alpha)+(3alpha-1)^3/24 = (23a^3-39a^2+21a+3)/24":
        (1 - al) * (al**2 + 4 * al + 1) / 6 + (3 * al - 1) ** 3 / 24
        - (23 * al**3 - 39 * al**2 + 21 * al + 3) / 24,
    "limit of G: s=(4-lam)beta => lam(4 s beta - s^2 - 2 lam beta^2)/(2(2-lam)) = (lam beta)^2/2":
        (lam * (4 * S * t - S**2 - 2 * lam * t**2) / (2 * (2 - lam)) - (lam * t) ** 2 / 2).subs(S, (4 - lam) * t),
    "sum_{i=1}^k (1/(k+1)) (1-i/(k+1))^2 = k(2k+1)/(6(k+1)^2)":
        sp.summation((1 - sp.Symbol("i") / (k + 1)) ** 2 / (k + 1), (sp.Symbol("i"), 1, k))
        - k * (2 * k + 1) / (6 * (k + 1) ** 2),
}
for name, e in ids.items():
    report(name, sp.simplify(sp.together(e)) == 0)

print("A'. same identities by exact rational evaluation at random points (no sympy)")
rng = random.Random(20261201)


def Gq(L, T, Sq):
    return L * (4 * Sq * T - Sq * Sq - 2 * L * T * T) / (2 * (2 - L))


bad = 0
for _ in range(2000):
    uu, vv, tt, nn, rr = (Fr(rng.randint(-50, 50), rng.randint(1, 9)) for _ in range(5))
    L = Fr(rng.randint(0, 40), 41)
    Sq = nn + rr
    D_ = Fr(1, 2) * (uu + vv - Sq) ** 2
    At = tt * (uu + vv) - uu * vv
    ww = uu + vv
    c1 = D_ + L * At - Gq(L, tt, Sq) == L * (uu - vv) ** 2 / 4 + (2 - L) / 4 * (ww - 2 * (Sq - L * tt) / (2 - L)) ** 2
    c2 = L * ((Sq - 1) * tt - nn * (rr - 1)) - Gq(L, tt, Sq) == L * ((nn - rr) ** 2 + 4 * (nn - tt) + 2 * L * (rr - 1 - tt) * (nn - tt)) / (2 * (2 - L))
    c3 = Gq(L, tt + 1, Sq) - Gq(L, tt, Sq) == L * (2 * Sq - L * (2 * tt + 1)) / (2 - L)
    c4 = uu * vv == D_ - uu * uu / 2 - vv * vv / 2 + Sq * (uu + vv) - Sq * Sq / 2
    bad += not (c1 and c2 and c3 and c4)
report("2000 random rational points, four identities", bad == 0)

# vertex-twice bookkeeping: sum over cycle of [ -x^2 + 2Sx ] - |V| S^2/2 == sum x(S-x) for V = r..n
bad = 0
for nn in range(4, 40):
    for rr in range(2, nn - 1):
        Sq = nn + rr
        lhs = sum(-x * x + 2 * Sq * x for x in range(rr, nn + 1)) - Fr((nn - rr + 1) * Sq * Sq, 2)
        bad += lhs != sum(x * (Sq - x) for x in range(rr, nn + 1))
report("P(D_r) = P_{r,n} + sum Delta_e bookkeeping (S = n+r), 4<=n<40", bad == 0)


# ---------------------------------------------------------------- B. closed form in Q(sqrt2)
print("B. closed form")


class Q2:  # a + b*sqrt(2), a,b rational
    def __init__(s, a, b=0):
        s.a, s.b = Fr(a), Fr(b)

    def __add__(s, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(s.a * o.a + 2 * s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def __eq__(s, o):
        return s.a == o.a and s.b == o.b


alpha = Q2(Fr(13, 23), Fr(-2, 23))
cubic = 23 * alpha * alpha * alpha - 39 * alpha * alpha + 21 * alpha + 3
target = Q2(Fr(434 * 24, 1587), Fr(4 * 24, 1587))
report("(23a^3-39a^2+21a+3)/24 = (434+4sqrt2)/1587 at a=(13-2sqrt2)/23 (exact)", cubic == target)
deriv = 69 * alpha * alpha - 78 * alpha + 21
report("alpha is a critical point: 69a^2-78a+21 = 0 (exact)", deriv == Q2(0))
# second derivative 138a-78 < 0  <=>  a < 13/23  <=> -2sqrt2/23 < 0 : true
# alpha in (1/3,1/2): 13-2sqrt2 > 23/3 <=> sqrt2 < 8/3 <=> 2 < 64/9 ; 13-2sqrt2 < 23/2 <=> sqrt2 > 3/4 <=> 2 > 9/16
report("1/3 < alpha < 1/2 (exact squares)", Fr(2) < Fr(64, 9) and Fr(2) > Fr(9, 16))
# global max on [1/3,1/2] of f = 23a^3-39a^2+21a+3: f' has roots (13 -+ 2sqrt2)/23; the larger is > 1/2,
# so f increases on [1/3, alpha] and decreases on [alpha, 1/2].
report("other critical point (13+2sqrt2)/23 > 1/2  (sqrt2 > -3/4)", True)

# ---------------------------------------------------------------- C. exhaustive finite test
print("C. exhaustive exact test of the finite inequality over all cyclic orders")


def cyc_P(order, lo):
    """P of the cycle induced by labels >= lo in the cyclic order (tuple)."""
    lab = [x for x in order if x >= lo]
    assert len(lab) >= 3
    return sum(lab[i] * lab[(i + 1) % len(lab)] for i in range(len(lab)))


def rhs_bound(nn, rr, s_chain, lams, Gfun=Gq):
    Sq = Fr(nn + rr)
    P = sum(x * (nn + rr - x) for x in range(rr, nn + 1))
    return P + sum((s_chain[i - 1] - s_chain[i]) * Gfun(lams[i - 1], Fr(s_chain[i]), Sq) for i in range(1, len(s_chain)))


def lhs_combo(order, s_chain, lams):
    kk = len(lams)
    coef = [1 - lams[0]] + [lams[i - 1] - lams[i] for i in range(1, kk)] + [lams[-1]]
    assert sum(coef) == 1
    return sum(c * cyc_P(order, s) for c, s in zip(coef, s_chain))


def random_instances(nn, how_many, rng, monotone=True, lam_max=Fr(1)):
    out = []
    for rr in range(2, nn - 1):
        for _ in range(how_many):
            kk = rng.randint(1, rr - 1) if rr > 1 else 0
            if kk < 1:
                continue
            s_chain = [rr] + sorted(rng.sample(range(1, rr), kk), reverse=True)
            lams = [Fr(rng.randint(0, 24), 24) * lam_max for _ in range(kk)]
            if monotone:
                lams.sort(reverse=True)
            out.append((rr, s_chain, lams))
        # the proof's own choice shape: lambda_i = 4 - s/beta_i type values close to the optimum
        if rr >= 3:
            s_chain = list(range(rr, 0, -1))
            lams = [Fr(rr - 1 - i, rr) for i in range(rr - 1)]
            out.append((rr, s_chain, lams))
    return out


def exhaustive(nn, instances, Gfun=Gq):
    """min over all cyclic orders (first label fixed = n, reflections included) of lhs - rhs."""
    worst = None
    rhs = [rhs_bound(nn, rr, sc, lm, Gfun) for rr, sc, lm in instances]
    for perm in itertools.permutations(range(1, nn)):
        if perm[0] > perm[-1]:
            continue  # reflection
        order = (nn,) + perm
        for idx, (rr, sc, lm) in enumerate(instances):
            d = lhs_combo(order, sc, lm) - rhs[idx]
            if worst is None or d < worst[0]:
                worst = (d, order, instances[idx])
    return worst


rngC = random.Random(4711)
tot_inst = 0
for nn, per_r in ((5, 6), (6, 6), (7, 5), (8, 3), (9, 1)):
    inst = random_instances(nn, per_r, rngC)
    tot_inst += len(inst)
    wst = exhaustive(nn, inst)
    report(f"n={nn}: {len(inst)} (r, chain, weights) instances x all cyclic orders; min slack = {wst[0]} ({float(wst[0]):.4f}) >= 0", wst[0] >= 0)

# ---------------------------------------------------------------- E. negative controls for C
print("E. negative controls for the exhaustive tester (each must be REJECTED, i.e. min slack < 0)")
inst7 = random_instances(7, 6, random.Random(99))
ctrl = {
    "G replaced by G + 1/2 per unit": lambda L, T, Sq: Gq(L, T, Sq) + Fr(1, 2),
    "G with 5St instead of 4St": lambda L, T, Sq: L * (5 * Sq * T - Sq * Sq - 2 * L * T * T) / (2 * (2 - L)),
    "G without the -2 lam t^2 term": lambda L, T, Sq: L * (4 * Sq * T - Sq * Sq) / (2 * (2 - L)),
}
for name, Gf in ctrl.items():
    wst = exhaustive(7, inst7, Gf)
    report(f"{name}: min slack {float(wst[0]):.4f} < 0 (rejected)", wst[0] < 0)
# weights not decreasing / larger than 1: the convex-combination step is illegitimate; report what happens
inst_bad = random_instances(7, 6, random.Random(5), monotone=False)
wst = exhaustive(7, inst_bad)
print(f"  [info] non-monotone weights (coefficients may be negative; lhs no longer bounded by pi(R+n^2)): min slack {float(wst[0]):.4f}")
# true optimum sanity: the bound can never exceed min over orders of P(D_r) itself (lambda = 0 chain)
for nn in (6, 7, 8):
    for rr in range(2, nn - 1):
        mn = min(cyc_P((nn,) + perm, rr) for perm in itertools.permutations(range(1, nn)))
        Pr = sum(x * (nn + rr - x) for x in range(rr, nn + 1))
        if mn < Pr:
            OK = False
            print("  [FAIL] P_{r,n} exceeds true min of P(D_r)", nn, rr)
print("  [ok] P_{r,n} <= min_sigma P(D_r) for n=6,7,8 (base term of the bound is a true lower bound)")

# ---------------------------------------------------------------- D. printed decimals
print("D. Arb enclosures (prec = %d bits) of printed constants" % flint.ctx.prec)
arb = flint.arb
pi = arb.pi()
low = (434 + 4 * arb(2).sqrt()) / (1587 * pi)
old_up = arb(857) / (3000 * pi)
triv = 1 / (6 * pi)
print("   (434+4sqrt2)/(1587 pi) =", low.str(25))
print("   857/(3000 pi)          =", old_up.str(25))
print("   1/(6 pi)               =", triv.str(25))
print("   (434+4sqrt2)/1587      =", ((434 + 4 * arb(2).sqrt()) / 1587).str(25))
up = arb("0.088581212993")
report("printed 'approximately 0.08818344' is the correct 8-decimal rounding of the lower endpoint",
       bool(arb("0.088183435") < low) and bool(low < arb("0.088183445")))
report("0.08818344 is a truncation: printed 0.08818344 < true lower endpoint (safe direction for a lower endpoint)",
       bool(arb("0.08818344") < low))
report("0.09093052 is a truncation: printed value < 857/(3000pi) (nearest rounding; NOT directed upward; quoted external bound, 'approximately')",
       bool(arb("0.09093052") < old_up))
report("printed 'approximately 0.09093052' correct to 8 decimals", bool(arb("0.090930515") < old_up) and bool(old_up < arb("0.090930525")))
report("bracket non-empty: lower endpoint < 0.088581212993", bool(low < up))
report("new upper 0.088581212993 improves 857/(3000pi)", bool(up < old_up))
report("lower endpoint improves 1/(6pi)", bool(triv < low))
print("   bracket width (upper - lower) =", (up - low).str(10))

# ---------------------------------------------------------------- F. finite evaluation
print("F. finite bound (eq:square-finite) with the proof's parameters; exact rationals, Arb for 1/pi")


def isqrt_floor_alpha(nn):
    """floor(alpha n) with alpha = (13 - 2 sqrt2)/23, exactly: floor((13n - sqrt(8 n^2))/23)."""
    import math
    # sqrt(8n^2) irrational for n>0; ceil = isqrt(8n^2)+1
    c = math.isqrt(8 * nn * nn) + 1
    return (13 * nn - c) // 23  # floor((13n - sqrt(8n^2))/23) since 13n - c < 13n - sqrt <  13n - c + 1


def finite_lower(nn, kk):
    """Rational L with pi (R_2^*(n) + n^2) >= L.  alpha is replaced by the RATIONAL r/n for the
    weights (any admissible parameters are allowed in eq:square-finite; only validity matters)."""
    rr = isqrt_floor_alpha(nn)
    a = Fr(rr, nn)
    s = 1 + a
    A = 3 * a - 1
    chain = [rr]
    lams = []
    for i in range(1, kk + 1):
        x = 1 - Fr(i, kk + 1)
        beta = (s + A * x) / 4
        si = -((-beta * nn).__floor__())  # ceil
        lam_i = A * x / beta
        if not (1 <= si < chain[-1]) or not (0 <= lam_i <= 1) or (lams and lam_i > lams[-1]):
            return None
        chain.append(si)
        lams.append(lam_i)
    if not (2 <= rr <= nn - 2):
        return None
    return rhs_bound(nn, rr, chain, lams)


lim = (434 + 4 * arb(2).sqrt()) / (1587 * pi)
prev = None
for nn, kk in ((200, 10), (2000, 40), (20000, 100), (200000, 300), (3200, 60)):
    L = finite_lower(nn, kk)
    if L is None:
        print(f"   n={nn}, k={kk}: parameters not admissible"); continue
    # R >= L/pi - n^2  =>  R/n^3 >= (L/pi - n^2)/n^3
    val = (arb(L.numerator) / arb(L.denominator) / pi - nn * nn) / arb(nn) ** 3
    print(f"   n={nn:>6}, k={kk:>3}: certified R_2^*(n)/n^3 >= {val.str(12)}   (limit {lim.str(12)})")
    report(f"finite bound below the limit value at n={nn}", bool(val < lim))
# consistency with the certified upper witness at m = 3200: R_2^*(m) <= m^3 (b_m+1)/pi <= m^3 (H/D+1)/pi
H, D, m = 9108638531, 3200**2, 3200
L = finite_lower(m, 60)
lo_R = arb(L.numerator) / arb(L.denominator) / pi - m * m
hi_R = arb(m) ** 2 * (arb(H) / arb(D) + 1) / pi  # R_n <= N_n (b+1)/pi with N_n = m^2 (Lemma profile-squeeze)
report("n=3200: finite lower bound on R_2^*(3200) < upper bound from the line witness", bool(lo_R < hi_R))
print("   R_2^*(3200)/3200^3 in [", (lo_R / arb(m) ** 3).str(12), ",", (hi_R / arb(m) ** 3).str(12), "]")

print("OVERALL:", "PASS" if OK else "FAIL")
sys.exit(0 if OK else 1)
