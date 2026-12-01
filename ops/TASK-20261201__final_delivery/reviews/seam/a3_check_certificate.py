"""Item A: referee check of the certificate object seam_certificate.json
(read as data only; the sprint's generator/verifier were not read).

For every record [k, n, lo, hi, sign] (lo, hi exact decimal rationals):
  - referee's own edge construction (rank rule, checked against (A.5));
  - Arb (128 bit): C(lo) > 2pi > C(hi)  => lo < R_{k,n} < hi;
  - Arb: sign of Delta on the hull [lo,hi] is certified and equals `sign`;
  - if the referee's own a1 run has (k,n): same sign, and the two root
    enclosures intersect (both contain the root).
Then coverage: which (k,n) are present, and the per-k sign pattern.
Usage: python a3_check_certificate.py CERT.json A1.json NPROC
"""
import sys, json, time
from fractions import Fraction as Fr
from multiprocessing import Pool


def work(recs):
    from flint import arb, fmpq, ctx
    import seamlib as L
    ctx.prec = L.PREC
    twopi = 2 * arb.pi()
    out = []
    for k, n, lo, hi, sg in recs:
        flo, fhi = Fr(lo), Fr(hi)
        ok_order = 0 < flo < fhi
        E = L.checked_edges(k, n)
        alo = arb(fmpq(flo.numerator, flo.denominator))
        ahi = arb(fmpq(fhi.numerator, fhi.denominator))
        ok_br = bool(L.C_arb(E, alo) > twopi) and bool(L.C_arb(E, ahi) < twopi)
        Rb = alo.union(ahi)
        d = L.theta_arb(Rb, n, k) + L.theta_arb(Rb, k, n - 1) - L.theta_arb(Rb, n, n - 1)
        s = 1 if d > 0 else (-1 if d < 0 else 0)
        out.append((k, n, ok_order, ok_br, s, sg, float(flo), float(fhi), float(abs(d).lower())))
    return out


def main():
    cert = json.load(open(sys.argv[1]))
    a1 = json.load(open(sys.argv[2]))
    nproc = int(sys.argv[3])
    mine = {(r["k"], r["n"]): r for r in a1["records"]}
    recs = cert["records"]
    print("schema:", cert.get("schema"), "kmax:", cert.get("kmax"), "k_window:", cert.get("k_window"),
          "window_extra:", cert.get("window_extra"), "records:", len(recs),
          "other keys:", [k for k in cert if k not in ("schema", "kmax", "k_window", "window_extra", "records")])
    recs_sorted = sorted(recs, key=lambda r: -r[1])
    chunks = [recs_sorted[i::nproc * 8] for i in range(nproc * 8)]
    t0 = time.time()
    res = []
    with Pool(nproc) as p:
        for r in p.imap_unordered(work, chunks):
            res.extend(r)
    res.sort()
    bad_order = [r[:2] for r in res if not r[2]]
    bad_br = [r[:2] for r in res if not r[3]]
    bad_sign = [r[:2] for r in res if r[4] == 0 or r[4] != r[5]]
    cmp_n = 0; bad_cmp = []
    for k, n, _, _, s, sg, flo, fhi, _ in res:
        m = mine.get((k, n))
        if m is None:
            continue
        cmp_n += 1
        mlo, mhi = float.fromhex(m["lo"]), float.fromhex(m["hi"])
        if m["sign"] != sg or not (max(mlo, flo) <= min(mhi, fhi)):
            bad_cmp.append((k, n))
    # coverage
    keys = {(r[0], r[1]) for r in res}
    dup = len(res) - len(keys)
    law = lambda k: 8 if k == 1 else (4 * k + 5 if k <= 5 else 4 * k + 6)
    kmax, kw, we = cert["kmax"], cert["k_window"], cert["window_extra"]
    expected = set()
    for k in range(1, kmax + 1):
        expected |= {(k, law(k) - 1), (k, law(k))}
        if k <= kw:
            expected |= {(k, n) for n in range(k + 2, 4 * k + we + 1)}
    sign_of = {(r[0], r[1]): r[4] for r in res}
    onset_bad = [k for k in range(1, kmax + 1)
                 if not (sign_of.get((k, law(k) - 1)) == 1 and sign_of.get((k, law(k))) == -1)]
    window_bad = [(k, n) for k in range(1, kw + 1) for n in range(k + 2, 4 * k + we + 1)
                  if sign_of.get((k, n)) != (1 if n < law(k) else -1)]
    minabs = min(res, key=lambda r: r[8])
    print(json.dumps({
        "records_checked": len(res), "duplicates": dup,
        "bad_order": bad_order[:5], "bracket_not_certified": bad_br[:5],
        "sign_not_certified_or_mismatch": bad_sign[:5],
        "compared_with_referee_run": cmp_n, "disagreements_with_referee_run": bad_cmp[:5],
        "expected_minus_present": len(expected - keys), "present_minus_expected": len(keys - expected),
        "k_without_certified_onset_pair": onset_bad[:5],
        "window_sign_violations(k<=k_window)": window_bad[:5],
        "min_abs_delta_lower_bound": [minabs[0], minabs[1], minabs[8]],
        "max_rel_bracket_width": max((r[7] - r[6]) / r[6] for r in res),
        "seconds": round(time.time() - t0, 1)}, indent=1))


if __name__ == "__main__":
    main()
