"""Item B, adversarial numerical stress test of SUPNICK_SEAM_SEQUENCES.md with
rigorous Arb balls (128 bits), using the referee's own certified root
enclosures from a1_full.json (D = R - T and S = sum sqrt(ab) at n = 4k+5,
4k+6).  Every reported inequality is a certified ball comparison.

Checks, for every integer k in the available range:
  (7)   F - 4/15 < S < F + 3/16
  (10)  X - L/2 - 1/2 < R < X - L/2 + 2,  X = S/pi
  (11)  a < D_c(k) - V_c(k) < b
  (1)   D_5(k+1) < D_5(k),  D_6(k+1) > D_6(k)
  sign  D_5(k) < 0 < D_6(k)
and, on a grid of real k (t = 1/k in (0,1/6]), the derivative bounds
  (14)  |dT/dk - (2 a_c k + b_c)| < 1/8
  (19)  0 <= F'/pi - (alpha k + beta c + gamma) < 3/320
  (12)  V_5' < -8/3, V_6' > 8/3.
Reports the smallest slack of each (as an Arb lower bound) and where it
occurs; also reports, for information, what happens for k < 6.
"""
import json, sys
from flint import arb, ctx
ctx.prec = 128
import seamlib as L

data = json.load(open(sys.argv[1]))
recs = {(r["k"], r["n"]): r for r in data["records"]}
KMAX = data["summary"]["KMAX"]
pi = arb.pi()


def ball(lo, hi):
    return arb(lo).union(arb(hi))


def F_closed(k, c):
    k = arb(k); n = 4 * k + c; Lg = 5 * k + c; d = 3 * k + c
    w0 = (k * n).sqrt()
    J = d / 2 * w0 + Lg * Lg / 4 * (d / Lg).asin()
    return J + w0


def T_real(k, c):
    k = arb(k); n = 4 * k + c
    kap = 1 / k + 1 / n + 1 / (n - 1) - 2 * ((2 * n + k - 1) / (k * n * (n - 1))).sqrt()
    return 1 / kap


def V(k, c):
    return F_closed(k, c) / pi - (5 * arb(k) + c) / 2 - T_real(k, c)


a_const = -arb(1) / 2 - 4 / (15 * pi)
b_const = 2 + 3 / (16 * pi)
stats = {}


def upd(name, slack, where):
    """slack must be certified > 0; keep the smallest lower bound."""
    ok = bool(slack > 0)
    lb = float(slack.lower())
    s = stats.setdefault(name, {"ok": True, "min_slack_lb": float("inf"), "at": None, "fail": []})
    if not ok:
        s["ok"] = False; s["fail"].append(where)
    if lb < s["min_slack_lb"]:
        s["min_slack_lb"] = lb; s["at"] = where


D = {}
for dom, krange in (("k>=6", range(6, KMAX + 1)), ("k<6 (outside the note's domain, info only)", range(1, 6))):
    for k in krange:
        for c in (5, 6):
            n = 4 * k + c
            r = recs[(k, n)]
            Rb = ball(float.fromhex(r["lo"]), float.fromhex(r["hi"]))
            Sb = ball(r["S_lo"], r["S_hi"])
            Db = ball(r["D_lo"], r["D_hi"])
            D[(k, c)] = Db
            F = F_closed(k, c)
            X = Sb / pi
            Lg = 5 * k + c
            tag = lambda s: f"{s} [{dom}]"
            upd(tag("(7) S-(F-4/15)>0"), Sb - (F - arb(4) / 15), (k, c))
            upd(tag("(7) (F+3/16)-S>0"), F + arb(3) / 16 - Sb, (k, c))
            upd(tag("(10) R-(X-L/2-1/2)>0"), Rb - (X - arb(Lg) / 2 - arb(1) / 2), (k, c))
            upd(tag("(10) (X-L/2+2)-R>0"), X - arb(Lg) / 2 + 2 - Rb, (k, c))
            Vc = V(k, c)
            upd(tag("(11) (D-V)-a>0"), Db - Vc - a_const, (k, c))
            upd(tag("(11) b-(D-V)>0"), b_const - (Db - Vc), (k, c))
            upd(tag("(9) 12X+9-(L-1)^2>0"), 12 * X + 9 - (Lg - 1) ** 2, (k, c))
            if k >= 6:
                upd(tag("-D_5>0" if c == 5 else "D_6>0"), -Db if c == 5 else Db, (k, c))
for k in range(1, KMAX):
    dom = "k>=6" if k >= 6 else "k<6 (info only)"
    upd(f"(1) D_5(k)-D_5(k+1)>0 [{dom}]", D[(k, 5)] - D[(k + 1, 5)], k)
    upd(f"(1) D_6(k+1)-D_6(k)>0 [{dom}]", D[(k + 1, 6)] - D[(k, 6)], k)

# ---- derivative bounds on a real grid ------------------------------------
def dT_exact(k, c):
    """dT/dk from the closed formula, differentiated by hand independently of (15):
    T = 1/kappa, kappa(k) = 1/k + 1/n + 1/(n-1) - 2 sqrt(g), g=(2n+k-1)/(k n (n-1)), n=4k+c."""
    k = arb(k); n = 4 * k + c
    num = 2 * n + k - 1; den = k * n * (n - 1)
    g = num / den
    dnum = arb(9)
    dden = n * (n - 1) + k * 4 * (n - 1) + k * n * 4
    dg = (dnum * den - num * dden) / (den * den)
    dkap = -1 / (k * k) - 4 / (n * n) - 4 / ((n - 1) * (n - 1)) - dg / g.sqrt()
    kap = 1 / k + 1 / n + 1 / (n - 1) - 2 * g.sqrt()
    return -dkap / (kap * kap)


def dF_exact(k, c):
    k = arb(k); n = 4 * k + c; Lg = 5 * k + c
    w0 = (k * n).sqrt()
    return 3 * w0 + arb(5) / 2 * Lg * ((n - k) / Lg).asin() + (8 * k + c) / (2 * w0)


ctx.prec = 256   # the large-k grid points suffer cancellation in kappa and in e; 256 bits is ample (signs are certified)
pi = arb.pi()
u = (arb(3) / 5).asin()
alpha = (6 + arb(25) / 2 * u) / pi; beta = (2 + arb(5) / 2 * u) / pi; gamma = 2 / pi
ab = {5: (arb(8) / 3, arb(61) / 36), 6: (arb(24) / 11, arb(2447) / 1452)}
grid = [arb(6) + arb(j) / 64 for j in range(0, 64 * 200)] + [arb(10) ** e * m for e in range(3, 13) for m in (1, 2, 5)]
for kv in grid:
    for c in (5, 6):
        a_c, b_c = ab[c]
        dT = dT_exact(kv, c)
        upd(f"(14) dT/dk-(2a k+b-1/8)>0 c={c}", dT - (2 * a_c * kv + b_c - arb(1) / 8), float(kv))
        upd(f"(14) (2a k+b+1/8)-dT/dk>0 c={c}", 2 * a_c * kv + b_c + arb(1) / 8 - dT, float(kv))
        e = dF_exact(kv, c) / pi - (alpha * kv + beta * c + gamma)
        upd(f"(19) e>=0 (certified e>-1e-40) c={c}", e + arb(10) ** -40, float(kv))
        upd(f"(19) 3/320-e>0 c={c}", arb(3) / 320 - e, float(kv))
        Vp = dF_exact(kv, c) / pi - arb(5) / 2 - dT
        if c == 5:
            upd("(12) -8/3-V_5'>0", -arb(8) / 3 - Vp, float(kv))
        else:
            upd("(12) V_6'-8/3>0", Vp - arb(8) / 3, float(kv))
ctx.prec = 128
pi = arb.pi()

# ---- radius-6 bridge, chain sides, directly ------------------------------
for n, want in ((29, "<"), (30, ">")):
    E = L.checked_edges(6, n)
    Cv = L.C_arb(E, arb(211) / 2)
    cond = (Cv < 2 * pi) if want == "<" else (Cv > 2 * pi)
    print(f"radius-6 bridge: C_(6,{n})(211/2) {want} 2pi : {bool(cond)}   C-2pi = {(Cv-2*pi).str(12)}")
for (k, n, r, want) in ((4, 20, 50, "<"), (4, 21, 50, ">"), (5, 24, 75, "<"), (5, 25, 75, ">")):
    E = L.checked_edges(k, n)
    Cv = L.C_arb(E, arb(r))
    cond = (Cv < 2 * pi) if want == "<" else (Cv > 2 * pi)
    T = 1 / L.kappa_arb(k, n)
    tc = (T > r) if want == "<" else (T < r)
    print(f"radius-{k} bridge: C_({k},{n})({r}) {want} 2pi : {bool(cond)};  T_({k},{n}) {'>' if want=='<' else '<'} {r}: {bool(tc)}")
print(f"T_(6,29) > 211/2: {bool(1/L.kappa_arb(6,29) > arb(211)/2)};  T_(6,30) < 211/2: {bool(1/L.kappa_arb(6,30) < arb(211)/2)}")

print()
allok = True
for name in sorted(stats):
    s = stats[name]
    info = "k<6" in name
    if not info:
        allok &= s["ok"]
    print(f"{'ok  ' if s['ok'] else ('info' if info else 'FAIL')} {name:58s} min slack >= {s['min_slack_lb']:.6g} at {s['at']}"
          + (f"  not-certified at {s['fail'][:8]}" if s["fail"] else ""))
print("\nALL IN-DOMAIN CHECKS CERTIFIED" if allok else "\nSOME IN-DOMAIN CHECK NOT CERTIFIED")
