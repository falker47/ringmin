"""From-scratch exact check of the worked word-LP example for square radii
(sections/worked_lp_example.tex, Table 'worked-lp-example'; LP (eq:lp) of sections/words.tex).

LP:  lambda_{k,r} = min (1/r) sum_w p_w l(w),  p >= 0, sum p = 1, sum_w p_w c_j(w) = r/k (j=1..k)
Dual certificate (words.tex): any y_0, y_j with y_0 + sum_j y_j c_j(w) <= l(w)/r for EVERY word
gives lambda >= y_0 + (r/k) sum_j y_j   [weak duality: multiply by p_w >= 0 and sum].
Types: v_j = (j/k)^2, edge sqrt(v_i v_j) = i j / k^2, so k^2 l(w) is an integer.

All verdict-supporting arithmetic is exact (int / Fraction).  scipy (float) is used ONLY to
propose candidate optimal solutions for rows whose certificates the paper does not print; the
proposals are then rationalised and certified exactly on all k^r words.
"""
import itertools
import sys
from fractions import Fraction as Fr

OK = True


def report(name, cond):
    global OK
    if not cond:
        OK = False
    print(f"  [{'ok' if cond else 'FAIL'}] {name}")


def scaled_span(word):
    """k^2 * l(w) by the recurrence x_1=0, x_i = max_{j<i} (x_j + w_i w_j)  (all predecessors)."""
    x = [0]
    for i in range(1, len(word)):
        wi = word[i]
        x.append(max(x[j] + wi * word[j] for j in range(i)))
    return x[-1]


def all_words(k, r):
    return itertools.product(range(1, k + 1), repeat=r)


def counts(word, k):
    c = [0] * k
    for a in word:
        c[a - 1] += 1
    return c


def check_primal(k, r, primal):
    """primal: list of (word tuple, printed scaled span or None, Fraction p).  Returns objective or None."""
    tot = sum(p for _, _, p in primal)
    if tot != 1 or any(p < 0 for _, _, p in primal):
        return None
    for j in range(1, k + 1):
        if sum(p * w.count(j) for w, _, p in primal) != Fr(r, k):
            return None
    for w, sp_, _ in primal:
        if len(w) != r or (sp_ is not None and scaled_span(w) != sp_):
            return None
    return sum(p * Fr(scaled_span(w), k * k) for w, _, p in primal) / r


def check_dual(k, r, y0, y):
    """exact feasibility on all k^r words; returns (feasible, value, n_words, n_tight, first violation)."""
    nw = ntight = 0
    viol = None
    for w in all_words(k, r):
        nw += 1
        lhs = y0 + sum(y[a - 1] for a in w)
        rhs = Fr(scaled_span(w), k * k * r)
        if lhs > rhs and viol is None:
            viol = (w, lhs, rhs)
        if lhs == rhs:
            ntight += 1
    return viol is None, y0 + Fr(r, k) * sum(y), nw, ntight, viol


# ------------------------------------------------------------------ printed example k = r = 6
print("1. printed example k=r=6")
k = r = 6
W = lambda s: tuple(int(ch) for ch in s)
primal = [(W("511135"), 30, Fr(1, 6)), (W("612326"), 36, Fr(1, 2)), (W("534445"), 79, Fr(1, 3))]
for w, sp_, p in primal:
    print(f"     word {''.join(map(str, w))}: 36*l = {scaled_span(w)} (printed {sp_}), p = {p}")
report("probabilities sum to one", sum(p for *_, p in primal) == 1)
report("mean count of each index is one (balance r/k = 1)",
       all(sum(p * w.count(j) for w, _, p in primal) == 1 for j in range(1, 7)))
pv = check_primal(k, r, primal)
report(f"primal feasible with printed spans; objective = {pv}", pv == Fr(37, 162))
batch = [w for (w, _, p), mult in zip(primal, (1, 3, 2)) for _ in range(mult)]
report("batch of 1,3,2 copies is balanced (each index exactly 6 times in 6 words)",
       all(sum(w.count(j) for w in batch) == 6 for j in range(1, 7)) and len(batch) == 6)
report("'path through 5,3,5 already costs 30/36' and equals the span of 511135; adjacent-only chain would give 25",
       5 * 3 + 3 * 5 == 30 == scaled_span(W("511135")) and sum(a * b for a, b in zip(W("511135"), W("511135")[1:])) == 25)
y = [Fr(v, 648) for v in (-9, -8, 13, 40, 52, 60)]
feas, dv, nw, ntight, viol = check_dual(k, r, Fr(0), y)
report(f"dual feasible on all {nw} = 6^6 words (tight on {ntight}); value = {dv}", feas and nw == 6**6 and dv == Fr(37, 162))
# the printed integer form: sum_j (648 y_j) c_j(w) <= 3 * (36 l(w))
Y = (-9, -8, 13, 40, 52, 60)
report("printed integer check sum(648 y_j) c_j(w) <= 3 (36 l(w)) on all words",
       all(sum(Y[a - 1] for a in w) <= 3 * scaled_span(w) for w in all_words(6, 6)))
report("primal support words are dual-tight (complementary slackness)",
       all(sum(Y[a - 1] for a in w) == 3 * scaled_span(w) for w, *_ in primal))
lam66 = Fr(37, 162)
report("primal value = dual value = 37/162  => lambda_{6,6} = 37/162 certified optimal", pv == dv == lam66)
report("bracket [lambda-1/k, lambda+1/r] = [5/81, 32/81]", (lam66 - Fr(1, 6), lam66 + Fr(1, 6)) == (Fr(5, 81), Fr(32, 81)))

# ------------------------------------------------------------------ negative controls
print("2. negative controls (each must be rejected)")
y_bad = list(y); y_bad[5] += Fr(1, 648)
report("dual with 648*y_6 = 61: infeasible", not check_dual(6, 6, Fr(0), y_bad)[0])
y_bad = list(y); y_bad[0] += Fr(1, 648)
report("dual with 648*y_1 = -8: infeasible", not check_dual(6, 6, Fr(0), y_bad)[0])
report("dual with y_0 = +1/6480: infeasible", not check_dual(6, 6, Fr(1, 6480), y)[0])
bad = [(W("511135"), 29, Fr(1, 6)), primal[1], primal[2]]
report("primal with a wrong span (29 instead of 30): rejected", check_primal(6, 6, bad) is None)
bad = [(W("511135"), 30, Fr(1, 3)), (W("612326"), 36, Fr(1, 3)), primal[2]]
report("primal with probabilities (1/3,1/3,1/3): unbalanced, rejected", check_primal(6, 6, bad) is None)
bad = [(W("511136"), None, Fr(1, 6)), primal[1], primal[2]]
report("primal with a corrupted word: rejected", check_primal(6, 6, bad) is None)
# a claimed optimum below the truth cannot be certified: any feasible primal has value >= dual value
report("claim lambda_{6,6} = 37/162 - 1/1000 contradicts the certified dual value", lam66 - Fr(1, 1000) < dv)
# adjacent-only span model would change the spans (shows the all-predecessor rule matters)
adj = lambda w: sum(a * b for a, b in zip(w, w[1:]))
nd = sum(1 for w in all_words(6, 6) if adj(w) != scaled_span(w))
print(f"     [info] words whose span differs from the adjacent-only chain: {nd} of {6**6}")
report("with adjacent-only spans the printed dual is NOT feasible (control on the span model)",
       not all(sum(Y[a - 1] for a in w) <= 3 * adj(w) for w in all_words(6, 6)))

# ------------------------------------------------------------------ own solution of each table row
print("3. table rows: own LP solution (float proposal) + exact certification")


def own_lp(k, r):
    import numpy as np
    from scipy.optimize import linprog
    best = {}
    for w in all_words(k, r):
        c = tuple(counts(w, k))
        s = scaled_span(w)
        if c not in best or s < best[c][0]:
            best[c] = (s, w)
    keys = sorted(best)
    cost = np.array([best[c][0] / (k * k * r) for c in keys])
    Aeq = np.array([[c[j] for c in keys] for j in range(k)], dtype=float)
    beq = np.full(k, r / k)
    res = linprog(cost, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    assert res.status == 0
    # ---- rationalise the dual: y_0 = 0 (sum_j c_j = r makes y_0 redundant), y_j from the marginals
    yf = res.eqlin.marginals
    cands = []
    for den in (k * k * r * 2, k * k * r * 3, k * k * r * 6, k * k * r * 12, 10**4):
        cands.append([Fr(round(v * den), den) for v in yf])
    cert_dual = None
    for yq in cands:
        feas, val, nw, ntight, _ = check_dual(k, r, Fr(0), yq)
        if feas and (cert_dual is None or val > cert_dual[1]):
            cert_dual = (yq, val, nw, ntight)
    # ---- rationalise the primal: exact solve on the float support
    import sympy as sp
    supp = [i for i, v in enumerate(res.x) if v > 1e-9]
    M = sp.Matrix([[keys[i][j] for i in supp] for j in range(k)])
    rhs = sp.Matrix([sp.Rational(r, k)] * k)
    sol = M.gauss_jordan_solve(rhs)[0]
    free = sol.free_symbols
    sol = sol.subs({f: 0 for f in free})
    p = [Fr(int(sp.numer(v)), int(sp.denom(v))) for v in sol]
    prim = [(best[keys[i]][1], best[keys[i]][0], pi_) for i, pi_ in zip(supp, p) if pi_ != 0]
    pval = check_primal(k, r, prim)
    return res.fun, prim, pval, cert_dual


rows = {(4, 4): (Fr(7, 32), (Fr(-1, 32), Fr(15, 32)), Fr(1, 2)),
        (6, 4): (Fr(41, 216), (Fr(5, 216), Fr(95, 216)), Fr(5, 12)),
        (6, 6): (Fr(37, 162), (Fr(5, 81), Fr(32, 81)), Fr(1, 3))}
for (k, r), (lam_p, iv_p, wd_p) in rows.items():
    fval, prim, pval, cd = own_lp(k, r)
    print(f"   k={k}, r={r}: words {k**r}; float optimum {fval:.12f}")
    print(f"     own primal: {[(''.join(map(str, w)), s, str(p)) for w, s, p in prim]} value {pval}")
    if cd is None:
        report("own exact dual found", False)
        continue
    print(f"     own dual (y_0=0): {[str(v) for v in cd[0]]} value {cd[1]} (feasible on all {cd[2]} words, tight on {cd[3]})")
    report(f"exact primal value = exact dual value = printed lambda = {lam_p}", pval == cd[1] == lam_p)
    report(f"printed interval {iv_p[0]}..{iv_p[1]} = [lambda-1/k, lambda+1/r]", (lam_p - Fr(1, k), lam_p + Fr(1, r)) == iv_p)
    report(f"printed pi*width {wd_p} = 1/k+1/r", Fr(1, k) + Fr(1, r) == wd_p)
report("rows without LP values: widths 1/16+1/16 = 1/8, 1/64+1/64 = 1/32; 16^16 = 2^64",
       Fr(2, 16) == Fr(1, 8) and Fr(2, 64) == Fr(1, 32) and 16**16 == 2**64)
report("word counts 4^4=256, 6^4=1296, 6^6=46656", (4**4, 6**4, 6**6) == (256, 1296, 46656))
report("first lower endpoint -1/32 < 0 (vacuous, as stated)", Fr(-1, 32) < 0)
# statements comparing with other bounds (pi cancels): 1/6 > 5/81 ; upper witness: pi*C_2 < 0.0885813*pi < 32/81
report("Corollary profile-powers lower bound 1/6 > 5/81 (stronger, as stated)", Fr(1, 6) > Fr(5, 81))
report("Prop cert-upper bound stronger than 32/81: 0.088581212993*pi < 0.0886*3.15 < 32/81",
       Fr(886, 10000) * Fr(315, 100) < Fr(32, 81))
print("OVERALL:", "PASS" if OK else "FAIL")
sys.exit(0 if OK else 1)
