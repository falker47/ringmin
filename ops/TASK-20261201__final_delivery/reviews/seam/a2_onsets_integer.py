"""Item A, second referee recomputation WITHOUT Arb: pure Python integers.

Rigorous fixed-point interval arithmetic (scale 2^P, P=192, directed
rounding by floor/ceil integer division and math.isqrt).  No third-party
package is imported; math floats are used only to *propose* a root bracket.

For 1 <= k <= KMAX and n in [max(k+2, 4k-2), 4k+8] (plus the full window
k+2 <= n <= 4k+40 for k <= KFULL) it certifies
    C_{k,n}(lo) > 2 pi > C_{k,n}(hi)     (so lo < R_{k,n} < hi),
and the sign of Delta_{k,n} on [lo,hi] through monotonicity of theta_R in R:
    theta_hi(n,k)+theta_hi(k,n-1)-theta_lo(n,n-1) <= Delta <=
    theta_lo(n,k)+theta_lo(k,n-1)-theta_hi(n,n-1).
theta_R(a,b) = 4 atan(w), w = tan(theta/4), obtained from
    z = tan(theta/2) = sqrt(ab/(R(R+a+b)))  [manuscript (A.12)],
    w = z/(1+sqrt(1+z^2)),  then one more halving, then the alternating
    Taylor series of atan (truncation sign fixed by parity).
Usage: python a2_onsets_integer.py KMAX KFULL NPROC
"""
import sys, math, json, time
from fractions import Fraction as Fr
from multiprocessing import Pool

P = 192
ONE = 1 << P


def rank_cycle(N):
    H = (N + 1) // 2
    A, B = [], []
    for lst, off in ((A, 1), (B, 2)):
        j = 0
        while True:
            added = False
            lowv = off + 2 * j
            if lowv <= H:
                lst.append(lowv); added = True
            highv = N - off - 2 * j
            if highv > H:
                lst.append(highv); added = True
            if not added:
                break
            j += 1
    return A + B[::-1] + [N]


def edges(k, n):
    N = n - k + 1
    cyc = [k + i - 1 for i in rank_cycle(N)]
    assert sorted(cyc) == list(range(k, n + 1))
    i = cyc.index(k)
    assert {cyc[i - 1], cyc[(i + 1) % N]} == {n - 1, n}
    return [(cyc[i], cyc[(i + 1) % N]) for i in range(N)]


# ---- directed-rounding fixed point on nonnegative numbers ----------------
def sqrt_lo(x):          # x scaled by 2^P -> floor sqrt scaled by 2^P
    return math.isqrt(x << P)


def sqrt_hi(x):
    r = math.isqrt(x << P)
    return r if r * r == (x << P) else r + 1


def div_lo(a, b):
    return (a << P) // b


def div_hi(a, b):
    return -((-(a << P)) // b)


def atan_taylor(wl, wh):
    """[lower, upper] for atan on [wl, wh] subset [0, 1/2], alternating series."""
    assert 0 <= wl <= wh <= ONE // 2
    # lower bound: even number of terms of the series at wl, each + term rounded down, - term rounded up
    def series(w, lower):
        # maintain bounds pl <= w^(2j+1) <= ph
        pl = ph = w
        w2l = (w * w) >> P
        w2h = -((-(w * w)) >> P)
        tot = 0
        j = 0
        while True:
            d = 2 * j + 1
            if j % 2 == 0:
                tot += (pl // d) if lower else -((-ph) // d)
            else:
                tot -= -((-ph) // d) if lower else (pl // d)
            j += 1
            pl = (pl * w2l) >> P
            ph = -((-(ph * w2h)) >> P)
            # stop once the terms are below resolution AND parity gives the right truncation sign
            if ph <= 1 and ((j % 2 == 0) if lower else (j % 2 == 1)):
                break
            if j > 5000:
                raise AssertionError("series too long")
        return tot
    return series(wl, True), series(wh, False)


def halve(zl, zh):
    """tan(x/2) from tan(x): z/(1+sqrt(1+z^2)), increasing in z."""
    lo = div_lo(zl, ONE + sqrt_hi(ONE + -((-(zl * zl)) >> P)))
    hi = div_hi(zh, ONE + sqrt_lo(ONE + ((zh * zh) >> P)))
    # monotone increasing in z; rounding: numerator exact, denominator rounded the safe way
    return lo, hi


def half_theta(a, b, Rnum, Rden):
    """[lower, upper] (scaled) for theta_R(a,b)/2 = atan sqrt(ab/(R(R+a+b))), R = Rnum/Rden exact."""
    num = a * b * Rden * Rden
    den = Rnum * (Rnum + (a + b) * Rden)
    z2l = (num << P) // den
    z2h = -((-(num << P)) // den)
    zl, zh = sqrt_lo(z2l), sqrt_hi(z2h)
    wl, wh = halve(zl, zh)
    wl, wh = halve(wl, wh)          # now tan(theta/8) < tan(pi/16) < 1/2
    al, ah = atan_taylor(wl, wh)
    return 4 * al, 4 * ah


def pi_bounds():
    a5 = atan_taylor(ONE // 5, -((-ONE) // 5))
    a239 = atan_taylor(ONE // 239, -((-ONE) // 239))
    return 16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0]


PI_LO, PI_HI = pi_bounds()


def float_root(E):
    sq = [math.sqrt(a * b) for a, b in E]
    ss = [a + b for a, b in E]

    def C(R):
        return 2 * math.fsum(math.atan(q / math.sqrt(R * (R + s))) for q, s in zip(sq, ss))
    lo, hi = 1e-6, 1.0
    while C(hi) > 2 * math.pi:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid == lo or mid == hi:
            break
        if C(mid) > 2 * math.pi:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def one(args):
    k, n = args
    E = edges(k, n)
    R0 = float_root(E)
    eps = 2.0 ** -34
    lo, hi = R0 * (1 - eps), R0 * (1 + eps)
    ln, ld = lo.as_integer_ratio()
    hn, hd = hi.as_integer_ratio()
    s_lo = sum(half_theta(a, b, ln, ld)[0] for a, b in E)     # lower bound of C(lo)/2
    s_hi = sum(half_theta(a, b, hn, hd)[1] for a, b in E)     # upper bound of C(hi)/2
    assert s_lo > PI_HI and s_hi < PI_LO, ("bracket", k, n)
    t1l, t1h = half_theta(n, k, ln, ld), half_theta(n, k, hn, hd)
    t2l, t2h = half_theta(k, n - 1, ln, ld), half_theta(k, n - 1, hn, hd)
    t3l, t3h = half_theta(n, n - 1, ln, ld), half_theta(n, n - 1, hn, hd)
    # theta decreasing in R: value at hi <= true <= value at lo
    d_lower = t1h[0] + t2h[0] - t3l[1]
    d_upper = t1l[1] + t2l[1] - t3h[0]
    if d_lower > 0:
        sg = 1
    elif d_upper < 0:
        sg = -1
    else:
        raise AssertionError(("undecided", k, n))
    return k, n, sg, float(Fr(2 * min(abs(d_lower), abs(d_upper)), ONE))


def main():
    KMAX, KFULL, NPROC = map(int, sys.argv[1:4])
    jobs = []
    for k in range(1, KMAX + 1):
        ns = set(range(max(k + 2, 4 * k - 2), 4 * k + 9))
        if k <= KFULL:
            ns |= set(range(k + 2, 4 * k + 41))
        jobs += [(k, n) for n in sorted(ns)]
    t0 = time.time()
    with Pool(NPROC) as p:
        res = p.map(one, jobs, chunksize=8)
    byk = {}
    for k, n, sg, m in res:
        byk.setdefault(k, []).append((n, sg))
    law = lambda k: 8 if k == 1 else (4 * k + 5 if k <= 5 else 4 * k + 6)
    bad = []
    for k, lst in byk.items():
        lst.sort()
        sg = [s for _, s in lst]
        ch = [i for i in range(1, len(sg)) if sg[i] != sg[i - 1]]
        if len(ch) != 1 or sg[0] != 1 or lst[ch[0]][0] != law(k):
            bad.append(k)
    print(json.dumps({"P_bits": P, "KMAX": KMAX, "KFULL": KFULL, "pairs": len(res),
                      "pi_enclosure_width": float(Fr(PI_HI - PI_LO, ONE)),
                      "k_violating_law_or_single_change": bad,
                      "min_abs_delta_lower_bound": min(r[3] for r in res),
                      "onsets_first": {k: next(n for n, s in byk[k] if s == -1) for k in sorted(byk)[:10]},
                      "seconds": round(time.time() - t0, 1)}, indent=1))


if __name__ == "__main__":
    main()
