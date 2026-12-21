"""Structure of a certified cyclic word (float analysis, NOTE.md Section 3).

Usage:  python -B primal_structure.py cyclic_n12800.json [cyclic_n204800.json ...]

Reads a certificate of research/cstar_bracket_2026-12/upper/cert, rebuilds the
float placement of its cyclic word and prints:

  1. which marks are critical (zero slack between the left-justified and the
     right-justified placement) and which float;
  2. the backbone (marks >= 1/4), its gaps and the marks hosted in each gap;
  3. the hosted marks against the capacity of their gap;
  4. the pairing of the backbone marks, against the two branches of Model 1;
  5. the envelope state of Proposition 1 of the December 18 note.

No random numbers.  Output is deterministic for a given Python build.
"""
import math
import sys
from collections import Counter

from common import capacity, cyclic_span, load_cyclic_word

# A mark is called critical when its float slack is below
# max(TOL_ABS, TOL_REL * period spread): the period spread measures the
# rounding noise of the float placement (about 1e-10 at n = 12800 and
# 6e-9 at n = 204800), and the slacks are differences of such positions.
TOL_ABS = 1e-9
TOL_REL = 20.0


def slacks(sig):
    """Slack of every point: latest position minus earliest position."""
    n = len(sig)
    L, x, spread = cyclic_span(sig)
    Lr, xr, _ = cyclic_span(sig[::-1])
    raw = [-xr[n - 1 - k] - x[k] for k in range(n)]
    low = min(raw)
    return L, x, [v - low for v in raw], spread


def envelope_lines(sig, x, L, k):
    """Number of lines on the upper envelope of u -> x_j + s_j u, u in [0,1],
    over the points j <= k of the periodic placement (Proposition 1)."""
    n = len(sig)
    lines = []
    j = k
    shift = 0.0
    while True:
        d = x[k] - (x[j] + shift)
        if d >= 1.0:
            break
        lines.append((sig[j], -d))
        j -= 1
        if j < 0:
            j += n
            shift = -L
        if len(lines) > n:
            break
    # upper envelope on [0,1] by brute force over the breakpoints
    live = set()
    cuts = {0.0, 1.0}
    for p in range(len(lines)):
        for q in range(p + 1, len(lines)):
            (s1, c1), (s2, c2) = lines[p], lines[q]
            if s1 != s2:
                u = (c2 - c1) / (s1 - s2)
                if 0.0 < u < 1.0:
                    cuts.add(u)
    cuts = sorted(cuts)
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        u = 0.5 * (lo + hi)
        best = max(range(len(lines)), key=lambda i: lines[i][0] * u + lines[i][1])
        live.add(best)
    return len(live)


def mean(values):
    values = list(values)
    return sum(values) / len(values) if values else float("nan")


def analyse(name):
    n, order = load_cyclic_word(name)
    a = [i / n for i in order]
    sig = [math.sqrt(v) for v in a]
    L, x, slack, spread = slacks(sig)
    print("=" * 78)
    print("%s   n = %d" % (name, n))
    print("float circumference L = %.9f   L/(pi n) = %.12f   (period spread %.1e)"
          % (L, L / (math.pi * n), spread))

    # 1. critical and floating marks
    tol = max(TOL_ABS, TOL_REL * spread)
    crit = [s < tol for s in slack]
    print("\n1. critical marks (slack < %.1e): %d of %d" % (tol, sum(crit), n))
    print("   mark interval     marks  critical   median slack of the others")
    edges = [0.0, 0.05, 0.10, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.20,
             0.22, 0.24, 0.25, 0.30, 0.50, 0.75, 1.0]
    for lo, hi in zip(edges[:-1], edges[1:]):
        idx = [k for k in range(n) if lo < a[k] <= hi]
        rest = sorted(slack[k] for k in idx if not crit[k])
        med = rest[len(rest) // 2] if rest else 0.0
        print("   (%.2f, %.2f]   %7d   %7.4f    %.3e"
              % (lo, hi, len(idx), mean(crit[k] for k in idx), med))
    print("   smallest critical mark %.6f, largest non-critical mark %.6f"
          % (min(a[k] for k in range(n) if crit[k]),
             max(a[k] for k in range(n) if not crit[k])))

    # 2. backbone and gaps
    bb = [k for k in range(n) if a[k] >= 0.25]
    m = len(bb)
    gaps = []
    for q in range(m):
        i, j = bb[q], bb[(q + 1) % m]
        inside = list(range(i + 1, j)) if j > i else list(range(i + 1, n)) + list(range(j))
        length = (x[j] - x[i]) % L
        gaps.append((a[i], a[j], length, sig[i] * sig[j], [a[k] for k in inside]))
    touching = sum(1 for g in gaps if abs(g[2] - g[3]) < TOL_ABS)
    print("\n2. backbone = marks >= 1/4: %d marks, %d gaps" % (m, m))
    print("   gaps whose two backbone marks touch (length = product of signs): %d (%.4f)"
          % (touching, touching / m))
    print("   largest excess of a gap over that product: %.3e; mean excess %.3e"
          % (max(g[2] - g[3] for g in gaps), mean(g[2] - g[3] for g in gaps)))
    print("   hosted marks per gap:", sorted(Counter(len(g[4]) for g in gaps).items()))
    print("   hosted marks above 1/9 per gap:",
          sorted(Counter(sum(1 for v in g[4] if v > 1 / 9) for g in gaps).items()))

    # 3. hosted marks against the capacity of the gap
    print("\n3. largest hosted mark f of a gap, by size")
    print("   f interval      gaps   flank hi  flank lo    4f     f/capacity  sd     gap touching  mean excess")
    for lo, hi in [(0.09, 0.10), (0.10, 0.11), (0.11, 0.12), (0.12, 0.13), (0.13, 0.14),
                   (0.14, 0.145), (0.145, 0.15), (0.15, 0.16), (0.16, 0.17), (0.17, 0.18),
                   (0.18, 0.20), (0.20, 0.22), (0.22, 0.25)]:
        sel = [g for g in gaps if g[4] and lo <= max(g[4]) < hi]
        if not sel:
            continue
        f = [max(g[4]) for g in sel]
        hi_f = [max(g[0], g[1]) for g in sel]
        lo_f = [min(g[0], g[1]) for g in sel]
        ratio = [fv / capacity(p, q) for fv, p, q in zip(f, hi_f, lo_f)]
        mr = mean(ratio)
        sd = math.sqrt(mean((r - mr) ** 2 for r in ratio))
        print("   [%.3f,%.3f) %6d   %.4f    %.4f   %.4f    %.4f   %.4f     %.3f      %.2e"
              % (lo, hi, len(sel), mean(hi_f), mean(lo_f), 4 * mean(f), mr, sd,
                 mean(abs(g[2] - g[3]) < TOL_ABS for g in sel), mean(g[2] - g[3] for g in sel)))

    # 4. pairing of the backbone marks
    big = [g for g in gaps if any(v >= 0.16 for v in g[4])]
    rest = [g for g in gaps if not any(v >= 0.16 for v in g[4])]
    print("\n4. backbone pairs.  Gaps hosting a mark >= 0.16: %d; the others: %d (ratio %.4f)"
          % (len(big), len(rest), len(rest) / max(1, len(big))))
    print("   pairs not hosting a mark >= 0.16:  larger mark h, smaller mark l, Model 1: l = 1 - 3h/4")
    print("   h interval      pairs   mean l    sd      Model 1 (at the mean h)")
    for step in range(11, 20):
        lo, hi = step / 20, (step + 1) / 20
        sel = [g for g in rest if lo <= max(g[0], g[1]) < hi]
        if not sel:
            continue
        h = [max(g[0], g[1]) for g in sel]
        low = [min(g[0], g[1]) for g in sel]
        ml = mean(low)
        print("   [%.2f,%.2f)   %7d   %.4f   %.4f   %.4f"
              % (lo, hi, len(sel), ml, math.sqrt(mean((v - ml) ** 2 for v in low)),
                 1 - 0.75 * mean(h)))
    print("   pairs hosting a mark f >= 0.16:  Model 1: both marks equal 4f")
    print("   f interval      pairs   mean |hi - lo|   mean (hi + lo)/2 - 4f")
    for lo, hi in [(0.16, 0.17), (0.17, 0.18), (0.18, 0.20), (0.20, 0.22), (0.22, 0.25)]:
        sel = [g for g in big if lo <= max(g[4]) < hi]
        if sel:
            print("   [%.2f,%.2f)   %7d   %.5f          %+.5f"
                  % (lo, hi, len(sel), mean(abs(g[0] - g[1]) for g in sel),
                     mean((g[0] + g[1]) / 2 - 4 * max(g[4]) for g in sel)))
    # hosting sides per high mark
    side = Counter()
    for q in range(m):
        left, right = gaps[q - 1], gaps[q]
        if a[bb[q]] >= 0.72:
            side[sum(1 for g in (left, right) if any(v >= 0.18 for v in g[4]))] += 1
    tot = sum(side.values())
    print("   backbone marks >= 0.72 by number of adjacent gaps hosting a mark >= 0.18:",
          ", ".join("%d: %.4f" % (k, v / tot) for k, v in sorted(side.items())))
    run = Counter()
    count = None
    for g in gaps * 2:
        if max(g[0], g[1]) < 0.72:
            count = None
            continue
        if any(v >= 0.18 for v in g[4]):
            if count is not None:
                run[count] += 1
            count = 0
        elif count is not None:
            count += 1
    tot = sum(run.values())
    print("   number of other gaps between two consecutive hosting gaps (marks >= 0.72):",
          ", ".join("%d: %.3f" % (k, v / tot) for k, v in sorted(run.items())[:8]),
          " mean %.3f" % (sum(k * v for k, v in run.items()) / tot))

    # 5. envelope state of Proposition 1
    stride = max(1, n // 12800)
    after_backbone = Counter()
    after_hosted = Counter()
    for k in range(0, n, stride):
        lines = envelope_lines(sig, x, L, k)
        (after_backbone if a[k] >= 0.25 else after_hosted)[lines] += 1
    print("\n5. envelope state after a point (every %d-th point)" % stride)
    print("   live lines after a backbone mark:", sorted(after_backbone.items()))
    print("   live lines after a hosted mark:  ", sorted(after_hosted.items()))


if __name__ == "__main__":
    names = sys.argv[1:] or ["cyclic_n12800.json", "cyclic_n204800.json"]
    for item in names:
        analyse(item)
