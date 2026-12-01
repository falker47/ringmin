"""Prints the markdown tables of RECHECK_P1.md from the saved JSON logs (no recomputation)."""
import json
import os
import sys

D = os.path.dirname(os.path.abspath(__file__))
S = 2 ** 128


def J(name):
    p = os.path.join(D, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


p1 = J("part1_upper_linear.json")
print("### Part 1 table\n")
print("| n | L_n | U_n | U_n-L_n | table L,U,# match | witnesses verified (orig. cert.) | min d-(a+b), exact rational | min angular slack (Arb), rad | 2pi - C_sigma(U) | general-radii witness | verified |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for r in p1["rows"]:
    ws = r["witnesses"]
    ok = sum(w["verified"] for w in ws)
    md = min(w["cart_exact"]["min_length_margin"] for w in ws)
    ms = min(w["angular_arb"]["min_slack_rad"] for w in ws)
    cl = min(w["angular_arb"]["two_pi_minus_chain_sum"] for w in ws)
    strict = all(w["cart_exact"]["strict"] for w in ws)
    rec = all(w["cart_exact"]["min_sq_gap_equals_recorded"] for w in ws)
    b = r["general_radii_witness"]
    print(f"| {r['n']} | {r['L']} | {r['U']} | {r['U_minus_L']} | "
          f"{'Y' if r['table_L_matches'] and r['table_U_matches'] and r['table_witness_count_matches'] else 'N'} | "
          f"{ok}/{len(ws)} (strict={strict}, recorded min gap reproduced={rec}) | {md:.3e} | {ms:.3e} | {cl:.3e} | "
          f"{'Y' if b['verified'] else 'N'} ({b['min_length_margin']:.2e}) | {'Y' if r['all_witnesses_verified'] else 'N'} |")
print("\nTotals:", p1["totals"], "all_ok:", p1["all_ok"])
print("\nHistorical float64 placements (results/nNN/optimum.json), control only:")
for r in p1["rows"]:
    c = r["historical_float_placement"]
    print(f"  n={r['n']}: feasible at U: {c['at_U']['feasible_certified']}; at stored R_float64: "
          f"{c['at_stored_R_float64']['feasible_certified']}; at L: {c['at_L']['feasible_certified']}; "
          f"R_mpmath in (L,U]: {c['R_mpmath_in_(L,U]']}")

rows = []
for name in ("part2_square_n03_12.json", "part2_square_n13_14.json"):
    j = J(name)
    if j:
        rows += j["rows"]
b12 = J("part2_square_brute12.json")
brute_extra = {r["n"]: r for r in b12["rows"]} if b12 else {}
print("\n### Part 2 table\n")
print("| n | L | U | Table 5 / quadratic_brackets.tex / README match | upper: min d-(a+b) exact | upper: min ang. slack (Arb) | d,k | cores enumerated | K survivors | explicit lifts | unexcluded | min exclusion margin (rad) | counts = certificate | brute d=0 | other depths | control at U fails | verified |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    if "error" in r:
        print(f"| {r['n']} | REJECTED: {r['error']} |")
        continue
    lo, up = r["lower"], r["upper"]
    r1 = lo["own_weights_core_run"]
    mm = min(x for x in (r1["min_prune_margin"], r1["min_explicit_margin"]) if x is not None) / S
    br = lo.get("brute_force_d0") or (brute_extra.get(r["n"], {}).get("lower", {}).get("brute_force_d0"))
    brs = "-" if not br else f"{'Y' if br['complete'] else 'N'} ({br['cores_enumerated']} orders)"
    alts = "; ".join(f"d={a['d']}: K={a['retained_cores']}, E={a['explicit']}, {'Y' if a['complete'] else 'N'}"
                     for a in lo.get("alt_depth_runs", [])) or "-"
    print(f"| {r['n']} | {r['L_dec']} | {r['U_dec']} | "
          f"{'Y' if r['table_matches'] else 'N'}/{'Y' if r.get('quadratic_brackets_tex_matches') else 'N'}/{'Y' if r['readme_table_matches'] else 'N'} | "
          f"{up['min_length_margin']:.2e} | {up['min_ang_slack_rad']:.2e} | {r1['d']},{r1['k']} | {r1['cores_enumerated']} | "
          f"{r1['retained_cores']} | {r1['explicit']} | {r1['unexcluded']} | {mm:.3e} | "
          f"{'Y' if lo['counts_match_certificate'] else 'N'} | {brs} | {alts} | "
          f"{'Y' if not lo['control_at_U']['complete'] and lo['control_at_U']['witness_order_survives'] else 'N'} | "
          f"{'Y' if r['verified'] else 'N'} |")
print()
for r in rows:
    if "error" in r:
        continue
    lo = r["lower"]
    print(f"  n={r['n']}: own-cert weight diff hist {lo['own_minus_cert_weight_hist']}, T_cert-T_own={lo['cert_T_minus_own_T']}, "
          f"strict buffer ok={lo['strict_buffer_matches_formula']} eps={lo['strict_buffer']:.3e}, "
          f"depth hist(own)={lo['own_weights_core_run']['exclusion_depth_histogram']}, "
          f"cert-weights run: K={lo['cert_weights_core_run']['retained_cores']} E={lo['cert_weights_core_run']['explicit']} "
          f"distinct={lo['cert_weights_core_run']['explicit_distinct']}, width 1e-11: {r['width_is_1e_11']}, "
          f"witness order excluded at L: {lo['witness_order_excluded_at_L']}, ctrl@U unexcluded={lo['control_at_U']['unexcluded']}")
