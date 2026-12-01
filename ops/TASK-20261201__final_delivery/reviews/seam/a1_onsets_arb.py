"""Item A, referee recomputation (Arb, 128 bits).

For every 1 <= k <= KMAX and every n in the window W(k):
    W(k) = [4k+1, 4k+8]                      for all k
    W(k) = [k+2, 4k+WIN]                     additionally for k <= KFULL
this script
  (S1) rebuilds sigma_{k,n} from the manuscript's rank rule and checks the
       cycle, the neighbours of k and the edge list (A.5);
  (S2) certifies a bracket lo < R_{k,n} < hi by C(lo) > 2pi > C(hi);
  (S3) certifies the sign of Delta on the whole ball [lo,hi] using the
       defining formula;
  (S4) for n >= 4k+1 also certifies sign(R - T_{k,n}) and checks it is the
       opposite sign (A.17); for n <= 4k checks kappa <= 0 is not used and
       Delta > 0.
It then reports, for each k, the unique sign change in the window.

Usage: python a1_onsets_arb.py KMAX KFULL WIN NPROC OUT.json
"""
import sys, json, time
from multiprocessing import Pool


def work(args):
    k, nlist = args
    from flint import arb, ctx
    import seamlib as L
    ctx.prec = L.PREC
    out = []
    for n in nlist:
        E = L.checked_edges(k, n)                      # S1
        lo, hi, m1, m2 = L.certified_bracket(E)        # S2
        Rb = arb(lo).union(arb(hi))
        d = L.theta_arb(Rb, n, k) + L.theta_arb(Rb, k, n - 1) - L.theta_arb(Rb, n, n - 1)
        if d > 0:
            sgn = 1
        elif d < 0:
            sgn = -1
        else:
            raise AssertionError(("Delta sign undecided", k, n, str(d)))
        absd = L.out_lo(abs(d))                         # certified lower bound of |Delta|
        rec = {"k": k, "n": n, "sign": sgn, "lo": lo.hex(), "hi": hi.hex(),
               "absdelta_lb": absd, "rad_over_abs": float(d.rad()) / absd,
               "bracket_margin_lb": min(L.out_lo(m1), L.out_lo(m2))}
        if n >= 4 * k + 1:
            kap = L.kappa_arb(k, n)
            if not (kap > 0):
                raise AssertionError(("kappa not certified positive", k, n))
            T = 1 / kap
            D = Rb - T
            if D > 0:
                sD = 1
            elif D < 0:
                sD = -1
            else:
                raise AssertionError(("D sign undecided", k, n, str(D)))
            if sD != -sgn:
                raise AssertionError(("(A.17) violated", k, n))
            rec["D_lo"] = L.out_lo(D)
            rec["D_hi"] = L.out_hi(D)
        else:
            if sgn != 1:
                raise AssertionError(("Delta<=0 in no-threshold range", k, n))
        if n - 4 * k in (5, 6):
            S = arb(0)
            for a, b in E:
                S += arb(a * b).sqrt()
            rec["S_lo"] = L.out_lo(S)
            rec["S_hi"] = L.out_hi(S)
        out.append(rec)
    return out


def main():
    KMAX, KFULL, WIN, NPROC = map(int, sys.argv[1:5])
    outpath = sys.argv[5]
    tasks = []
    for k in range(1, KMAX + 1):
        ns = set(range(4 * k + 1, 4 * k + 9))
        if k <= KFULL:
            ns |= set(range(k + 2, 4 * k + WIN + 1))
        ns = sorted(n for n in ns if n >= k + 2)
        tasks.append((k, ns))
    tasks.sort(key=lambda t: -t[0] * len(t[1]))
    t0 = time.time()
    recs = []
    with Pool(NPROC) as p:
        for i, r in enumerate(p.imap_unordered(work, tasks, chunksize=4)):
            recs.extend(r)
            if i % 500 == 0:
                print("done", i, "tasks", round(time.time() - t0, 1), "s", flush=True)
    recs.sort(key=lambda r: (r["k"], r["n"]))
    # onset extraction
    byk = {}
    for r in recs:
        byk.setdefault(r["k"], []).append(r)
    onset = {}
    bad = []
    for k, rs in byk.items():
        signs = [r["sign"] for r in rs]
        ns = [r["n"] for r in rs]
        if ns != list(range(ns[0], ns[-1] + 1)) and k > KFULL:
            bad.append((k, "window not contiguous"))
        changes = [i for i in range(1, len(signs)) if signs[i] != signs[i - 1]]
        if len(changes) != 1 or signs[0] != 1 or signs[-1] != -1:
            bad.append((k, "not a single +/- change"))
            continue
        onset[k] = ns[changes[0]]

    def law(k):
        return 8 if k == 1 else (4 * k + 5 if k <= 5 else 4 * k + 6)

    mism = [k for k in onset if onset[k] != law(k)]
    minabs = min(recs, key=lambda r: r["absdelta_lb"])
    maxratio = max(r["rad_over_abs"] for r in recs)
    minbr = min(r["bracket_margin_lb"] for r in recs)
    summary = {
        "prec_bits": 128, "KMAX": KMAX, "KFULL": KFULL, "WIN": WIN,
        "records": len(recs), "k_with_onset": len(onset), "bad": bad,
        "law_mismatches": mism,
        "min_abs_delta_lower_bound": [minabs["k"], minabs["n"], minabs["absdelta_lb"]],
        "max_ball_radius_over_abs_delta": maxratio,
        "min_bracket_margin_lower_bound": minbr,
        "first_onsets": {str(k): onset[k] for k in sorted(onset)[:12]},
        "seconds": round(time.time() - t0, 1),
    }
    print(json.dumps(summary, indent=1))
    with open(outpath, "w") as f:
        json.dump({"summary": summary, "onset": onset, "records": recs}, f)


if __name__ == "__main__":
    main()
