"""Negative controls for the upper-witness checker (both families).

Usage: python -I negative_controls.py <repo_root> <out_json>

Every control mutates a witness that the checker ACCEPTS and records whether
the mutated object is rejected.  Controls whose rejection is mathematically
forced are marked "must"; the others are reported as counts.
"""
import json
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rc_common as rc
from rc_common import Reject

rc.set_prec(512)
ROOT = sys.argv[1]
OUT = sys.argv[2]
S = 2 ** 128


def accepts_cart(order, ts, R, radii):
    try:
        rc.cartesian_exact(order, ts, R, radii)
        return True
    except Reject:
        return False


def accepts_ang(order, pos, R, radii):
    try:
        rc.angular_check(order, pos, R, radii)
        rc.cartesian_arb(order, pos, R, radii)
        return True
    except Reject:
        return False


def r_margin(order, ts, U, radii):
    """Largest delta (2 significant digits, bisection) with the SAME centres' directions
    still accepted at central radius U - delta (exact rational test)."""
    lo, hi = Fr(0), Fr(1, 10 ** 9)
    if accepts_cart(order, ts, U - hi, radii):
        return float(hi), True
    for _ in range(200):
        mid = (lo + hi) / 2
        if accepts_cart(order, ts, U - mid, radii):
            lo = mid
        else:
            hi = mid
        if lo > 0 and (hi - lo) / lo < Fr(1, 100):
            break
    return float(lo), False


def load_all():
    items = []
    cand = json.load(open(os.path.join(ROOT, "reproducibility", "global_brackets", "originals", "source",
                                       "ringmin_global_interval_candidate.json"), encoding="utf-8"))
    for case in cand["certificate"]["cases"]:
        n = case["n"]
        for wi, w in enumerate(case["upper_witnesses"]):
            ts = [Fr(int(p["numerator"]), int(p["denominator"]))
                  for p in w["exact_cartesian_check"]["stereographic_parameters"]]
            pos = [Fr(int(p), S) for p in w["positions_scaled_integers"]]
            items.append(dict(family="linear", src="A", n=n, wi=wi, radii=list(range(1, n + 1)),
                              order=w["order"], ts=ts, pos=pos,
                              L=rc.parse_dec(case["L"]), U=rc.parse_dec(case["U"])))
    for fam in ("linear", "quadratic"):
        for n in range(3, 15):
            g = json.load(open(os.path.join(ROOT, "paper_assets", "general_radii", "certificates",
                                            f"{fam}_{n:02d}.json"), encoding="utf-8"))
            items.append(dict(family=fam, src="B", n=n, wi=0, radii=g["radii"], order=g["order"],
                              ts=[Fr(t) for t in g["stereographic"]], pos=None,
                              L=rc.parse_dec(g["lower"]), U=rc.parse_dec(g["upper"])))
    return items


def main():
    items = load_all()
    out = []
    summary = {}

    def bump(key, rejected, total=1):
        a = summary.setdefault(key, [0, 0])
        a[0] += rejected
        a[1] += total

    all_must_ok = True
    for it in items:
        n, order, ts, pos, U, L, radii = it["n"], it["order"], it["ts"], it["pos"], it["U"], it["L"], it["radii"]
        tag = f"{it['family']}/{it['src']}/n{n}/w{it['wi']}"
        rec = {"witness": tag}
        base = accepts_cart(order, ts, U, radii) and (pos is None or accepts_ang(order, pos, U, radii))
        rec["baseline_accepted"] = base
        if not base:
            all_must_ok = False
        # 1. swap two circles (radii exchanged, directions kept): all C(n,2) swaps
        rej_c = rej_a = tot = 0
        surv = []
        for i in range(n):
            for j in range(i + 1, n):
                o2 = list(order)
                o2[i], o2[j] = o2[j], o2[i]
                tot += 1
                rc_ = not accepts_cart(o2, ts, U, radii, )
                rej_c += rc_
                if not rc_:
                    surv.append((order[i], order[j]))
                if pos is not None:
                    rej_a += not accepts_ang(o2, pos, U, radii)
        rec["swap"] = {"swaps": tot, "rejected_exact_cartesian": rej_c,
                       "rejected_angular_arb": rej_a if pos is not None else None,
                       "accepted_swaps(radii)": surv}
        bump("swap_two_circles/exact_cartesian", rej_c, tot)
        if pos is not None:
            bump("swap_two_circles/angular_arb", rej_a, tot)
        # 1b. swap of the two largest radii (reported separately)
        big = sorted(radii)[-2:]
        i, j = order.index(big[0]), order.index(big[1])
        o2 = list(order)
        o2[i], o2[j] = o2[j], o2[i]
        r = not accepts_cart(o2, ts, U, radii)
        rec["swap_two_largest_rejected"] = r
        bump("swap_two_largest/exact_cartesian", r)
        # 2. central radius at or below L  (MUST reject: R* > L is the certified lower bound;
        #    independently of that, these fixed directions overlap there)
        width = U - L
        for name, R in (("R=L", L), ("R=L-(U-L)", L - width), ("R=U-(U-L)/10", U - width / 10)):
            r1 = not accepts_cart(order, ts, R, radii)
            r2 = (not accepts_ang(order, pos, R, radii)) if pos is not None else None
            rec[name] = {"rejected_exact_cartesian": r1, "rejected_angular_arb": r2}
            bump(f"shrink:{name}/exact_cartesian", r1)
            if pos is not None:
                bump(f"shrink:{name}/angular_arb", r2)
            if name != "R=U-(U-L)/10" and not (r1 and (r2 is None or r2)):
                all_must_ok = False
        d, capped = r_margin(order, ts, U, radii)
        rec["R_margin_of_stored_directions"] = d
        rec["R_margin_capped"] = capped
        # 3. corrupt one number
        #   3a. put disk i in the direction of disk j (MUST reject: same direction => overlap/shared direction)
        i, j = 1, 2
        t2 = list(ts)
        t2[i] = ts[j]
        r = not accepts_cart(order, t2, U, radii)
        rec["corrupt_same_direction_rejected"] = r
        bump("corrupt:t_1:=t_2 (MUST)/exact_cartesian", r)
        if not r:
            all_must_ok = False
        #   3b. relative corruption of one parameter by 1e-3, each index in turn
        rej = tot = 0
        for i in range(n):
            if ts[i] == 0:
                continue
            t2 = list(ts)
            t2[i] = ts[i] * Fr(1001, 1000)
            tot += 1
            rej += not accepts_cart(order, t2, U, radii)
        rec["corrupt_t_times_1.001"] = {"tried": tot, "rejected": rej}
        bump("corrupt:t_i*=1.001/exact_cartesian", rej, tot)
        #   3c. change the leading decimal digit of one numerator (index 1)
        num, den = ts[1].numerator, ts[1].denominator
        sgn = -1 if num < 0 else 1
        sd = str(abs(num))
        sd2 = str((int(sd[0]) % 9) + 1) + sd[1:]
        t2 = list(ts)
        t2[1] = Fr(sgn * int(sd2), den)
        r = not accepts_cart(order, t2, U, radii)
        rec["corrupt_leading_digit_rejected"] = r
        bump("corrupt:leading digit of t_1/exact_cartesian", r)
        #   3d. angular positions: shift one scaled position by S/1000, each index in turn
        if pos is not None:
            rej = tot = 0
            for i in range(1, n):
                p2 = list(pos)
                p2[i] = pos[i] + Fr(1, 1000)
                tot += 1
                rej += not accepts_ang(order, p2, U, radii)
            rec["corrupt_position_plus_1e-3"] = {"tried": tot, "rejected": rej}
            bump("corrupt:pos_i+=1e-3 rad/angular_arb", rej, tot)
            # last position pushed past 2 pi (MUST reject)
            p2 = list(pos)
            p2[-1] = pos[-1] + 7
            r = not accepts_ang(order, p2, U, radii)
            bump("corrupt:last position += 7 rad (MUST)/angular_arb", r)
            if not r:
                all_must_ok = False
        # 4. malformed objects (MUST reject)
        o2 = list(order)
        o2[1] = o2[0]
        mal = {"duplicate_radius": not accepts_cart(o2, ts, U, radii)}
        o2 = list(order)
        o2[1] = max(radii) + 1
        mal["foreign_radius"] = not accepts_cart(o2, ts, U, radii)
        mal["missing_disk"] = not accepts_cart(order[:-1], ts[:-1], U, radii)
        mal["missing_parameter"] = not accepts_cart(order, ts[:-1], U, radii)
        mal["wrong_radius_family"] = not accepts_cart(order, ts, U, [2 * r for r in radii])
        rec["malformed"] = mal
        for k, v in mal.items():
            bump(f"malformed:{k} (MUST)", v)
            if not v:
                all_must_ok = False
        out.append(rec)
        print(tag, "base", base, "swaps rej", rej_c, "/", n * (n - 1) // 2,
              "R=L rej", rec["R=L"]["rejected_exact_cartesian"],
              "R-margin %.2e" % d, "t*1.001 rej", rec["corrupt_t_times_1.001"], flush=True)
    print("SUMMARY (rejected/total)")
    for k in sorted(summary):
        print(f"  {k}: {summary[k][0]}/{summary[k][1]}")
    print("ALL_FORCED_CONTROLS_REJECTED", all_must_ok)
    json.dump({"summary": summary, "all_forced_controls_rejected": all_must_ok, "details": out},
              open(OUT, "w", encoding="utf-8"), indent=1, default=str)
    return 0 if all_must_ok else 1


if __name__ == "__main__":
    sys.exit(main())
