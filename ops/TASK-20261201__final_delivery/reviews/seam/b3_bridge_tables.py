"""Item B dependency: exact (Fraction-only) re-verification of the endpoint
bridges for k = 4, 5, 6 as displayed in RADIUS{4,5,6}_SEAM_ONSET.md.

The markdown tables are read as DATA (the object under review).  For each
note: the first table is the 'upper' table (q_e > s_e at n = s_k-1), the
second the 'lower' table (q_e < s_e at n = s_k).  Checked exactly:
  - rows are exactly the referee's own cycle sigma_{k,n} in cyclic order;
  - displayed s_e^2 = ab/((r+a)(r+b)) and the displayed margin, with sign;
  - upper: q_e <= u_max, sum(q + g q^3) < bound < pi, with the referee's own
    proof of asin(u) < u + g u^3 on (0,u_max]:  1/sqrt(1-u^2) < 1+3g u^2
    <=> (1+3g u^2)^2 (1-u^2) > 1, checked as a polynomial inequality by
    Sturm on (0,u_max];
  - lower: sum(q) > 22/7 > pi;
  - threshold sides: sign(kappa_{k,n} - 1/r) by exact squares.
pi bounds: 3 < pi (Leibniz partial sum 33976/45045 < pi/4 has remainder of
fixed sign), 333/106 < 1231847548/392109375 < pi (Machin, as displayed in the
radius-6 note; recomputed here), pi < 22/7 (Dalzell integral).
"""
import re, sys
from fractions import Fraction as Fr
import sympy as sp

sys.path.insert(0, ".")
ROOT = sys.argv[1]
ok_all = True


def gate(name, cond, extra=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" :: " + str(extra) if extra != "" else ""))


def rank_cycle(N):
    H = (N + 1) // 2
    A, B = [], []
    for lst, off in ((A, 1), (B, 2)):
        j = 0
        while True:
            added = False
            if off + 2 * j <= H:
                lst.append(off + 2 * j); added = True
            if N - off - 2 * j > H:
                lst.append(N - off - 2 * j); added = True
            if not added:
                break
            j += 1
    return A + B[::-1] + [N]


def cyc_edges(k, n):
    c = [k + i - 1 for i in rank_cycle(n - k + 1)]
    return [frozenset((c[i], c[(i + 1) % len(c)])) for i in range(len(c))]


def tables(path):
    rows, cur = [], None
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*`\((\d+),(\d+)\)`\s*\|\s*`([\d/]+)`\s*\|\s*`([\d/]+)`\s*\|\s*`([\d/]+)`\s*\|", line)
        if m:
            if cur is None:
                cur = []
            cur.append((int(m[1]), int(m[2]), Fr(m[3]), Fr(m[4]), Fr(m[5])))
        elif cur is not None and not line.startswith("|"):
            rows.append(cur); cur = None
    return rows


def cyclic_equal(E1, E2):
    n = len(E1)
    if n != len(E2):
        return False
    for rev in (E2, E2[::-1]):
        for s in range(n):
            if all(E1[i] == rev[(i + s) % n] for i in range(n)):
                return True
    return False


# pi bounds
leib = sum(Fr((-1) ** j, 2 * j + 1) for j in range(8))
gate("pi/4 > 33976/45045 > 3/4 (even Leibniz partial sum)", leib == Fr(33976, 45045) and leib > Fr(3, 4))
S = lambda m, z: sum(Fr((-1) ** j) * z ** (2 * j + 1) / (2 * j + 1) for j in range(m))
pl = 4 * (4 * S(4, Fr(1, 5)) - Fr(1, 239))
gate("pi > 4(4 S_4(1/5) - 1/239) = 1231847548/392109375 > 333/106", pl == Fr(1231847548, 392109375) and pl > Fr(333, 106))
xx = sp.symbols("x")
gate("76/25 < 333/106", Fr(76, 25) < Fr(333, 106))
gate("22/7 - pi = int_0^1 x^4(1-x)^4/(1+x^2) (sympy exact)",
     sp.simplify(sp.integrate(xx**4 * (1 - xx) ** 4 / (1 + xx**2), (xx, 0, 1)) - (sp.Rational(22, 7) - sp.pi)) == 0)

u = sp.symbols("u")
cases = {
    4: dict(r=Fr(50), n=(20, 21), g=Fr(1, 5), umax=Fr(1, 3), bound=Fr(76, 25),   # note uses 76/25 < pi (octagon); here 76/25 < 333/106 < pi
        total=Fr(47493609, 15625000), low=Fr(159, 50)),
    5: dict(r=Fr(75), n=(24, 25), g=Fr(1, 5), umax=Fr(1, 3), bound=Fr(3), total=Fr(14962647891, 5000000000), low=Fr(63, 20)),
    6: dict(r=Fr(211, 2), n=(29, 30), g=Fr(7, 40), umax=Fr(3, 20), bound=Fr(333, 106),
            total=Fr(12564579832327, 4000000000000), low=Fr(159, 50)),
}
for k, cs in cases.items():
    r = cs["r"]
    tb = tables(f"{ROOT}/research/RADIUS{k}_SEAM_ONSET.md")
    gate(f"k={k}: two tables found with {[len(x) for x in tb]} rows", len(tb) == 2)
    up, lo = tb
    for tab, n, kind in ((up, cs["n"][0], "upper"), (lo, cs["n"][1], "lower")):
        E = cyc_edges(k, n)
        gate(f"k={k} n={n}: table rows = sigma_(k,n) in cyclic order ({len(E)} edges)",
             cyclic_equal(E, [frozenset((a, b)) for a, b, *_ in tab]))
        good = True
        for a, b, s2, q, mg in tab:
            true_s2 = Fr(a * b) / ((r + a) * (r + b))
            m = (q * q - true_s2) if kind == "upper" else (true_s2 - q * q)
            good &= (s2 == true_s2) and (mg == m) and (m > 0) and (q > 0)
        gate(f"k={k} n={n}: every displayed s_e^2 and margin exact, margin > 0, direction {kind}", good,
             f"min margin {min(t[4] for t in tab)}")
        if kind == "upper":
            g = cs["g"]
            qmax = max(t[3] for t in tab)
            tot = sum(t[3] + g * t[3] ** 3 for t in tab)
            pol = sp.Poly(sp.expand(((1 + 3 * sp.Rational(g.numerator, g.denominator) * u**2) ** 2 * (1 - u**2) - 1) / u**2), u, domain="QQ")
            um = sp.Rational(cs["umax"].numerator, cs["umax"].denominator)
            lemma = pol.count_roots(0, um) == 0 and pol.eval(um) > 0
            gate(f"k={k}: asin(u) < u+{g}u^3 on (0,{cs['umax']}] (derivative inequality, Sturm)", lemma)
            gate(f"k={k} n={n}: q_max={qmax} <= {cs['umax']}, sum(q+g q^3) = displayed total < {cs['bound']} < pi",
                 qmax <= cs["umax"] and tot == cs["total"] and tot < cs["bound"], f"{cs['bound']}-total = {cs['bound']-tot}")
        else:
            tot = sum(t[3] for t in tab)
            gate(f"k={k} n={n}: sum(q) = {tot} > 22/7 > pi", tot == cs["low"] and tot > Fr(22, 7))
    for n, want in ((cs["n"][0], -1), (cs["n"][1], 1)):
        h = Fr(1, k) + Fr(1, n) + Fr(1, n - 1) - 1 / r
        v = 4 * Fr(2 * n + k - 1, k * n * (n - 1))
        al = Fr(1, n) + Fr(1, n - 1)
        pos = (Fr(1, k) + al) ** 2 > v and n >= 4 * k + 1
        gate(f"k={k} n={n}: kappa>0 and sign(kappa-1/r) = {want:+d}  (T {'>' if want<0 else '<'} r)",
             h > 0 and pos and ((h * h > v) - (h * h < v)) == want, f"h^2-v = {h*h-v}")
print("\nALL GATES PASS" if ok_all else "\nSOME GATE FAILED")
