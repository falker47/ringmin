"""Part 1: independent re-check of the upper witnesses, radii 1..n, n = 3..14.

Usage: python -I part1_upper_linear.py <repo_root> <out_json>

Sources of witness data (data only; no repository code is imported):
  A. reproducibility/global_brackets/originals/source/ringmin_global_interval_candidate.json
     ("original certificate": 47 witnesses, each with scaled angular positions
      and rational stereographic parameters)
  B. paper_assets/general_radii/certificates/linear_NN.json (one stereographic witness per n)
  C. results/nNN/optimum.json (historical float64 placement; control only)
"""
import json
import re
import sys
import os
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rc_common as rc
from rc_common import Reject

rc.set_prec(512)
ROOT = sys.argv[1]
OUT = sys.argv[2]


def table_from_tex(label):
    tex = open(os.path.join(ROOT, "paper_assets", "journal_p1_jogo", "main.tex"), encoding="utf-8").read()
    i = tex.index("\\label{" + label + "}")
    j = tex.index("\\end{tabular}", i)
    rows = {}
    for m in re.finditer(r"^\s*(\d+)\s*&\s*([0-9.]+)\s*&\s*([0-9.]+)\s*&\s*(\d+)\s*\\\\", tex[i:j], re.M):
        rows[int(m.group(1))] = (m.group(2), m.group(3), int(m.group(4)))
    return rows


def main():
    table = table_from_tex("tab:brackets")
    cand = json.load(open(os.path.join(
        ROOT, "reproducibility", "global_brackets", "originals", "source",
        "ringmin_global_interval_candidate.json"), encoding="utf-8"))
    cert = cand["certificate"]
    S = int(cert["scale_denominator"])
    assert S == 2 ** 128
    pad = int(cert["placement_padding_scaled"])
    report = {"prec_bits": rc.PREC, "rows": [], "totals": {}}
    tot_w = tot_tan = tot_pairs = tot_dir = 0
    ok_all = True
    for case in cert["cases"]:
        n = case["n"]
        radii = list(range(1, n + 1))
        L = rc.parse_dec(case["L"])
        U = rc.parse_dec(case["U"])
        tL, tU, tW = table[n]
        row = {"n": n, "L": case["L"], "U": case["U"],
               "U_minus_L": str(U - L),
               "table_L_matches": rc.parse_dec(tL) == L,
               "table_U_matches": rc.parse_dec(tU) == U,
               "table_witness_count_matches": tW == len(case["upper_witnesses"]),
               "width_is_1e-11": (U - L) == Fr(1, 10 ** 11),
               "witnesses": []}
        # --- source A: every witness of the original certificate
        for wi, w in enumerate(case["upper_witnesses"]):
            order = w["order"]
            res = {"source": "A", "index": wi, "order": order}
            try:
                # (1) exact rational Cartesian witness  (Eq. (14))
                ts = [Fr(int(p["numerator"]), int(p["denominator"]))
                      for p in w["exact_cartesian_check"]["stereographic_parameters"]]
                ce = rc.cartesian_exact(order, ts, U, radii)
                claimed = w["exact_cartesian_check"]["minimum_squared_distance_gap"]
                claimed = Fr(int(claimed["numerator"]), int(claimed["denominator"]))
                res["cart_exact"] = {"ok": True, "strict": ce["strict"], "orientation": ce["orientation"],
                                     "min_sq_gap": float(ce["min_sq_gap"]),
                                     "min_sq_gap_pair": ce["min_sq_gap_pair"],
                                     "min_length_margin": ce["min_length_margin"],
                                     "min_sq_gap_equals_recorded": claimed == ce["min_sq_gap"]}
                # (2) angular witness (scaled integer positions), Arb
                pos = [Fr(int(p), S) for p in w["positions_scaled_integers"]]
                an = rc.angular_check(order, pos, U, radii)
                res["angular_arb"] = dict(an, ok=True,
                                          min_slack_scaled=an["min_slack_rad"] * S,
                                          at_least_recorded_padding=an["min_slack_rad"] * S >= pad)
                # (3) direct Cartesian from the angular positions, Arb
                ca = rc.cartesian_arb(order, pos, U, radii)
                res["cart_arb_from_angles"] = dict(ca, ok=True)
                # (4) angular check of the stereographic witness itself (angles 2 atan t), Arb
                ang = rc.stereo_angles(ts)
                idx = sorted(range(n), key=lambda i: float(ang[i].mid()))
                an2 = rc.angular_check([order[i] for i in idx], [ang[i] for i in idx], U, radii)
                res["stereo_angular_arb"] = dict(an2, ok=True)
                ca2 = rc.cartesian_arb([order[i] for i in idx], [ang[i] for i in idx], U, radii)
                res["stereo_cart_arb"] = dict(ca2, ok=True)
                res["max_abs_angle_diff_stereo_vs_positions"] = max(
                    abs(float((ang[i] - rc.A(pos[i])).mid())) for i in range(n))
                res["verified"] = True
                tot_w += 1
                tot_tan += ce["tangencies"]
                tot_pairs += ce["pairs"]
                tot_dir += an["directed_inequalities"]
            except Reject as e:
                res["verified"] = False
                res["error"] = str(e)
                ok_all = False
            row["witnesses"].append(res)
        # --- source B: general-radii certificate
        g = json.load(open(os.path.join(ROOT, "paper_assets", "general_radii", "certificates",
                                        f"linear_{n:02d}.json"), encoding="utf-8"))
        resB = {"source": "B", "order": g["order"]}
        try:
            if g["radii"] != radii:
                raise Reject("radii list is not 1..n")
            UB = rc.parse_dec(g["upper"])
            LB = rc.parse_dec(g["lower"])
            resB["endpoints_equal_original"] = (UB == U and LB == L)
            ts = [Fr(t) for t in g["stereographic"]]
            ce = rc.cartesian_exact(g["order"], ts, UB, radii)
            ang = rc.stereo_angles(ts)
            idx = sorted(range(n), key=lambda i: float(ang[i].mid()))
            an2 = rc.angular_check([g["order"][i] for i in idx], [ang[i] for i in idx], UB, radii)
            ca2 = rc.cartesian_arb([g["order"][i] for i in idx], [ang[i] for i in idx], UB, radii)
            resB.update(verified=True, strict=ce["strict"], orientation=ce["orientation"],
                        min_sq_gap=float(ce["min_sq_gap"]), min_length_margin=ce["min_length_margin"],
                        min_slack_rad=an2["min_slack_rad"], two_pi_minus_chain_sum=an2["two_pi_minus_chain_sum"],
                        min_dist_margin=ca2["min_dist_margin"])
        except Reject as e:
            resB.update(verified=False, error=str(e))
            ok_all = False
        row["general_radii_witness"] = resB
        # --- source C: historical float64 placement (control; not a proof input)
        o = json.load(open(os.path.join(ROOT, "results", f"n{n:02d}", "optimum.json"), encoding="utf-8"))
        resC = {"source": "C", "order": o["ordering"], "R_float64": o["R_float64"],
                "R_mpmath_30": o.get("R_mpmath_30")}
        posC = [Fr(p) for p in o["positions"]]  # exact binary rationals
        for name, Rtest in (("at_U", U), ("at_stored_R_float64", Fr(o["R_float64"])), ("at_L", L)):
            try:
                an = rc.angular_check(o["ordering"], posC, Rtest, radii)
                resC[name] = {"feasible_certified": True, "min_slack_rad": an["min_slack_rad"]}
            except Reject as e:
                resC[name] = {"feasible_certified": False, "why": str(e)}
        Rm = rc.parse_dec(o["R_mpmath_30"]) if o.get("R_mpmath_30") else None
        resC["R_mpmath_in_(L,U]"] = (Rm is not None and L < Rm <= U)
        row["historical_float_placement"] = resC
        row["all_witnesses_verified"] = all(w["verified"] for w in row["witnesses"]) and resB["verified"]
        report["rows"].append(row)
        for w in row["witnesses"]:
            if not w["verified"]:
                print("   REJECTED witness", w["index"], w["error"], flush=True)
        if not resB["verified"]:
            print("   REJECTED general-radii witness", resB["error"], flush=True)
        mins = [w["cart_exact"]["min_length_margin"] for w in row["witnesses"] if w["verified"]] or [float("nan")]
        sl = [w["angular_arb"]["min_slack_rad"] for w in row["witnesses"] if w["verified"]] or [float("nan")]
        print(f"n={n:2d} L={case['L']:>15} U={case['U']:>15} U-L={U - L} table(L,U,#)="
              f"{row['table_L_matches']},{row['table_U_matches']},{row['table_witness_count_matches']} "
              f"A:{sum(w['verified'] for w in row['witnesses'])}/{len(row['witnesses'])} "
              f"min d-(a+b)={min(mins):.3e} min ang slack={min(sl):.3e} rad "
              f"B:{resB['verified']} (min len {resB.get('min_length_margin', float('nan')):.3e}) "
              f"C at_U:{resC['at_U']['feasible_certified']} at_R64:{resC['at_stored_R_float64']['feasible_certified']} "
              f"at_L:{resC['at_L']['feasible_certified']}", flush=True)
    report["totals"] = {"witnesses_A": tot_w, "central_tangencies": tot_tan, "outer_pairs": tot_pairs,
                        "directed_angular_inequalities": tot_dir,
                        "manuscript_counts": {"witnesses": 47, "central_tangencies": 540, "outer_pairs": 3004,
                                              "directed_angular_inequalities": 6008}}
    report["all_ok"] = ok_all
    print("TOTALS", report["totals"])
    print("ALL_OK", ok_all)
    json.dump(report, open(OUT, "w", encoding="utf-8"), indent=1, default=str)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
